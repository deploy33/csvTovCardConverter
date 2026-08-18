import csv
# with open('data.csv', 'r') as csv_file:

#     csv_file_reader_obj = csv.DictReader(csv_file)

#     for row in csv_file_reader_obj:

#         print(f"{row['Name']}, {row['Full Name']}, {row['Job Title']}, {row['Company Name']}, {row['Desk Phone']}.")


with open('data.csv', encoding='utf-8') as f:

    reader = csv.DictReader(f)

    print(reader.fieldnames)