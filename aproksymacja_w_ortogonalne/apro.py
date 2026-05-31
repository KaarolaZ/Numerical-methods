import numpy as np


x_i = np.array([1, 2, 3, 4, 5, 6, 7, 8]) # Węzły aproksymacji 
y_i = np.array([2, 4, 3, 5, 6, 9, 11, 11]) # Wartości w węzłach
n = 1 # Stopień wielomianu 
w = np.ones(len(x_i)) # Funkcja wagowa 


N = len(x_i) #liczba wezlow
m=N-1

def i_skalarny(f, g, waga):
    return np.sum(waga*f*g)

alfa = np.zeros(n)
beta=np.zeros(n)
d=np.zeros(n+1) #tablica na normy
P = np.zeros((n+1, N)) #tablica na wartosći wielomianów w węzłach
P[0] = np.ones(N)
d[0]=i_skalarny(P[0], P[0], w)


for j in range(n):
    alfa[j] = i_skalarny(x_i*P[j],P[j],w)/d[j]

    if j== 0:
        beta[j] ==0
    else:
        beta[j]= d[j]/d[j-1]

    if j ==0:
        P[j+1]=(x_i-alfa[j])*P[j]
    else:
        P[j+1] =(x_i-alfa[j])*P[j] - beta[j]*P[j-1]
    
    d[j+1] = i_skalarny(P[j+1], P[j+1], w)



a= np.zeros(n+1)
for k in range(n+1):
    a[k]= i_skalarny(y_i, P[k], w)/d[k]

# Obliczenie wartości funkcji aproksymującej w podanych węzłach
y_calc = np.zeros(N)
for k in range(n + 1):
    y_calc += a[k] * P[k]

blad_E= np.sum(w*(y_i - y_calc)**2)


def F_spoza(x_target):
    # Konwertujemy do tablicy numpy, jeśli przekazano pojedynczą liczbę
    x = np.atleast_1d(x_target)
    shape_N = len(x)
    
    # Tablica na wartości wielomianów P dla zadanych punktów x
    P_x = np.zeros((n + 1, shape_N))
    P_x[0] = np.ones(shape_N) # P_0(x) = 1 

    for j in range(n):
        if j == 0:
           P_x[j+1] = (x - alfa[j]) * P_x[j]
        else:
            P_x[j+1] = (x - alfa[j]) * P_x[j] - beta[j] * P_x[j-1] 
            
    # Obliczamy ostateczną wartość F(x) = suma(a_j * P_j(x)) 
    F_val = np.zeros(shape_N)
    for j in range(n + 1):
        F_val += a[j] * P_x[j] 
        
    return F_val if np.ndim(x_target) > 0 else F_val[0]

x_spoza =[1.5, 3.8, 7.5, 9]
y_spoza = F_spoza(x_spoza)



print(f"Liczba węzłów: {N}")
print(f"Stopień wielomianu aproksymującego: {n}")

print("Współczynniki rekurencji:")
for j in range(n):
    print(f"alfa_{j} = {alfa[j]:.4f} beta_{j} = {beta[j]:.4f}")

print("Wartości norm d:")
for j in range(n+1):
    print(f"d_{j}: {d[j]:.4}")

print("Współczynniki wielomianu aproksymującego:")
for j in range(n+1):
    print(f"a_{j} = {a[j]:.4f}") 

print(f"Całkowity błąd aproksymacji = {blad_E:.4f}")


print(f"{'Węzeł (x)':>10} | {'Wartość (y)':>11} | {'F(x) obliczone':>14}")
for i in range(N):
    print(f"{x_i[i]:10.1f} | {y_i[i]:11.1f} | {y_calc[i]:14.3f}")

print("\nWartości funkcji aproksymującej w punktach SPOZA węzłów:")
print(f"{'Punkt (x)':>10} | {'Obliczone F(x)':>14}") 
for i in range(len(x_spoza)):
    print(f"{x_spoza[i]:10.1f} | {y_spoza[i]:14.3f}")

