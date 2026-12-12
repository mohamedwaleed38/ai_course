def clean_record(name, phone, email):
    name = " ".join(name.strip().split()).title()
    phone = phone.strip().replace(" ", "")
    if phone.startswith("+20"):
        phone = "0" + phone[3:]
    email = email.strip()
    return name, phone, email

def validate_user(phone, email):
    errors = []

    if not phone.isdigit():
        errors.append("Phone number contains non-digit characters.")

    if len(phone) != 11:
        errors.append("Invalid phone number length.")

    if not phone.startswith(("010", "011", "012", "015")):
        errors.append("Invalid phone number prefix.")

    if email.count("@") != 1:
        errors.append("Invalid email address.")

    if not email.endswith((".com", ".eg")):
        errors.append("Invalid email extension.")

    return errors

valid_contacts = []
rejected_contacts = []

with open("contacts_raw.txt", "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line:
            continue
        name, phone, email = line.split(";")
        name, phone, email = clean_record(name, phone, email)
        errors = validate_user(phone, email)
        record = f"{name};{phone};{email}"
        if len(errors) == 0:
            valid_contacts.append(record)
        else:
            rejected_contacts.append(f"{record} | {', '.join(errors)}")

with open("contacts_clean.txt", "w", encoding="utf-8") as f:
    for record in valid_contacts:
        f.write(record + "\n")

with open("rejected.txt", "w", encoding="utf-8") as f:
    for record in rejected_contacts:
        f.write(record + "\n")

total = len(valid_contacts) + len(rejected_contacts)
valid = len(valid_contacts)
rejected = len(rejected_contacts)
print(f"Total: {total} | Valid: {valid} | Rejected: {rejected}")