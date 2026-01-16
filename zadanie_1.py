import numpy as np
import matplotlib.pyplot as plt

kategorie = np.array(["Elektronika", "Odzież", "Kosmetyki", "Dom", "Sport"])

sprzedaz = np.array([120, 85, 150, 60, 95])

plt.figure(figsize=(8, 4))
plt.bar(kategorie, sprzedaz)

plt.title("Ilość sprzedanych produktów w kategoriach")
plt.xlabel("Kategorie")
plt.ylabel("Ilość sprzedanych sztuk")

plt.grid(axis="y", linestyle="--", alpha=0.4)

plt.show()