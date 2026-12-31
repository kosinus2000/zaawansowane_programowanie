from baza import polacz, utworz_tabele


def producer():
    utworz_tabele()
    conn = polacz()
    cur = conn.execute(
        '''
        INSERT INTO queue(status)
        VALUES ('pending')
        '''
    )
    conn.commit()
    print(f"dodano prace {cur.lastrowid}")
    conn.close()

if __name__ == "__main__":
    producer()