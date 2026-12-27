import datetime
import csv


FILE = 'queue.csv'

def next_id() -> int:
    with open (FILE, newline='', encoding='utf-8') as f:
        wiersze = list(csv.DictReader(f))

        if not wiersze:
            return 1

        ostatni_wiersz = wiersze[-1]
        ostatnie_id = ostatni_wiersz['id']

        return int(ostatnie_id) + 1


def producer():
    
    with open(FILE, "a", newline='', encoding='utf-8') as f:
        writerr = csv.writer(f)
        writerr.writerow([next_id(), 'pending', datetime.datetime.now()])
