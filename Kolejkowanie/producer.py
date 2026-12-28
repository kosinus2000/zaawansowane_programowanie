import datetime
import csv
import os

FILE = 'queue.csv'

def next_id() -> int:
    with open (FILE, 'r', newline='', encoding='utf-8') as f:
        wiersze = list(csv.DictReader(f))

        if not wiersze:
            return 1

        ostatni_wiersz = wiersze[-1]
        ostatnie_id = ostatni_wiersz['id']

        return int(ostatnie_id) + 1


def producer():
    if not os.path.exists(FILE):
        with open(FILE, "w", newline='', encoding='utf-8') as f:
            csv.writer(f).writerow(["id", "status", "created_at"])


    nowe_id = next_id()
    with open(FILE, 'a', newline='', encoding='utf-8') as f:
        csv.writer(f).writerow([nowe_id, 'pending', datetime.datetime.now()])


if __name__ == "__main__":
    producer()