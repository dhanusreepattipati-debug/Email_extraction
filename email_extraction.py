import re

# Read the input file
with open("input.txt", "r", encoding="utf-8") as file:
    content = file.read()

# Regular expression pattern for emails
email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"

# Extract emails
emails = re.findall(email_pattern, content)

# Save extracted emails to a new file
with open("extracted_emails.txt", "w", encoding="utf-8") as file:
    for email in emails:
        file.write(email + "\n")

print("Email extraction completed successfully!")
print(f"Total emails found: {len(emails)}")

for email in emails:
    print(email)