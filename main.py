# читаем адресную книгу в формате CSV в список contacts_list
import csv
import re

with open("phonebook_raw.csv", encoding="utf-8") as f:
    rows = csv.reader(f, delimiter=",")
    contacts_list = list(rows)


def repl(m):
    if m.group(5):
        return r"+7(\1)\2-\3-\4 доб.\5"
    else:
        return r"+7(\1)\2-\3-\4"


header, rows = contacts_list[0], contacts_list[1:]
# TODO 1: выполните пункты 1-3 ДЗ
phone_pattern = (
    r"(?:\+7|8)\s?\(?(\d{3})\)?[-\s]?(\d{3})[-\s]?"
    + r"(\d{2})[-\s]?(\d{2})\s?\(?(?:доб)?\.?\s?(\d{4})?\)?"
)
for person in rows:
    person[:3] = " ".join(person[:3]).split(" ")[:3]
    m = re.search(phone_pattern, person[5])
    if m:
        person[5] = re.sub(phone_pattern, repl(m), person[5])

groups = {}
for row in rows:
    key = (row[0], row[1])
    groups.setdefault(key, []).append(row)

merged = []
for group in groups.values():
    result = [""] * len(header)
    for row in group:
        for i, value in enumerate(row):
            if not result[i] and value:
                result[i] = value
    merged.append(result)

new_contact_list = [header] + merged
# TODO 2: сохраните получившиеся данные в другой файл
# код для записи файла в формате CSV
with open("phonebook.csv", "w", encoding="utf-8") as f:
    datawriter = csv.writer(f, delimiter=",")
    # Вместо contacts_list подставьте свой список
    datawriter.writerows(new_contact_list)
