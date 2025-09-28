from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

import smtplib

def send_email(to_addr, subject, text):
    msg = MIMEMultipart()
    msg['From'] = "Vctorsenin@yandex.ru"
    msg['To'] = to_addr
    msg['Subject'] = subject
    msg.attach(
        MIMEText(text, 'plain')
    )

    server = smtplib.SMTP_SSL('smtp.yandex.ru', 465)
    server.ehlo("Vctorsenin@yandex.com")
    server.login("Vctorsenin@yandex.ru","occgynaxivmpqlsv")
    server.auth_plain()
    server.send_message(msg)
    server.quit()

send_email("Vctorsenin@yandex.ru", "Тема", "пароль")
