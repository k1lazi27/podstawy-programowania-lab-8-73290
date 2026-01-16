import numpy as np

tab4_2d = np.random.randint(0, 100, (5, 5))

print("Macierz 5x5:")
print(tab4_2d)

print("\nNajmniejszy element:", tab4_2d.min())
print("Największy element:", tab4_2d.max())

print("\nNajwiększe elementy w wierszach (axis=1):")
print(tab4_2d.max(axis=1))

print("\nNajwiększe elementy w kolumnach (axis=0):")
print(tab4_2d.max(axis=0))

print("\nSuma w każdym wierszu:")
print(tab4_2d.sum(axis=1))