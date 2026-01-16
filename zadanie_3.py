import numpy as np
import matplotlib.pyplot as plt

czas = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
predkosc = np.array([0, 5, 12, 20, 28, 35, 42, 50, 55, 58, 60])

plt.figure(figsize=(8, 4))
plt.scatter(czas, predkosc)

plt.title("Prędkość chwilowa pojazdu w czasie")
plt.xlabel("Czas [s]")
plt.ylabel("Prędkość [km/h]")

plt.grid(True, linestyle="--", alpha=0.4)

plt.show()