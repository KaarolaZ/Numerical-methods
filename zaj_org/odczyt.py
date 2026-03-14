def odczytaj_dane_z_pliku(plik: str) -> list:
    wszystkie_bloki = []
    obecny_blok = []

    # Otwieramy plik w trybie do odczytu ('r') i z kodowaniem utf-8 (standard dla znaków)
    with open(plik, 'r', encoding='utf-8') as plik:
        for linia in plik:
            # strip() usuwa niewidoczne znaki z początku i końca 
            oczyszczona_linia = linia.strip()

            if oczyszczona_linia == "":
                # Jeśli natrafiliśmy na pustą linię, zapisujemy dotychczasowy blok
                if obecny_blok: 
                    wszystkie_bloki.append(obecny_blok)
                    obecny_blok = [] # Resetujemy listę dla kolejnego bloku danych
            else:
                # split() automatycznie dzieli tekst po spacjach na listę pojedynczych elementów
                wiersz_danych = oczyszczona_linia.split()
                obecny_blok.append(wiersz_danych)

        # dodajemy ostatni blok danych 
        if obecny_blok:
            wszystkie_bloki.append(obecny_blok)

    return wszystkie_bloki

dane = odczytaj_dane_z_pliku("dane.txt")

# Wyświetlamy wynik dla sprawdzenia
for numer, blok in enumerate(dane, start=1):
    for wiersz in blok:
        print(wiersz)
    