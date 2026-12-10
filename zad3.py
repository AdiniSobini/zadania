import numpy as np
import matplotlib.pyplot as plt

def analizuj(dane):
    minimum = np.min(dane)
    maksimum = np.max(dane)
    srednia = np.mean(dane)
    return minimum, maksimum, srednia

def main():
    # Generowanie 15 liczb całkowitych z przedziału domkniętego 0..50
    # W np.random.randint górna granica jest wyłączna, stąd 51
    tablica = np.random.randint(0, 51, size=15)

    minimum, maksimum, srednia = analizuj(tablica)

    print("Wygenerowana tablica:", tablica)
    print(f"Wartość minimalna: {minimum}")
    print(f"Wartość maksymalna: {maksimum}")
    print(f"Średnia arytmetyczna: {srednia:.2f}")

    # Przygotowanie osi X (numeracja od 1 do 15)
    indeksy = np.arange(1, 16)

    # Tworzenie wykresu
    plt.figure(figsize=(10, 5))
    plt.plot(indeksy, tablica, marker='o', linestyle='-', color='royalblue', label='Wartości elementów')
    plt.axhline(y=srednia, color='crimson', linestyle='--', linewidth=1.5, label=f'Średnia ({srednia:.2f})')

    plt.title("Analiza wylosowanych wartości")
    plt.xlabel("Numer elementu")
    plt.ylabel("Wartość")
    plt.xticks(indeksy)
    plt.grid(True, linestyle=':', alpha=0.7)
    plt.legend()

    # Zapis do pliku i wyświetlenie okna z wykresem
    plt.savefig("wykres.png", dpi=300, bbox_inches="tight")
    plt.show()

if __name__ == "__main__":
    main()