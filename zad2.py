def zbierz_imiona():
    imiona = []

    while True:
        wpis = input("Podaj imię (lub wpisz STOP, aby zakończyć): ").strip()

        if wpis.upper() == "STOP":
            break

        if not wpis.isalpha():
            print("Błąd: Imię może składać się wyłącznie z liter. Spróbuj ponownie.")
            continue

        # Formatowanie: pierwsza wielka, reszta małe (np. "aNNa" -> "Anna")
        imiona.append(wpis.capitalize())

    print("\n--- Wprowadzone imiona ---")
    for indeks, imie in enumerate(imiona, start=1):
        print(f"{indeks}. {imie}")

    print(f"\nLiczba wprowadzonych imion: {len(imiona)}")

    # Unikalne imiona (zachowanie kolejności poprzez dict.fromkeys lub zbiór set)
    unikalne_imiona = list(dict.fromkeys(imiona))
    print("Różne imiona (bez powtórzeń):", ", ".join(unikalne_imiona) if unikalne_imiona else "Brak")

    # Zapis do pliku imiona.txt
    with open("imiona.txt", "w", encoding="utf-8") as plik:
        for imie in imiona:
            plik.write(imie + "\n")

    print("Zapisano listę imion do pliku 'imiona.txt'.")

if __name__ == "__main__":
    zbierz_imiona()