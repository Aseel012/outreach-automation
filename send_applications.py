#!/usr/bin/env python3
"""
Job Outreach Mail Merge Tool
----------------------------
Sends a personalized job-application email (with your resume attached)
to every contact in a CSV file, using YOUR email account via SMTP.

WHY THIS EXISTS (read before using):
Sending 1800+ IDENTICAL emails from one Gmail/Outlook account will:
  - hit Gmail's daily send cap (~500/day for personal accounts, so it
    will fail partway through anyway)
  - get flagged as spam, potentially freezing your account
  - get ignored by HR, since generic blasts are obvious

This script instead:
  - personalizes each email with {name}, {company}, {title}
  - sends in small batches with delays (configurable)
  - tracks who's already been emailed (resumable, no duplicates)
  - supports a --dry-run mode so you can check output before sending

USAGE:
  1. Fill in config.py with your email, app password, subject, and message.
  2. Put your contacts in contacts.csv (columns: Name, Email, Title, Company)
  3. Put your resume PDF in this folder, name it resume.pdf (or update config).
  4. Test first:      python3 send_applications.py --dry-run
  5. Send for real:   python3 send_applications.py
  6. If interrupted, just re-run the same command — it skips already-sent emails.
"""

import csv
import smtplib
import ssl
import time
import argparse
import os
import sys
from email.message import EmailMessage
from pathlib import Path

import config  # your settings live in config.py

SENT_LOG = "sent_log.csv"  # tracks who's already been emailed


def load_sent_log():
    sent = set()
    if os.path.exists(SENT_LOG):
        with open(SENT_LOG, newline="", encoding="utf-8") as f:
            for row in csv.reader(f):
                if row:
                    sent.add(row[0].strip().lower())
    return sent


def mark_sent(email):
    with open(SENT_LOG, "a", newline="", encoding="utf-8") as f:
        csv.writer(f).writerow([email, time.strftime("%Y-%m-%d %H:%M:%S")])


def load_contacts(path):
    contacts = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            name = (row.get("Name") or "").strip()
            email = (row.get("Email") or "").strip()
            title = (row.get("Title") or "").strip()
            company = (row.get("Company") or "").strip()
            if name and email and "@" in email:
                contacts.append({
                    "name": name,
                    "email": email,
                    "title": title,
                    "company": company,
                })
    return contacts


def build_message(contact):
    first_name = contact["name"].split()[0] if contact["name"] else "there"

    subject = config.SUBJECT_TEMPLATE.format(
        name=contact["name"], first_name=first_name,
        title=contact["title"], company=contact["company"]
    )
    body = config.BODY_TEMPLATE.format(
        name=contact["name"], first_name=first_name,
        title=contact["title"], company=contact["company"]
    )
    return subject, body


def send_email(smtp, contact, subject, body, dry_run):
    msg = EmailMessage()
    msg["From"] = config.FROM_NAME + " <" + config.EMAIL_ADDRESS + ">"
    msg["To"] = contact["email"]
    msg["Subject"] = subject
    if config.BCC_MYSELF:
        msg["Bcc"] = config.EMAIL_ADDRESS
    msg.set_content(body)

    resume_path = Path(config.RESUME_PATH)
    if resume_path.exists():
        with open(resume_path, "rb") as f:
            data = f.read()
        msg.add_attachment(
            data,
            maintype="application",
            subtype="pdf",
            filename=resume_path.name,
        )
    else:
        print(f"  WARNING: resume file not found at {resume_path}, sending without attachment.")

    if dry_run:
        print(f"[DRY RUN] Would send to {contact['email']} | Subject: {subject}")
        return True

    smtp.send_message(msg)
    return True


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--dry-run", action="store_true", help="Preview without sending")
    parser.add_argument("--limit", type=int, default=None, help="Only send to first N unsent contacts (great for testing)")
    parser.add_argument("--contacts", default="contacts.csv", help="Path to contacts CSV")
    args = parser.parse_args()

    contacts = load_contacts(args.contacts)
    sent = load_sent_log()
    todo = [c for c in contacts if c["email"].lower() not in sent]

    if args.limit:
        todo = todo[: args.limit]

    print(f"Total contacts in file: {len(contacts)}")
    print(f"Already sent (skipping): {len(sent)}")
    print(f"To send this run: {len(todo)}")

    if not todo:
        print("Nothing to send. Done.")
        return

    if not args.dry_run:
        confirm = input(f"About to send {len(todo)} REAL emails from {config.EMAIL_ADDRESS}. Type YES to continue: ")
        if confirm.strip() != "YES":
            print("Aborted.")
            return

    smtp = None
    if not args.dry_run:
        context = ssl.create_default_context()
        smtp = smtplib.SMTP(config.SMTP_HOST, config.SMTP_PORT)
        smtp.starttls(context=context)
        smtp.login(config.EMAIL_ADDRESS, config.EMAIL_PASSWORD)

    sent_count = 0
    try:
        for i, contact in enumerate(todo, 1):
            subject, body = build_message(contact)
            try:
                send_email(smtp, contact, subject, body, args.dry_run)
                if not args.dry_run:
                    mark_sent(contact["email"])
                sent_count += 1
                print(f"[{i}/{len(todo)}] Sent to {contact['name']} <{contact['email']}> @ {contact['company']}")
            except Exception as e:
                print(f"[{i}/{len(todo)}] FAILED for {contact['email']}: {e}")

            if not args.dry_run and i < len(todo):
                time.sleep(config.DELAY_SECONDS)
    finally:
        if smtp:
            smtp.quit()

    print(f"\nDone. Sent {sent_count} emails this run.")


if __name__ == "__main__":
    main()
