import re
import csv
import qrcode
import qrcode.image.svg
with open('data.csv', 'r', encoding='utf-8-sig') as csv_file:

    vcard = csv.DictReader(csv_file, delimiter=';')

    for row in vcard:

        if row['Direct'] and row['Cellular A'] and not row['Cellular B']: 
            #110
            raw_vcard = f"""BEGIN:VCARD
VERSION:3.0
N:{row['Family Name']};{row['Given Name']};;;
FN:{row['Full Name']} 
TITLE:{row['Job Title']}
ORG:{row['Company']}
TEL:+{row['Direct']}
TEL;TYPE=CELL:+{row['Cellular A']}
EMAIL:{row['Email']}
URL;TYPE=WORK:{row['URL']}
ADR;TYPE=WORK:;;{row['Address']};;;;
END:VCARD"""
        
        elif not row['Direct'] and row['Cellular A'] and row['Cellular B']:
            #011
            raw_vcard = f"""BEGIN:VCARD
VERSION:3.0
N:{row['Family Name']};{row['Given Name']};;;
FN:{row['Full Name']} 
TITLE:{row['Job Title']}
ORG:{row['Company']}
TEL;TYPE=CELL:+{row['Cellular A']}
TEL;TYPE=CELL:+{row['Cellular B']}
EMAIL:{row['Email']}
URL;TYPE=WORK:{row['URL']}
ADR;TYPE=WORK:;;{row['Address']};;;;
END:VCARD"""
        elif row['Direct'] and not row['Cellular A'] and not row['Cellular B']:
            #100
            raw_vcard = f"""BEGIN:VCARD
VERSION:3.0
N:{row['Family Name']};{row['Given Name']};;;
FN:{row['Full Name']} 
TITLE:{row['Job Title']}
ORG:{row['Company']}
TEL:+{row['Direct']}
EMAIL:{row['Email']}
URL;TYPE=WORK:{row['URL']}
ADR;TYPE=WORK:;;{row['Address']};;;;
END:VCARD"""
        elif not row['Direct'] and not row['Cellular A'] and row['Cellular B']:
            #001
            raw_vcard = f"""BEGIN:VCARD
VERSION:3.0
N:{row['Family Name']};{row['Given Name']};;;
FN:{row['Full Name']} 
TITLE:{row['Job Title']}
ORG:{row['Company']}
TEL;TYPE=CELL:+{row['Cellular B']}
EMAIL:{row['Email']}
URL;TYPE=WORK:{row['URL']}
ADR;TYPE=WORK:;;{row['Address']};;;;
END:VCARD"""
        elif not row['Direct'] and row['Cellular A'] and not row['Cellular B']:
            #010
            raw_vcard = f"""BEGIN:VCARD
VERSION:3.0
N:{row['Family Name']};{row['Given Name']};;;
FN:{row['Full Name']} 
TITLE:{row['Job Title']}
ORG:{row['Company']}
TEL;TYPE=CELL:+{row['Cellular A']}
EMAIL:{row['Email']}
URL;TYPE=WORK:{row['URL']}
ADR;TYPE=WORK:;;{row['Address']};;;;
END:VCARD"""
        elif row['Direct'] and not row['Cellular A'] and row['Cellular B']:
            #101
            raw_vcard = f"""BEGIN:VCARD
VERSION:3.0
N:{row['Family Name']};{row['Given Name']};;;
FN:{row['Full Name']} 
TITLE:{row['Job Title']}
ORG:{row['Company']}
TEL:+{row['Direct']}
TEL;TYPE=CELL:+{row['Cellular B']}
EMAIL:{row['Email']}
URL;TYPE=WORK:{row['URL']}
ADR;TYPE=WORK:;;{row['Address']};;;;
END:VCARD"""

        elif row['Direct'] and row['Cellular A'] and row['Cellular B']:
            #111
            raw_vcard = f"""BEGIN:VCARD
VERSION:3.0
N:{row['Family Name']};{row['Given Name']};;;
FN:{row['Full Name']} 
TITLE:{row['Job Title']}
ORG:{row['Company']}
TEL:+{row['Direct']}
TEL;TYPE=CELL:+{row['Cellular A']}
TEL;TYPE=CELL:+{row['Cellular B']}
EMAIL:{row['Email']}
URL;TYPE=WORK:{row['URL']}
ADR;TYPE=WORK:;;{row['Address']};;;;
END:VCARD"""

    else:
        raw_vcard = f"""BEGIN:VCARD
VERSION:3.0
N:{row['Family Name']};{row['Given Name']};;;
FN:{row['Full Name']} 
TITLE:{row['Job Title']}
ORG:{row['Company']}
EMAIL:{row['Email']}
URL;TYPE=WORK:{row['URL']}
ADR;TYPE=WORK:;;{row['Address']};;;;
END:VCARD"""

factory = qrcode.image.svg.SvgPathImage

img = qrcode.make(raw_vcard, image_factory=factory)

filename = re.sub(r'[<>:"/\\|?*]', '_', row['Full Name'])

img.save(f"{filename}.svg")