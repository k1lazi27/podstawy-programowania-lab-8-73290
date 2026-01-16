import numpy as np

M = np.zeros((5, 5), dtype=int)

M[0, :] = 1
M[-1, :] = 1
M[:, 0] = 1
M[:, -1] = 1

print("Macierz z jedynkami na brzegach:")
print(M)

def zamien_0_1(tab):
    return 1 - tab

M_odwrocona = zamien_0_1(M)

print("\nMacierz po zamianie 0 <-> 1:")
print(M_odwrocona)