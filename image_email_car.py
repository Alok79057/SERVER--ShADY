import os
import smtplib
from email.mime.text import MIMEText
from email.mime.image import MIMEImage
from email.mime.multipart import MIMEMultipart
from pathlib import Path


def load_env_file(path):
    if not path.exists():
        return

    for raw_line in path.read_text(encoding='utf-8').splitlines():
        line = raw_line.strip()
        if not line or line.startswith('#') or '=' not in line:
            continue

        key, value = line.split('=', 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        os.environ.setdefault(key, value)


load_env_file(Path(__file__).resolve().parent / '.env')

ALERT_EMAIL_TO = os.getenv("SHADY_ALERT_EMAIL_TO", "anitkumarbanka@gmail.com")
ALERT_EMAIL_FROM = os.getenv("SHADY_ALERT_EMAIL_FROM", "pillaloliit@gmail.com")
ALERT_EMAIL_PASSWORD = os.getenv("SHADY_ALERT_EMAIL_PASSWORD", "sample_password")


def SendMail(ImgFileName):
    img_data = open(ImgFileName, 'rb').read()
    msg = MIMEMultipart()
    msg['Subject'] = 'Crash Alert'
    msg['From'] = ALERT_EMAIL_FROM
    msg['To'] = ALERT_EMAIL_TO

    text = MIMEText("Vehicle Crash Detected. Send HELP")
    msg.attach(text)
    image = MIMEImage(img_data, name=os.path.basename(ImgFileName))
    msg.attach(image)

    s = smtplib.SMTP('smtp.gmail.com', 587)
    s.ehlo()
    s.starttls()
    s.ehlo()
    s.login(ALERT_EMAIL_FROM, ALERT_EMAIL_PASSWORD)
    s.sendmail(ALERT_EMAIL_FROM, ALERT_EMAIL_TO, msg.as_string())
    s.quit()
