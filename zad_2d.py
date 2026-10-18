def co_druga(liczby: list[int]):
    for ele in liczby[::2]:
        print (ele)
    
    
co_druga(list(range(1,11)))