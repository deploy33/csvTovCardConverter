import re
import csv
import qrcode
import qrcode.image.svg
with open('data.csv', 'r', encoding='utf-8-sig') as csv_file:

    csv_file_reader_obj = csv.DictReader(csv_file, delimiter=';')

    for row in csv_file_reader_obj:

        print(
        row['Name'], 
        row['Full Name'], 
        row['Job Title'], 
        row['Company name'], 
        row['Desk Phone'],
        row['Cellular'],
        row['E-mail'],
        row['Website'],
        row['Address of the Office']
        )




factory = qrcode.image.svg.SvgPathImage

img = qrcode.make(vcard, image_factory=factory)

img.save("contact.svg")       