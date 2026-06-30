#step 1
from twilio.rest import Client
from datetime import datetime,timedelta
import time

account_sid = "YOUR_ACCOUNT_SID"
auth_token = "YOUR_AUTH_TOKEN"

client = Client(account_sid,auth_token)

def send_whatsapp_message(recipient_number,message_body):
    try:
        message=client.messages.create(
            from_='whatsapp:+14155238886',
            body=message_body,
            to=f'whatsapp:{recipient_number}'
            )
        print(f'message sent successfully! Message SID {message.sid}')
    except Exception as e:
        print('an error occurred')

        name = input('enter the recipient name=')
        recipient_number = input('enter thr recipient whatsapp num with country code (e.g +1234567890)')
        message_body = input(f'enter the message you want to send to{name}:')

        date_str = input('enter the date to send the message (YYYY_MM_DD):')
        time_str = input('enter the time to send message (HH:MM in 24hour format):')

        schedule_datetime = datetime.strptime(f'{date_str}{time_str}',"%Y-%m-%d %H-%M")

        time_difference = schedule_datetime - datetime.now()
        delay_seconds = time_difference.totalseconds()
        
        if delay_seconds <=0:
            print('enter future date time :')
        else:
            print(f'message schedule to be sent to{name} at {schedule_datetime}.')

            time.sleep(delay_seconds)

            send_whatsapp_message(recipient_number,message_body)