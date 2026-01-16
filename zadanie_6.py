import numpy as np

def baza():
    return np.zeros((3, 3), dtype=int)

A = baza()
A[2, :] = 1

B = baza()
B[1:, 1] = 1

C = baza()
C[1:, :] = 1

D = baza()
D[0:2, 0] = 1
D[0:2, 2] = 1

E = baza()
E[1:, 1:] = 1

print("A:\n", A)
print("\nB:\n", B)
print("\nC:\n", C)
print("\nD:\n", D)
print("\nE:\n", E)