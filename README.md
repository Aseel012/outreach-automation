# Job Application Mail Merge — Setup Guide

## 1. Get a Gmail "App Password" (not your normal password)
Gmail blocks normal-password logins from scripts. You need an App Password:
1. Go to https://myaccount.google.com/security
2. Turn on 2-Step Verification (if not already on)
3. Go to https://myaccount.google.com/apppasswords
4. Generate a password for "Mail" — copy the 16-character code
5. Paste it into `config.py` as EMAIL_PASSWORD (NOT your real Gmail password)

(Using Outlook/Office365 instead? Set SMTP_HOST = "smtp.office365.com", SMTP_PORT = 587,
and use your normal Outlook password unless your org enforces app passwords too.)

## 2. Install dependencies
No extra packages needed — this uses only Python's built-in libraries.

## 3. Prepare your files
- Put your resume PDF in this folder as `resume.pdf`
- Replace `contacts.csv` with your real list. It MUST have these exact column headers:
  `Name,Email,Title,Company`
  (Send me your PDF and I'll convert it to this CSV for you — much easier than
  editing 1800 rows by hand.)

## 4. Edit config.py
- Your email + app password
- Your subject/body template (edit the wording, keep the {placeholders})
- DELAY_SECONDS — how many seconds to wait between sends (default 8s)

## 5. Test it first (does NOT send real emails)
```
python3 send_applications.py --dry-run
```
This prints exactly what would be sent to each person, so you can check
personalization looks right.

## 6. Send a small test batch to yourself first
Temporarily put just your own email in contacts.csv, run without --dry-run,
and check the email actually looks right (formatting, attachment, etc.)
in your own inbox.

## 7. Send for real, in small batches
```
python3 send_applications.py --limit 50
```
Run this in batches of 30–100 at a time rather than all 1800 in one go.
Reasons:
- Gmail personal accounts cap at ~500 sends/day — going over gets your
  account temporarily locked
- Sending in bursts of unique, spaced-out emails looks human, not like a
  spam blast, so you're far less likely to get flagged
- You can also just re-run the exact same command daily — it automatically
  skips everyone already emailed (tracked in sent_log.csv), so you can
  do e.g. 100/day until the list is done.

To send everyone remaining, just omit --limit:
```
python3 send_applications.py
```
It'll ask you to type YES to confirm before sending.

## Notes / honest caveats
- Many of these are generic HR inboxes (info@, hr@) — response rates on
  cold outreach like this are typically low (think 1-5%), even when done
  well. Personalizing beyond just {company}/{name} — e.g. mentioning
  something specific about the company — will meaningfully improve replies,
  but obviously doesn't scale to 1800 by hand.
- Consider trimming the list to companies that are actually a fit (size,
  stack, remote-friendly) rather than blasting everyone — a smaller,
  well-targeted list usually outperforms a huge generic one.
- Double check CAN-SPAM basics: use your real name/email as sender (this
  script does), and don't hide who you are — you're not obligated to
  include an "unsubscribe" link for individual outreach like this since
  it's not marketing, but keep it a one-time, honest message.
