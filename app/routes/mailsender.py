
import os
import resend
import logging

resend.api_key = os.environ.get("RESEND_API_KEY")


def send_confirmation_email(name, email, number, branch, category):
    event_name = "Dawah Youth Camp 2026"
    event_date = "24th - 28th December 2026"
    location = "NASFAT Model College, Iyana-Ipaja"
    whatsapp_link = "https://chat.whatsapp.com/BpLLMQG3Dg0BdwhVFWcOku"    
    subject = "Registration Confirmation - Dawah Youth Camp 2026"

    message = f"""
    <html>
    <body>
        <p>Hello {name},</p>

        <p>As-salam Alaykum Waramotullahi Wabarakatuh.</p>

        <p>Welcome to NASFAT Youth Wing Lagos Zone 2
        <strong>{event_name}</strong>.</p>

        <h3>Event Details</h3>
        <ul>
            <li><strong>Date:</strong> {event_date}</li>
            <li><strong>Location:</strong> {location}</li>
            <li><strong>Phone Number:</strong> {number}</li>
            <li><strong>Branch:</strong> {branch}</li>
            <li><strong>Category:</strong> {category}</li>
        </ul>

         <p><strong>Join the Delegates WhatsApp Group:</strong></p>

        <p>
            <a href="{whatsapp_link}"
               style="background-color:#25D366;
                      color:white;
                      padding:12px 20px;
                      text-decoration:none;
                      border-radius:5px;
                      display:inline-block;">
                CLICK TO JOIN THE DELEGATES WHATSAPP GROUP
            </a>
        </p>

        <p>We hope you will learn, unlearn and relearn.</p>

        <p>Regards,<br>
        The Committee</p>
    </body>
    </html>
    """

    try:
        if not resend.api_key:
            raise ValueError("RESEND_API_KEY is not configured.")

        response = resend.Emails.send({
            "from": os.environ.get("MAIL_FROM"),
            "to": [email],
            "subject": subject,
            "html": message
        })

        logging.info("Confirmation email submitted for %s: %s", email, response)
        return True

    except Exception:
        logging.exception("Confirmation email failed for %s", email)
        return False





# import yagmail


# event_name = "Dawah Youth Camp 2026"
# event_date = "24th - 28th December 2026"
# location = "NASFAT Model College, Iyana-Ipaja'26"
# # whatsapplink = "Follow this link to join Delegates group: https://chat.whatsapp.com/DBdjiShxtdN9u71hNP6lB5"
# subject = "Registration Confirmation"


# port = 465

# # sender = "fabosedesidiqat@gmail.com"
# # password = "gjkqvxnnolnjeawd"

# sender = "nasfatlagosyouthzone2@gmail.com"
# password = "gyyonmpqzshlorgs"


# def send_confirmation_email(name, email, number, branch, category):
#     msg = """\
#     Hello {0},
#     As-salam Alaykun Waramotuh laha wabarakatuh
#     Welcome To Nasfat Youth Wing Lagos zone 2 {1}

#     Event Details:
#     - Date: {2}
#     - Location: {3}
#     - Number: {4}
#     - Branch: {5}
#     - Category: {6}


#     We hope you will learn, unlearn and relearn.

#     Regards
#     The Committee

    
#     """.format(name, event_name, event_date, location, number, branch, category)  #whatsapplink
#     try:
#         yag = yagmail.SMTP(sender, password)
#         yag.send(email, subject, msg)
#         print("mail successfully sent")
        
#     except:
#         print("email not sending")

