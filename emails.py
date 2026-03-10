import os

import polars as pl
from dotenv import load_dotenv
from sendgrid import SendGridAPIClient
from sendgrid.helpers.mail import Mail, To

if __name__ == "__main__":
    load_dotenv()
    send_list = pl.read_csv('test_email_list.csv')

    to_emails = []
    for item in send_list.iter_rows(named=True):
        to_obj = To(
            email=item['email'],
            dynamic_template_data={
                'permit_numbers': item['permit_number'],
                'subject': os.environ['EMAIL_SUBJECT']
            }
        )
        to_emails.append(to_obj)

    message = Mail(
        from_email=os.environ['FROM_EMAIL'],
        to_emails=to_emails,
        is_multiple=True
    )
    message.template_id = os.environ['TEMPLATE_ID']
    sg = SendGridAPIClient(os.environ['SENDGRID_API_KEY'])
    response = sg.send(message)
    print(response.status_code)
    print(response.body)
    print(response.headers)
