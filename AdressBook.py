import csv
import re
from collections import defaultdict

with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)

for contact in contacts_list[1:]:
    full_name = " ".join(contact[:3]).split()
    contact[0] = full_name[0] if len(full_name) > 0 else ""  # Фамилия
    contact[1] = full_name[1] if len(full_name) > 1 else ""  # Имя
    contact[2] = full_name[2] if len(full_name) > 2 else ""  # Отчество

phone_pattern = re.compile(r"(\+7|8)?\s*\(?(\d{3})\)?[-\s]*(\d{3})[-\s]*(\d{2})[-\s]*(\d{2})(\s*\(?(доб\.?)\s*(\d+)\)?)?")

def format_phone(phone):
    match = phone_pattern.match(phone)
    if not match:
        return phone
    country_code, area_code, part1, part2, part3, ext, ext_word, ext_num = match.groups()
    formatted_phone = f"+7({area_code}){part1}-{part2}-{part3}"
    if ext:
        formatted_phone += f" {ext_word} {ext_num}"
    return formatted_phone

for contact in contacts_list[1:]:
    contact[5] = format_phone(contact[5])

contacts_dict = defaultdict(list)

for contact in contacts_list[1:]:
    key = (contact[0], contact[1])
    contacts_dict[key].append(contact)

merged_contacts = []
for entries in contacts_dict.values():
    merged_entry = [""] * len(contacts_list[0])
    for entry in entries:
        for i, value in enumerate(entry):
            if value and not merged_entry[i]:
                merged_entry[i] = value
    merged_contacts.append(merged_entry)

merged_contacts.insert(0, contacts_list[0])

with open("phonebook.csv", "w", encoding="utf-8") as f:
    datawriter = csv.writer(f, delimiter=',')
    datawriter.writerows(merged_contacts)