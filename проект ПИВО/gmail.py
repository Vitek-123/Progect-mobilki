import smtplib


def send_email(message):
    sender = "vctorsenin@gmail.com"
    password = "zzzzzzz7"

    server = smtplib.SMTP("smtp.gmail.com", 587)
    server.starttls()

    try:
        server.login(sender, password)
        server.sendmail(sender, sender, message)

        return "the message was sent successfully"
    except Exception as ex:
        return f'{ex}\n check your login or password please!'

def main():
    message = input('Type your mwssage: ')
    print(send_email(message))

if __name__ == "__main__":
    main()

