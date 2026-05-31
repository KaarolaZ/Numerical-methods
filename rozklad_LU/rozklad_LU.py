import numpy as np
import sys
def odczytaj_dane_z_pliku(plik: str) -> np.ndarray:
    dane = []

    with open(plik, 'r', encoding='utf-8') as plik:
        for linia in plik:
            # strip() usuwa niewidoczne znaki z początku i końca 
            oczyszczona_linia = linia.strip()

            if oczyszczona_linia:
               wiersz = [float(x) for x in oczyszczona_linia.split()]
               dane.append(wiersz)
    return np.array(dane)


def lu_decomposition(A):
    n= len(A)
    L = np.zeros((n,n))
    U = np.zeros((n,n))

    for i in range(n):
        for j in range(i, n):
            val = np.dot(L[i, :i], U[:i, j])
            U[i][j] = A[i][j] - val

        if U[i][i] ==0:
            print("Error - Wystąpiło 0 na przekątnej macierzy U")
            sys.exit()

        for k in range(i, n):
            if i == k:
                L[i][i] =1.0
            else:
                val = np.dot(L[k,:i], U[:i, i])
                L[k][i] = (A[k][i] -val) / U[i][i]
    return L, U
    

def forward_substitution(L, b):
    n= len(b)
    y = np.zeros(n)
    for i in range(n):
        y[i] = b[i] -np.dot(L[i, :i], y[:i])

    return y

def backward_substitution(U, y):
    n=len(y)
    x =np.zeros(n)
    for i in range(n-1, -1, -1):
        x[i]= (y[i]- np.dot(U[i, i+1:], x[i+1:])) /U[i,i]
    return x 


matrix = odczytaj_dane_z_pliku("RURL_dane3.txt")
A = matrix[:, :-1]
b = matrix[:, -1]
print("Macierz rozszerzona przed obliczeniami: ")
print(matrix)

L, U = lu_decomposition(A)
print("\nMatrix L: ")
print(L)
print("\nMatrix U: ")
print(U)

Y = forward_substitution(L, b)
print("Y: ")
print(Y)

X = backward_substitution(U, Y)
print("\nResults ( X):")
for i, val in enumerate(X):
    print(f"x_{i} = {val:.4f}")
