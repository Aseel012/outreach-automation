# ============================================================
# FILL THIS IN WITH YOUR OWN DETAILS
# ============================================================

# --- Your email account (the one sending emails) ---
EMAIL_ADDRESS = "your_email@gmail.com"
EMAIL_PASSWORD = "your_app_password"   # NOT your normal password, see note below
FROM_NAME = "Your Full Name"


# Gmail SMTP settings (works for Gmail; see notes for Outlook)
SMTP_HOST = "smtp.gmail.com"
SMTP_PORT = 587

# --- Your resume ---
RESUME_PATH = "resume.pdf"   # put your resume PDF in this same folder


# --- Sending behavior ---
DELAY_SECONDS = 5     # wait this long between each email (avoids spam flags)
BCC_MYSELF = True      # get a copy of every email you send, for your records

# --- Email content ---
# Available placeholders: {name} {first_name} {title} {company}
SUBJECT_TEMPLATE = "Application for Developer Role - {first_name}"

BODY_TEMPLATE = """Hi {first_name},

I hope you're doing well. My name is [YOUR_NAME], a full-stack developer from [YOUR_CITY], [YOUR_COUNTRY]. I'm writing to express my interest in joining {company} — whether it's for a paid internship, a full-time role, or a probationary position. I'm available to work fully remote and can start immediately.

I'm looking for a place where I can learn, contribute, and grow. I don't just code — I build things that work. I've shipped an AI image-processing platform, built a Flutter file-sharing app, and worked on automation tools using Python and Flutter. I'm comfortable with the full stack and I pick up new tools quickly.

I understand every team works differently. If you're open to it, I'm happy to prove my skills — whether through a small task, a trial project, or a technical discussion. I genuinely believe I can add value, and I'm ready to earn my spot.

I've attached my resume for your reference. I'd also be happy to share my GitHub and project links if that helps.

Thanks for your time, {name}. I'd love to hear from you.

Best regards,
[YOUR_NAME]
[YOUR_PHONE]
[YOUR_EMAIL]
[github.com/your_github]
[x.com/your_twitter]
"""
