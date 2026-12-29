import os
import csv
import time

FILE = 'queue.csv'

def wczytaj_prace() -> list[dict]:
    if os.path.exists(FILE):
        with open(FILE, 'r', newline='', encoding='utf-8') as f:
            zaw_pliku = list(csv.DictReader(f))

            return zaw_pliku
    else:
        return []

def zapisz_prace(prace: list[dict]) -> None:
    with open(FILE, "w", newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=["id", "status", "created_at"])
        writer.writeheader()
        writer.writerows(prace)

def znajdz_nowa(lista_polaczen: list[dict]) -> dict | None:
    for połączenie in lista_polaczen:
        if połączenie['status'] == 'pending':
            return połączenie
    return None


def ustaw_status(id_pracy: int, nowy_status: str) -> None:
    lista_prac = wczytaj_prace()
    for ele in lista_prac:
        if int(ele['id'])== id_pracy:
            ele['status'] = nowy_status
            break

    zapisz_prace(lista_prac)


def consumer():
    while True:
        lista_polaczen = wczytaj_prace()

        polaczenie = znajdz_nowa(lista_polaczen=lista_polaczen)
        while polaczenie is None:
            time.sleep(5)
            lista_polaczen = wczytaj_prace()
            polaczenie = znajdz_nowa(lista_polaczen=lista_polaczen)

        id_pracy = int(polaczenie['id'])
        ustaw_status(id_pracy, 'in_progress')
        time.sleep(30)
        ustaw_status(id_pracy, 'done')



if __name__ == '__main__':
    consumer()