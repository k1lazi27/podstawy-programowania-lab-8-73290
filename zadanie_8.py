import numpy as np

tab = np.random.randint(0, 51, (5, 5))

print("Macierz 5x5:")
print(tab)

wieksze_20 = tab[tab > 20]

print("\nElementy > 20:")
print(wieksze_20)

print("Liczba elementów > 20:", wieksze_20.size)

srednia = tab.mean()
print("\nŚrednia całej tablicy:", srednia)