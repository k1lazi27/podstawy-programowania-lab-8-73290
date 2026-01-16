import numpy as np

wagi_lista = [128, 64, 32, 16, 8, 4, 2, 1]

wagi = np.array(wagi_lista)

liczba_bin = np.random.randint(0, 2, 8)

def wartosc_liczby_bin(wagi, liczba_bin):
    """
    Funkcja oblicza wartość liczby dziesiętnej na podstawie:
    - wagi: tablica wag bitów (np. [128,64,...,1])
    - liczba_bin: tablica 0/1 reprezentująca liczbę binarną
    """
    return int(np.sum(wagi * liczba_bin))

wynik = wartosc_liczby_bin(wagi, liczba_bin)

print("Wagi:", wagi)
print("Liczba binarna:", liczba_bin)
print("Wartość dziesiętna:", wynik)