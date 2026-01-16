import numpy as np
import matplotlib.pyplot as plt

kategorie = np.array(["Elektronika", "Odzież", "Kosmetyki", "Dom", "Sport"])

sprzedaz = np.array([120, 85, 150, 60, 95])

plt.figure(figsize=(7, 7))
plt.pie(
    sprzedaz,
    labels=kategorie,
    autopct="%.1f%%",
    startangle=90
)

plt.title("Procentowy udział kategorii w całkowitej sprzedaży")
plt.show()