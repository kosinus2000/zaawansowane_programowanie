def czy_parzysta(liczba):
    if liczba %2 == 0:
        return True
    else:
        return False
    
wynik = czy_parzysta(5)
if wynik:
    print('Liczba jest parzysta')
else:
    print('Liczba jest nieparzysta')