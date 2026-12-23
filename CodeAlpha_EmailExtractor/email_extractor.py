import re

INPUT_FILE = "input.txt"
OUTPUT_FILE = "emails.txt"
EMAIL_PATTERN = r"[A-Za-z0-9._%+-]+@[A-Za-z0-9-]+(?:\.[A-Za-z0-9-]+)*\.[A-Za-z]{2,}"


def extract_emails(text):
    emails = re.findall(EMAIL_PATTERN, text)
    # Remove duplicates but keep the original order
    return list(dict.fromkeys(emails))


def main():
    try:
        with open(INPUT_FILE, "r", encoding="utf-8") as file:
            text = file.read()
    except FileNotFoundError:
        print(f"{INPUT_FILE} not found. Put it in the same folder.")
        return

    emails = extract_emails(text)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        for email in emails:
            file.write(email + "\n")

    print(f"Found {len(emails)} email(s). Saved to {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
