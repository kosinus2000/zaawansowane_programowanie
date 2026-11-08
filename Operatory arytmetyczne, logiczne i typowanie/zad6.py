def polacz(lista1, lista2):
    wynik = lista1 + lista2
    wynik = set(wynik)
    wynik = list(wynik)
    return wynik


print(polacz([1, 2, 5], [2, 3, 4]))
