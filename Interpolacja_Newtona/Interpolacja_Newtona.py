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

#Iloraz różnicowy
def iloraz_roznicowy(x, y):
    n =len(x)
    tabela = [[0.0 for i in range(n)] for j in range(n)] #lista list

    for i in range(n):
        tabela[i][0] = y[i] # pierwsza kolumna to f(x)
    
    for j in range(1, n):
        for i in range(n-j):
            tabela[i][j] = (tabela[i+1][j-1] - tabela[i][j-1])/ (x[i+j] - x[i]) #wzór rekurencyjny na iloraz różnicowy 

    b_k = [tabela[0][j] for j in range(n)] #wspolczynniki znajdują się na głównej przekątnej
    return b_k

#newton
def wielomian_newtona(x, b, punkt):
    n = len(b)
    wynik = b[0]
    p_k = 1.0

    for i in range(1, n):
        p_k *=(punkt - x[i-1])
        wynik +=b[i]*p_k
    return wynik
    

l_wezlow, wezly_x, wartosc_y = odczytaj_dane_z_pliku("Newton.txt")
wsp_bk = iloraz_roznicowy(wezly_x, wartosc_y)

try:
     szukany_punkt = float(input("Podaj punkt, w którym chcesz obliczyć wartość: "))
except ValueError:
    print("Błąd: Musisz podać liczbę.")
    sys.exit()

wynik_koncowy = wielomian_newtona(wezly_x, wsp_bk, szukany_punkt)

print(f"Liczba węzłów: {l_wezlow}")
print("Dane:")
print(f"{'x (węzeł)'} | {'f(x) (wartość)'}")
for i in range(l_wezlow):
    print(f"{wezly_x[i]:<9} | {wartosc_y[i]}")
print(f"Punkt: {szukany_punkt}")
print("\nWspoczynnik wielomianu Newtona (b_k):")
for i, b in enumerate(wsp_bk):
    print(f"b_{i} = {b:.4f}")
print(f"Wynik interpolacji: {wynik_koncowy:}")

