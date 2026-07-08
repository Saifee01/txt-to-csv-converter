import csv

def export_to_csv():
    with open ("contacts.txt", "r") as f:
        reader = csv.reader(f)
        with open ("contacts.csv", "w", newline='') as f_out:
            Writer = csv.writer(f_out)
            for text in reader:
                Writer.writerow(text)

export_to_csv()