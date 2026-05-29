import csv
import os
from dotenv import load_dotenv
import smtplib
from email.message import EmailMessage

reports_dir = os.path.join('data', 'reports')
def ensure_paths(timestamp):
    os.makedirs(reports_dir, exist_ok=True)
    timestamp_dir = os.path.join(reports_dir, timestamp)
    os.makedirs(timestamp_dir, exist_ok=True)
    price_diff_file = os.path.join(timestamp_dir, 'price_diff.csv')
    changes_file = os.path.join(timestamp_dir, 'changes.csv')
    return price_diff_file, changes_file
def save_to_csv(price_diff, changes, price_diff_file, changes_file):
    if price_diff:
        with open(price_diff_file, 'w', newline='') as f:
            w = csv.DictWriter(f, price_diff[0].keys())
            w.writeheader()
            w.writerows(price_diff)
        print('Saved price advantages to CSV.')
    if changes:
        with open(changes_file, 'w', newline='') as f:
            w = csv.DictWriter(f, changes[0].keys())
            w.writeheader()
            w.writerows(changes)
        print('Saved latest changes to CSV.')
def sendmail(price_diff_file, changes_file):
    load_dotenv()
    sender = os.getenv('sender')
    receiver = os.getenv('receiver')
    password = os.getenv('password')
    host = os.getenv('host')
    msg = EmailMessage()
    msg['From'] = sender
    msg['To'] = receiver
    msg['Subject'] = 'iPhone Report'
    msg.set_content('Attached CSV.')
    if os.path.exists(price_diff_file):
        with open(price_diff_file, 'rb') as f:
            price_diff = f.read()
        msg.add_attachment(price_diff, filename='price_diff.csv', maintype='text', subtype='csv')
    if os.path.exists(changes_file):
        with open(changes_file, 'rb') as f:
            changes = f.read()
        msg.add_attachment(changes, filename='changes.csv', maintype='text', subtype='csv')
    with smtplib.SMTP(host, 587) as s:
        s.starttls()
        s.login(sender, password)
        s.send_message(msg)
    print('Sent report by email.')