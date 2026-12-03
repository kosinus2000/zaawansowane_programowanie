def is_palindrome(text: str) -> bool:
    clean = text.lower().replace(" ", "")
    return clean == clean[::-1]


def test_palindrom_return_true():
    assert is_palindrome('kajak') is True


def test_nie_palindrom_zwraca_false():
    assert is_palindrome("python") is False


def test_wielkie_litery_nie_maja_znaczenia():
    assert is_palindrome("Kajak") is True


def test_spacje_sa_ignorowane():
    assert is_palindrome("kobyła ma mały bok") is True


def fibonacci(n: int) -> int:
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

def test_fib_eq_one():
    assert fibonacci(1) == 1

def test_fib_eq_two():
    assert fibonacci(3) == 2
    
def test_fib_eq_zero():
    assert fibonacci(0) == 0
    

def count_vowels(text: str) -> int:
    clean = text.lower().replace(" ", "")
    i = 0
    for ele in clean:
        i+=1 
        
    return i

def test_count_vowels():
    assert count_vowels('dupa') == 4
    assert count_vowels('Dupsko') == 6
    assert count_vowels('ala ma kota') == 9