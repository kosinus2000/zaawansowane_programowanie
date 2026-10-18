LISTA = ['Hubert', 'Ola', 'Ania', 'Karol', 'Agata']

def imiona(*imiona) -> None:
    return print(', '.join(imiona))

imiona('hubert', 'kasia')

def imiona2(imiona: list[str]) :
    for ele in imiona:
        print(ele)
    
imiona2(LISTA)

