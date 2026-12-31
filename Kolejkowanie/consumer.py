#import os
#import csv
import time
from baza import polacz, utworz_tabele

"""def wczytaj_prace() -> list[dict]:
    if os.path.exists(FILE):
        with open(FILE, 'r', newline='', encoding='utf-8') as f:
            zaw_pliku = list(csv.DictReader(f))

            return zaw_pliku
    else:
        return []"""

"""def zapisz_prace(prace: list[dict]) -> None:
    with open(FILE, "w", newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=["id", "status", "created_at"])
        writer.writeheader()
        writer.writerows(prace)"""

"""def znajdz_nowa(lista_polaczen: list[dict]) -> dict | None:
    for połączenie in lista_polaczen:
        if połączenie['status'] == 'pending':
            return połączenie
    return None"""


def znajdz_nowa():
    conn = polacz()
    wiersz = conn.execute(
        """
        UPDATE queue
        SET status = 'in_progress'
        WHERE id = (
            SELECT id FROM queue WHERE status = 'pending' ORDER BY id LIMIT 1
        )
        RETURNING id
        """
    ).fetchone()
    conn.commit()
    conn.close()
    return wiersz

"""def ustaw_status(id_pracy: int, nowy_status: str) -> None:
    lista_prac = wczytaj_prace()
    for ele in lista_prac:
        if int(ele['id'])== id_pracy:
            ele['status'] = nowy_status
            break

    zapisz_prace(lista_prac)"""

def ustaw_status(id_pracy: int, nowy_status: str)-> None:
    conn = polacz()
    conn.execute(
        """
        UPDATE queue
        SET status = ?
        WHERE id = ?
        """,(nowy_status, id_pracy)
    )
    conn.commit()
    conn.close()


def consumer():
    utworz_tabele()
    while True:
        
        polaczenie = znajdz_nowa()
        while polaczenie is None:
            time.sleep(5)
            polaczenie = znajdz_nowa()

        id_pracy = polaczenie['id']
        print(f"biorę pracę {id_pracy}", flush=True)
        time.sleep(30)
        ustaw_status(id_pracy, 'done')
        print(f"skończyłem pracę {id_pracy}", flush=True)



if __name__ == '__main__':
    consumer()