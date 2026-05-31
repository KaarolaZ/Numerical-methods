import numpy as np
from gauss_crout import gauss_elimination_2
import matplotlib.pyplot as plt

x_i = np.array([1, 2, 3, 4, 5, 6, 7, 8]) # Węzły aproksymacji 
y_i = np.array([2, 4, 3, 5, 6, 9, 11, 11]) # Wartości w węzłach
n = 1 # Stopień wielomianu 
w = np.ones(len(x_i)) # Funkcja wagowa 
#w= np.array([1,1,1,1,1,0.1,1,5])


N = len(x_i) #liczba wezlow
X = np.zeros((N, n + 1))
for j in range(n + 1):
    X[:, j] = x_i**j

# Przemnożenie przez wagi 
W = np.diag(w)

# Obliczanie macierzy G i wektora F
G = X.T @ W @ X
F = X.T @ W @ y_i


matrix_extended = np.column_stack((G, F))
a = gauss_elimination_2(matrix_extended)

# Obliczenie wartości funkcji aproksymującej w podanych węzłach
y_calc = np.zeros(N)
for i in range(N):
    for j in range(n + 1):
        y_calc[i] += a[j] * (x_i[i]**j)

blad_E= np.sum(w*(y_i - y_calc)**2)



print(f"Liczba węzłów: {N}")
print(f"Stopień wielomianu aproksymującego: {n}")

print("Współczynniki wielomianu aproksymującego:")
for j in range(len(a)):
    print(f"a_{j} = {a[j]:.4f}") 

print(f"Całkowity błąd aproksymacji = {blad_E:.4f}")


print(f"{'Węzeł (x)':>10} | {'Wartość (y)':>11} | {'F(x) obliczone':>14}")
for i in range(N):
    print(f"{x_i[i]:10.1f} | {y_i[i]:11.1f} | {y_calc[i]:14.3f}")


