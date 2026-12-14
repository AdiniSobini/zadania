import numpy as np
import matplotlib.pyplot as plt

def analizuj(dane):
    return np.min(dane), np.max(dane), np.mean(dane)

# Zakres 0..50 włącznie (w randint górna granica jest otwarta, więc podajemy 51)
tablica = np.random.randint(0, 51, size=15)
minimum, maksimum, srednia = analizuj(tablica)

print("Wygenerowana tablica:", tablica)
print(f"Minimum: {minimum}")
print(f"Maksimum: {maksimum}")
print(f"Średnia arytmetyczna: {srednia:.2f}")

# Wykres
x = np.arange(1, 16)  # Numeracja elementów od 1 do 15

plt.plot(x, tablica, marker="o", label="Wartości elementów")
plt.axhline(y=srednia, color="red", linestyle="--", label=f"Średnia ({srednia:.2f})")

plt.title("Analiza losowej tablicy 15 elementów")
plt.xlabel("Numer elementu")
plt.ylabel("Wartość")
plt.xticks(x)
plt.grid(True)
plt.legend()

plt.savefig("wykres.png")
plt.show()