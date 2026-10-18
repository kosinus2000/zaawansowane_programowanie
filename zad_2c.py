def parzyste(liczby: list[int]):
    wynik = []
    for ele in liczby:
        if ele % 2 == 0:
            wynik.append(ele)
    
    return wynik


print(parzyste(list(range(1, 11))))
