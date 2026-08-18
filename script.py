import re
import csv
import qrcode
import qrcode.image.svg
with open('data.csv', 'r', encoding='utf-8-sig') as csv_file:

    vcard = csv.DictReader(csv_file, delimiter=';')

    for row in vcard:

        print(f"""
        BEGIN:VCARD
        VERSION:3.0
        N:{row['Family Name']};{row['Given Name']};;;
        FN:{row['Full Name']}, 
        TITLE:{row['Job Title']}, 
        ORG:{row['Company']}, 
        TEL:+{row['Desk Phone']},
        TEL;TYPE=CELL:+{row['Cellular']},
        EMAIL:{row['Email']},
        URL;TYPE=WORK:{row['URL']},
        ADR;TYPE=WORK:;;{row['Address']};;;;
        END:VCARD
        """)

factory = qrcode.image.svg.SvgPathImage

img = qrcode.make(vcard, image_factory=factory)

filename = re.sub(r'[<>:"/\\|?*]', '_', row['Full Name'])

img.save(f"{filename}.svg") 