import re
import csv
import qrcode
import qrcode.image.svg
with open('data.csv', 'r', encoding='utf-8-sig') as csv_file:

    reader = csv.DictReader(csv_file, delimiter=';')


    for row in reader:
    # Очищаем все ключи и значения от пробелов 
    # и сохраняем ТОЛЬКО те поля, где есть данные
        clean_row = {
        key.strip(): val.strip() 
        for key, val in row.items() 
        if val.strip()
        }

    familyName = clean_row.get('Family Name')
    givenName = clean_row.get('Given Name')
    fullName = clean_row.get('Full Name')
    jobTitle = clean_row.get('Job Title')
    company = clean_row.get('Company')
    direct = clean_row.get('Direct')
    cell_a = clean_row.get('Cellular A')
    cell_b = clean_row.get('Cellular B')
    email = clean_row.get('Email')
    url = clean_row.get('URL')
    address = clean_row.get('Address')


 # 1. Начинаем vCard со стандартных обязательных полей
vcard_lines = [
    "BEGIN:VCARD",
    "VERSION:3.0"
]

# 2. Добавляем имя (если есть хотя бы фамилия или имя)
if familyName or givenName:
    # Заменяем None на пустую строку, чтобы не вывелось "None"
    f_name = familyName if familyName else ""
    g_name = givenName if givenName else ""
    vcard_lines.append(f"N:{f_name};{g_name};;;")

if fullName:
    vcard_lines.append(f"FN:{fullName}")

# 3. Динамически добавляем остальные поля, ТОЛЬКО если они НЕ None и НЕ пустые
if jobTitle:
    vcard_lines.append(f"TITLE:{jobTitle}")
if company:
    vcard_lines.append(f"ORG:{company}")

# Проверяем телефоны: добавляем ИСКЛЮЧИТЕЛЬНО если номер есть
if direct:
    vcard_lines.append(f"TEL:+{direct}")
if cell_a:
    vcard_lines.append(f"TEL;TYPE=CELL:+{cell_a}")
if cell_b:
    vcard_lines.append(f"TEL;TYPE=CELL:+{cell_b}")

if email:
    vcard_lines.append(f"EMAIL:{email}")
if url:
    vcard_lines.append(f"URL;TYPE=WORK:{url}")
if address:
    vcard_lines.append(f"ADR;TYPE=WORK:;;{address};;;;")

# 4. Закрываем vCard
vcard_lines.append("END:VCARD")

# 5. Объединяем все строки через перенос строки \n
vcard = "\n".join(vcard_lines)


factory = qrcode.image.svg.SvgPathImage

img = qrcode.make(vcard, image_factory=factory)

filename = re.sub(r'[<>:"/\\|?*]', '_', row['Full Name'])

img.save(f"{filename}.svg")