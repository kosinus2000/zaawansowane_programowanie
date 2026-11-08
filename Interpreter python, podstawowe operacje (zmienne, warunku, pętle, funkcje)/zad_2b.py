
def mnozenie(liczby: list[int]) -> list[int]:
    wynik = []
    for ele in liczby:
        wynik.append(ele * 2)
    return wynik


print(mnozenie([2, 3, 3, 4, 2]))


def mnozenie2(liczby: list[int]) -> list[int]:
    return [ele*2 for ele in liczby]


print(mnozenie2([2, 3, 3, 4, 2]))
