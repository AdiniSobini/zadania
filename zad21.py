imiona = []

while True:
    imie = input("Podaj imię (lub wpisz STOP, aby zakończyć): ").strip()

    if imie.upper() == "STOP":
        break

    if not imie.isalpha():
        print("Błąd: Imię musi składać się wyłącznie z liter.")
        continue

    imiona.append(imie.capitalize())

print("\nLista wprowadzonych imion:")
for i, imie in enumerate(imiona, start=1):
    print(f"{i}. {imie}")

print(f"\nLiczba wprowadzonych imion: {len(imiona)}")
print("Różne imiona (bez powtórzeń):", ", ".join(set(imiona)))

with open("imiona.txt", "w", encoding="utf-8") as plik:
    for imie in imiona:
        plik.write(imie + "\n")