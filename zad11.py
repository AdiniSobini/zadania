try:
    cena_netto = float(input("Podaj cenę netto produktu: "))
    sztuki = int(input("Podaj liczbę kupowanych sztuk: "))

    if cena_netto <= 0 or sztuki <= 0:
        print("Błąd: Wartości muszą być większe od zera.")
    else:
        netto = cena_netto * sztuki
        brutto = netto * 1.23

        if brutto >= 200:
            do_zaplaty = brutto * 0.90
        else:
            do_zaplaty = brutto

        print(f"Wartość netto: {netto:.2f} zł")
        print(f"Wartość brutto przed rabatem: {brutto:.2f} zł")
        print(f"Ostateczna kwota do zapłaty: {do_zaplaty:.2f} zł")

except ValueError:
    print("Błąd: Podano niepoprawne dane (oczekiwano liczb).")