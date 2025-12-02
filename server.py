from flask import Flask, request
import smtplib, ssl
from email.mime.text import MIMEText
from email.utils import formatdate
from datetime import datetime
import os

GMAIL = os.environ.get("GMAIL_USER")
APP_PASSWORD = os.environ.get("GMAIL_APP_PASSWORD")
TO = os.environ.get("TO_EMAIL", GMAIL)

app = Flask(__name__)


def send_mail(body: str):
    msg = MIMEText(body, _charset="utf-8")
    msg["Subject"] = "[MOBILE LOG]"
    msg["From"] = GMAIL
    msg["To"] = TO
    msg["Date"] = formatdate(localtime=True)

    ctx = ssl.create_default_context()
    with smtplib.SMTP("smtp.gmail.com", 587) as s:
        s.starttls(context=ctx)
        s.login(GMAIL, APP_PASSWORD)
        s.send_message(msg)


@app.route("/log", methods=["POST"])
def log():
    event = request.form.get("event", "UNKNOWN")
    device = request.form.get("device", "UNKNOWN")
    lat = request.form.get("lat", "UNKNOWN")
    lon = request.form.get("lon", "UNKNOWN")

    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    body = (
        "📱 모바일 이벤트 감지\n"
        f"시간: {now}\n"
        f"기기: {device}\n"
        f"이벤트: {event}\n"
        f"위치: {lat}, {lon}\n"
    )

    send_mail(body)
    return "OK"


@app.route("/")
def hello():
    return "JunhoGuardian server running"


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    app.run(host="0.0.0.0", port=port)
