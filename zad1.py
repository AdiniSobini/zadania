import sys

def oblicz_zamowienie():
    try:
        cena_netto = float(input("Podaj cenę netto produktu (w zł): "))
        liczba_sztuk = int(input("Podaj liczbę kupowanych sztuk: "))

        if cena_netto <= 0 or liczba_sztuk <= 0:
            print("Błąd: Zarówno cena netto, jak i liczba sztuk muszą być większe od zera.")
            sys.exit()

    except ValueError:
        print("Błąd: Wprowadzono niepoprawny format danych (oczekiwano liczb).")
        sys.exit()

    wartosc_netto = cena_netto * liczba_sztuk
    wartosc_brutto = wartosc_netto * 1.23  # Podatek VAT 23%

    if wartosc_brutto >= 200:
        kwota_do_zaplaty = wartosc_brutto * 0.90  # Rabat 10%
    else:
        kwota_do_zaplaty = wartosc_brutto

    print("\n--- Podsumowanie zamówienia ---")
    print(f"Wartość netto: {wartosc_netto:.2f} zł")
    print(f"Wartość brutto przed rabatem: {wartosc_brutto:.2f} zł")
    print(f"Ostateczna kwota do zapłaty: {kwota_do_zaplaty:.2f} zł")

if __name__ == "__main__":
    oblicz_zamowienie()