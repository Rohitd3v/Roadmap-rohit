# csv_reader.py
import csv

def read_top_5(filename):
    with open(filename, mode='r') as f:
        reader = csv.reader(f)
        for i, row in enumerate(reader):
            if i >= 5: break
            print(row)

if __name__ == "__main__":
    read_top_5('test_csv.csv')
