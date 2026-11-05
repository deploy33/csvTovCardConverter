import os
import re
import csv
import qrcode
import qrcode.image.svg

with open('data.csv', 'r', encoding='utf-8-sig') as csv_file:
    reader = csv.DictReader(csv_file, delimiter=';')

    for row in reader:
        # 1. Очищаем все ключи и значения от пробелов (ВНУТРИ ЦИКЛА)
        clean_row = {
            key.strip(): val.strip() 
            for key, val in row.items() 
            if val.strip()
        }

        # 2. Извлекаем переменные для ТЕКУЩЕЙ строки (ДОБАВИЛИ ОТСТУП)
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
        city = clean_row.get('City')
        country = clean_row.get('Country')

        # Testing

        print(f"PHONE A: {cell_a}")
        print(f"PHONE B: {cell_b}")
        print(f"City: {city}")
        # End of testing

        # 3. Начинаем собирать vCard для ТЕКУЩЕГО сотрудника
        vcard_lines = [
            "BEGIN:VCARD",
            "VERSION:3.0"
        ]

        if familyName or givenName:
            f_name = familyName if familyName else ""
            g_name = givenName if givenName else ""
            vcard_lines.append(f"N:{f_name};{g_name};;;")

        if fullName:
            vcard_lines.append(f"FN:{fullName}")

        if jobTitle:
            vcard_lines.append(f"TITLE:{jobTitle}")
        if company:
            vcard_lines.append(f"ORG:{company}")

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
            vcard_lines.append(f"ADR;TYPE=WORK:;;{address};{city};;;{country}")

        vcard_lines.append("END:VCARD")
        vcard = "\n".join(vcard_lines)

        # print TEST
        print(vcard)

        # 4. Генерация QR-кода для ТЕКУЩЕГО сотрудника
        factory = qrcode.image.svg.SvgPathImage
        img = qrcode.make(vcard, image_factory=factory)
        
        # Безопасное имя файла на основе очищенного fullName (или других полей, если fullName пуст)
        valid_name = fullName or givenName or familyName or "Unnamed_Contact"
        filename = re.sub(r'[<>:"/\\|?*]', '_', valid_name)
        
        # 5. Сохранение файла (вызовется 4 раза для 4 разных сотрудников)
        img.save(f"svg/{filename}.svg")
        print(f"Успешно создан QR-код для: {valid_name}")