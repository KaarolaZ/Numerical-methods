import numpy as np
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


def gauss_elimination(matrix_extended):
    matrix_extended = np.array(matrix_extended, dtype= float)
    n = len(matrix_extended)
    A = matrix_extended[:, :-1]
    B = matrix_extended[:, -1]

    #print("Macierz rozszerzon przed obliczeniami: ")
    #print(matrix_extended)
    
    for j in range(n):
        if A[j,j] == 0:
            print(f"W wierszu {j} na przekątnej wystąpiło zero.")
            return None

        for i in range(j+1, n):
            m = A[i,j] / A[j,j] #mnożnik
            A[i, j:] -=m*A[j,j:]
            B[i] -=m*B[j]
    
    # print("Macierz po postępowaniu prostym: ")
    # after_elimination = np.column_stack((A,B))
    # print(after_elimination)

    x = np.zeros(n)
    for i in range(n-1, -1, -1): #rozwiązujemy równania od końca, n-1 indkes ostatniego wiersza, -1 zatrzymujemy się na zerowym wierszu, -1 cofamy się o 1 do tyłu
        suma = np.dot(A[i, i+1:], x[i+1:]) #dot - iloczyn skalarny
        x[i] = (B[i] - suma) /A[i,i]
    return x


# macierz = odczytaj_dane_z_pliku("matrix.txt")

# # Wyświetlamy wynik dla sprawdzenia
# for i, m_extended in enumerate(macierz):
#     wynik = gauss_elimination(m_extended)
#     if wynik is not None:
#         print("rozwiaznie:")
#         for index, val in enumerate(wynik):
#             print(f"x{index} = {val:.4f}")
    