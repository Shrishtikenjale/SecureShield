

from twilio.rest import Client

# Your Account SID and Auth Token from twilio.com/console
account_sid = os.getenv("TWILIO_SID")
auth_token = os.getenv("TWILIO_AUTH_TOKEN")
client = Client(account_sid, auth_token)

# Making a call
call = client.calls.create(
    twiml='<Response><Say>+919890107615</Say></Response>',
    to='+919890107615',
    from_='+12254604195'
)

print(f"Call SID: {call.sid}")

