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


#Interpolacja 
def lagrange(x, y, xi):
    wynik = 0
    n = len(x)
    for i in range(n):
        l = 1.0 # i=j
        for j in range(n):
            if i != j:
                l *= (xi - x[j]) / (x[i] - x[j])
        wynik += l * y[i]
    return wynik

plik_wejsciowy = 'interpolacja.txt'
n, wezly_x, wartosci_y = odczytaj_dane_z_pliku(plik_wejsciowy)

try:
    szukany_punkt = float(input("Podaj punkt, w którym chcesz obliczyć wartość: "))
except ValueError:
    print("Błąd: Musisz podać liczbę.")
    sys.exit()

wynik_koncowy = lagrange(wezly_x, wartosci_y, szukany_punkt)

print(f"Liczba węzłów: {n}")
print("Dane:")
print(f"{'x (węzeł)'} | {'f(x) (wartość)'}")
for i in range(n):
    print(f"{wezly_x[i]:<9} | {wartosci_y[i]}")
print("\n")
print(f"Punkt: {szukany_punkt}")
print("\n")
print(f"Wynik interpolacji: {wynik_koncowy:}")
