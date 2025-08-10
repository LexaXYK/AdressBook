import csv
import re
from collections import defaultdict

# Читаем адресную книгу в формате CSV в список contacts_list
with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)

# Шаг 1: Разделяем ФИО
for contact in contacts_list[1:]:  # Пропускаем заголовок
    full_name = " ".join(contact[:3]).split()  # Объединяем первые три поля и разбиваем их
    contact[0] = full_name[0] if len(full_name) > 0 else ""  # Фамилия
    contact[1] = full_name[1] if len(full_name) > 1 else ""  # Имя
    contact[2] = full_name[2] if len(full_name) > 2 else ""  # Отчество

# Шаг 2: Приводим телефоны к единому формату
phone_pattern = re.compile(r"(\+7|8)?\s*\(?(\d{3})\)?[-\s]*(\d{3})[-\s]*(\d{2})[-\s]*(\d{2})(\s*\(?(доб\.?)\s*(\d+)\)?)?")

def format_phone(phone):
    match = phone_pattern.match(phone)
    if not match:
        return phone  # Если не совпадает с шаблоном, оставляем как есть
    country_code, area_code, part1, part2, part3, ext, ext_word, ext_num = match.groups()
    formatted_phone = f"+7({area_code}){part1}-{part2}-{part3}"
    if ext:
        formatted_phone += f" {ext_word} {ext_num}"
    return formatted_phone

for contact in contacts_list[1:]:
    contact[5] = format_phone(contact[5])

# Шаг 3: Объединяем дублирующиеся записи
contacts_dict = defaultdict(list)

for contact in contacts_list[1:]:
    key = (contact[0], contact[1])  # Группировка по ФИ
    contacts_dict[key].append(contact)

merged_contacts = []
for entries in contacts_dict.values():
    merged_entry = [""] * len(contacts_list[0])  # Создаем пустую запись
    for entry in entries:
        for i, value in enumerate(entry):
            if value and not merged_entry[i]:  # Сохраняем непустое значение
                merged_entry[i] = value
    merged_contacts.append(merged_entry)

# Добавляем заголовок
merged_contacts.insert(0, contacts_list[0])

# Записываем получившиеся данные в файл
with open("phonebook.csv", "w", encoding="utf-8") as f:
    datawriter = csv.writer(f, delimiter=',')
    datawriter.writerows(merged_contacts)