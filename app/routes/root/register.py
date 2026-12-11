# routes/user.py
from flask import render_template, request, redirect, url_for, flash
from app import app, db, mail
from app.models.user import User
from app.models.pin import Pin
from flask_login import login_user
from flask_mail import Mail, Message
from datetime import datetime
# import threading
from ..mailsender import send_confirmation_email


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        first_name = request.form.get("first_name")
        last_name = request.form.get("last_name")
        number = request.form.get("number")
        email = request.form.get("email")
        branch = request.form.get("branch")
        gender = request.form.get("gender")
        marital_status= request.form.get("marital_status")
        category = request.form.get("category")
        age_range = request.form.get("age_range")
        payment_date = request.form.get("payment_date")
        registration_pin = request.form.get("registration_pin")
        expectations = request.form.get("expectations")

        # Check if the registration_pin exists and is unused
        pin = Pin.query.filter_by(
            value=registration_pin, date_used=None, category=category
        ).first()

        if not pin:
            flash(
                "Invalid registration PIN or the PIN was not generated for the category you are trying to use it.",
                "danger",
            )
        elif pin.date_used:
            flash("Registration PIN already used.", "danger")
        elif pin.category != category:
            flash(
                "Error, the PIN was not generated for the category you are trying to use it.",
                "danger",
            )
        else:
            # Mark the PIN as used
            pin.date_used = datetime.utcnow()
            db.session.add(pin)

            # Create a new user
            user = User(
                first_name=first_name,
                last_name=last_name,
                number=number,
                email=email,
                branch=branch,
                gender=gender,
                marital_status=marital_status,
                category=category,
                age_range=age_range,
                payment_date=payment_date,
                registration_pin=registration_pin,
                expectations=expectations,
            )
            db.session.add(user)

            try:
                # Save registration and PIN status first
                db.session.commit()

            except Exception:
                db.session.rollback()
                app.logger.exception("Delegate registration failed.")
                flash("Registration could not be completed. Please try again.", "danger")
                return render_template("root/register.html")

        # Send confirmation after successful database commit
        full_name = f"{first_name} {last_name}"

        email_sent = send_confirmation_email(
            full_name,
            email,
            number,
            branch,
            category
        )

        if not email_sent:
            app.logger.warning(
                "Registration successful, but confirmation email failed for %s",
                email
            )

        return redirect(url_for("success_page"))

    return render_template("root/register.html")



