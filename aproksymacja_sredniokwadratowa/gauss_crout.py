import numpy as np
def odczytaj_dane_z_pliku(plik: str) -> list:
    wszystkie_bloki = []
    obecny_blok = []

    with open(plik, 'r', encoding='utf-8') as plik:
        for linia in plik:
            # strip() usuwa niewidoczne znaki z początku i końca 
            oczyszczona_linia = linia.strip()

            if oczyszczona_linia == "":
                if obecny_blok: 
                    wszystkie_bloki.append(obecny_blok)
                    obecny_blok = [] 
            else:
                # split() automatycznie dzieli tekst po spacjach na listę pojedynczych elementów
                wiersz_danych = oczyszczona_linia.split()
                obecny_blok.append(wiersz_danych)
 
        if obecny_blok:
            wszystkie_bloki.append(obecny_blok)

    return wszystkie_bloki

#PO WIERSZACH
def gauss_elimination_1(matrix_extended):
    matrix_extended = np.array(matrix_extended, dtype= float)
    n = len(matrix_extended)
    A = matrix_extended[:, :-1]
    B = matrix_extended[:, -1]

    print("Macierz rozszerzona przed obliczeniami: ")
    print(matrix_extended)
    

    for w in range(n-1):
        max_row_index=np.argmax(np.abs(A[w:n, w]))+w

        if max_row_index !=w:
            A[[w, max_row_index]] = A[[max_row_index, w]]
            B[[w, max_row_index]] = B[[max_row_index, w]]
        
        if A[w,w] == 0:
            print(f"W wierszu {w} na przekątnej wystąpiło zero.")
            return None
        
        for i in range(w+1, n):
            m = A[i,w] / A[w,w] #mnożnik
            A[i, w:] -=m*A[w,w:]
            B[i] -=m*B[w]
    
    print("Macierz po postępowaniu prostym: ")
    after_elimination = np.column_stack((A,B))
    print(after_elimination)

    x = np.zeros(n)
    for i in range(n-1, -1, -1): 
        suma = np.dot(A[i, i+1:], x[i+1:]) #dot - iloczyn skalarny
        x[i] = (B[i] - suma) /A[i,i]
    return x


#PO KOLUMNACH - GAUSS-CROUT
def gauss_elimination_2(matrix_extended):
    matrix_extended = np.array(matrix_extended, dtype= float)
    n = len(matrix_extended)
    A = matrix_extended[:, :-1]
    B = matrix_extended[:, -1]

    columns_index = np.arange(n)
    
    #print("Macierz rozszerzona przed obliczeniami: ")
    #print(matrix_extended)
    

    for w in range(n-1):
        max_col_index=np.argmax(np.abs(A[w, w:n]))+w

        if max_col_index !=w:
            A[:, [w, max_col_index]] = A[:, [max_col_index, w]]
            columns_index[[w, max_col_index]]=columns_index[[max_col_index, w]]
            

        for i in range(w+1, n):
            m = A[i,w] / A[w,w] #mnożnik
            A[i, w:] -=m*A[w,w:]
            B[i] -=m*B[w]
    
    #print("Macierz po postępowaniu prostym: ")
    after_elimination = np.column_stack((A,B))
    #print(after_elimination)

    x = np.zeros(n)
    for i in range(n-1, -1, -1):
        suma = np.dot(A[i, i+1:], x[i+1:]) #dot - iloczyn skalarny
        x[i] = (B[i] - suma) /A[i,i]
    
    sorted = np.zeros(n)
    sorted[columns_index] = x
    #print(f"Wektor numerów kolumn: {columns_index}")
    return sorted


#macierz = odczytaj_dane_z_pliku("RURL_dane2.txt")
# macierz = odczytaj_dane_z_pliku("RURL_dane3.txt")
# #macierz = odczytaj_dane_z_pliku("matrix.txt")
# for i, m_extended in enumerate(macierz):
#     #wynik = gauss_elimination_1(m_extended)
#     wynik = gauss_elimination_2(m_extended)
#     if wynik is not None:
#         print("rozwiaznia:")
#         for index, val in enumerate(wynik):
#             print(f"x{index} = {val:.4f}")


