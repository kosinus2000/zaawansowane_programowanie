import pytest 
def is_palindrome(text: str) -> bool:
    clean = text.lower().replace(" ", "")
    return clean == clean[::-1]


def test_palindrom_return_true():
    assert is_palindrome('kajak') is True
    assert is_palindrome("Kobyła ma mały bok") is True
    assert is_palindrome('') is True
    assert is_palindrome('A')is True

def test_nie_palindrom_zwraca_false():
    assert is_palindrome("python") is False

def fibonacci(n: int) -> int:
    if n < 0:
        raise ValueError
    if n < 2:
        return n
    return fibonacci(n-1) + fibonacci(n-2)

def test_fib_values():
    assert fibonacci(0) == 0
    assert fibonacci(1) == 1
    assert fibonacci(5) == 5
    assert fibonacci(10) == 55


def test_fibonacci_negative():
    with pytest.raises(ValueError):
        fibonacci(-1)

def count_vowels(text: str) -> int:
    clean = text.lower().replace(" ", "")
    i = 0
    vowels = {'a', 'e', 'i', 'o', 'u', 'y', 'ą', 'ę', 'ó'}
    for ele in clean:
        if ele in vowels:
            i+=1
        
    return i

def test_count_vowels():
    assert count_vowels('Python') == 2
    assert count_vowels('AEIOUY') == 6
    assert count_vowels('bcd') == 0
    assert count_vowels("") == 0
    assert count_vowels("Próba żółwia") == 5


def calculate_discount(price, discount):
    if not isinstance(discount, (int, float)):
        raise ValueError
    if discount < 0 :
        raise ValueError
    else:
        return price - (price* discount)

def test_calculate_discount():
    assert calculate_discount(100, 0.2) == 80
    assert calculate_discount(50, 0) == 50
    assert calculate_discount(200, 1) == 0


def test_calculate_discount_neg():
    with pytest.raises(ValueError):
        calculate_discount(100, -0.1)
        calculate_discount(100, 1.5)


def flatten_list(nested_list):
    lista = []
    for ele in nested_list:
        if isinstance(ele, list):
            lista.extend(flatten_list(ele))
        else:
            lista.append(ele)

    return lista


def test_flaten_list():
    assert flatten_list([1, 2, 3]) == [1, 2, 3]
    assert flatten_list([1, [2, 3], [4, [5]]]) == [1, 2, 3, 4, 5]
    assert flatten_list([]) == []
    assert flatten_list([[[1]]]) == [1]
    assert flatten_list([1, [2, [3, [4]]]]) == [1, 2, 3, 4]


def word_frequencies(text: str) -> dict:
    cleaned = "".join(ch if ch.isalnum() else " " for ch in text.casefold())

    counts = {}
    for word in cleaned.split():
        counts[word] = counts.get(word, 0) + 1
    return counts


def test_word_frequencies():
    assert word_frequencies("To be or not to be") == {
        "to": 2, "be": 2, "or": 1, "not": 1}
    assert word_frequencies("Hello, hello!") == {"hello": 2}
    assert word_frequencies("") == {}
    assert word_frequencies("Python Python python") == {"python": 3}
    assert word_frequencies("Ala ma kota, a kot ma Ale.") == {
        "ala": 1, "ma": 2, "kota": 1, "a": 1, "kot": 1, "ale": 1
    }


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False

    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def test_is_prime():
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(4) is False
    assert is_prime(0) is False
    assert is_prime(1) is False
    assert is_prime(5) is True
    assert is_prime(97) is True
