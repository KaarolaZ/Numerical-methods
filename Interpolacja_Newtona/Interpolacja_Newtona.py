import sys

def odczytaj_dane_z_pliku(nazwa_pliku: str):
    lista_x = []
    lista_y = []
    try:
        with open(nazwa_pliku, 'r', encoding='utf-8') as plik:
            for linia in plik:
                oczyszczona = linia.strip()
                if not oczyszczona:
                    continue # Pomijaj puste linie
                
                elementy = oczyszczona.replace(',', ' ').split()
                
                if len(elementy) >= 2:
                    lista_x.append(float(elementy[0]))
                    lista_y.append(float(elementy[1]))
        
        liczba_wezlow = len(lista_x)
        return liczba_wezlow, lista_x, lista_y

    except FileNotFoundError:
        print(f"Błąd: Nie znaleziono pliku {nazwa_pliku}")
        sys.exit()
    except Exception as e:
        print(f"Wystąpił błąd podczas odczytu: {e}")
        sys.exit()

#Interpolacja Newtona
