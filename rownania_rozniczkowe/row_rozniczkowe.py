import numpy as np
import matplotlib.pyplot as plt

def euler(f, x0, y0, b, N):
    h = (b-x0)/N #krok
    x = x0
    y=y0

    for _ in range(N):
        y = y + h* f(x,y)
        x += h 
    return y 

def rk2(f, x0, y0, b, N):
    h = (b-x0)/N
    x =x0
    y = y0

    for _ in range(N):
        k1= f(x,y)
        k2=f(x+h, y+ h*k1)
        c = 0.5*(k1 +k2)
        y = y + h*c
        x +=h
    return y

def rk4(f, x0, y0, b, N):
    h = (b-x0)/N
    x =x0
    y = y0

    for _ in range(N):
        k1 = f(x,y)
        k2 = f(x+(h/2), y+(h*k1/2))
        k3 = f(x+(h/2), y+(h*k2/2))
        k4 = f(x+h, y+ h*k3)
        c = (k1 + 2*k2 + 2*k3 +k4)/6
        y= y +h*c
        x +=h
    return y

def f1(x,y):
    return x**2 + y

def exact1(x):
    return 2.1*np.exp(x)-x**2-2*x -2

def f2(x, y):
    return x+y

def exact2(x):
    return 1.1 * np.exp(x) - x - 1

def print_result(f, exact, x0, y0, b, N, name,):
    h = (b -x0)/N

    print(f"{name}")
    print(f"1. Warunek początkowy: y({x0}) = {y0}")
    print(f"2. Punkt końcowy: x = {b}")
    print(f"3. Krok obliczeń: h = {h} (dla N = {N})")
    print(f"4. Rozwiązanie metodą Eulera: {euler(f, x0, y0, b, N):.6f}")
    print(f"5. Rozwiązanie metodą RK2:    {rk2(f, x0, y0, b, N):.6f}")
    print(f"6. Rozwiązanie metodą RK4:    {rk4(f, x0, y0, b, N):.6f}")
    print(f"   (Wynik dokładny:           {exact(b):.6f})\n")

def plot(f, exact, x0, y0, b, name, fig_numb):

    N_val = [5, 10 ,20, 40, 80, 160 , 320]

    e_euler = []
    e_rk2 = []
    e_rk4 = []
    

    for n in N_val:
        e_euler.append(abs(euler(f, x0, y0, b, n) - exact(b)))
        e_rk2.append(abs(rk2(f, x0, y0, b, n) - exact(b)))
        e_rk4.append(abs(rk4(f, x0, y0, b, n) - exact(b)))

    plt.figure(fig_numb, figsize=(10,6))
    plt.plot(N_val, e_euler,'o-', label="Błąd Eulera", color='red')
    plt.plot(N_val, e_rk2,'s-', label="Błąd RK2", color='blue')
    plt.plot(N_val, e_rk4,'^-', label="Błąd RK4", color='green')

    plt.xscale('log')
    plt.xscale('log')
    plt.xticks(N_val, N_val)
    plt.xlabel("Liczba kroków (N)")
    plt.ylabel("Błąd bezwzględny")
    plt.title(f'Badanie zbiezności równania: {name}')
    plt.legend()

if __name__ == "__main__":
    x0=0
    y0=0.1
    b=1
    N=10

    print_result(f1, exact1, x0, y0, b, N, "y'(x) = x^2 +y")
    print_result(f2, exact2, x0, y0, b, N, "y'(x) = x+y")    

    plot(f1, exact1, x0, y0, b, "y'(x) = x^2 +y", fig_numb=1)
    plot(f2, exact2, x0, y0, b, "y'(x) = x +y", fig_numb=2)

    plt.show()