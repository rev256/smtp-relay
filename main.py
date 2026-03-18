import smtplib
import ssl
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from flask import Flask, request, jsonify

app = Flask(__name__)

SMTP_HOST = "multihandsnw.co.uk"
SMTP_PORT = 465
SMTP_USER = "knotting@multihandsnw.co.uk"
SMTP_PASS = "WonderArtistLong514$"


@app.route("/", methods=["POST"])
def send_email():
    data = request.json
    to = data.get("to")
    to_name = data.get("toName", "")
    frm = data.get("from", SMTP_USER)
    from_name = data.get("fromName", "Buzz Sneakers")
    subject = data.get("subject", "")
    html = data.get("html", "")

    if not to or not subject or not html:
        return jsonify({"error": "Missing fields: to, subject, html"}), 400

    msg = MIMEMultipart("alternative")
    msg["Subject"] = subject
    msg["From"] = f"{from_name} <{frm}>"
    msg["To"] = f"{to_name} <{to}>" if to_name else to
    msg.attach(MIMEText(html, "html", "utf-8"))

    try:
        ctx = ssl.create_default_context()
        with smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT, timeout=30, context=ctx) as server:
            server.login(SMTP_USER, SMTP_PASS)
            server.sendmail(SMTP_USER, [to], msg.as_string())
        return jsonify({"success": True})
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@app.route("/", methods=["GET"])
def health():
    return "SMTP Relay running"


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
