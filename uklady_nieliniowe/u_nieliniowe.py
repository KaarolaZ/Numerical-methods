import math

def f1(x):
    return -x**3 + 10*x + 5

def df1(x):
    return -3*x**2 + 10

def f2(x):
    return x**2 - 4

def df2(x):
    return 2*x

def f3(x):
    return x**3 - 2*x - 5

def df3(x):
    return 3*x**2 - 2

def styczne(f, df, f_str, x0, epsilon, max_iter):
    print(f"\n--- Metoda Stycznych (Newtona) ---")
    print(f"Równanie: f(x) = {f_str}")
    
    xk = x0
    for i in range(1, max_iter + 1):
        pochodna = df(xk)
        if pochodna == 0:
            print("Błąd: Pochodna wynosi zero, nie można kontynuować.")
            return None
            
        xk_next = xk - (f(xk) / pochodna)
        
        # Obliczanie błędów 
        err_x = abs(xk_next - xk)
        err_f = abs(f(xk_next))
        
        print(f"Iteracja {i}: x = {xk_next:.5f}, f(x) = {f(xk_next):.5f}, |x_k+1 - x_k| = {err_x:.5f}, |f(x_k+1)| = {err_f:.5f}")
        
        # Sprawdzanie warunków stopu
        if err_x < epsilon:
            print(f"Zakończono: Spełniono warunek stopu (2) |x_k+1 - x_k| < epsilon")
            return xk_next
        if err_f < epsilon:
            print(f"Zakończono: Spełniono warunek stopu (3) |f_k+1| < epsilon")
            return xk_next
            
        xk = xk_next
        
    print(f"Zakończono: Osiągnięto maksymalną liczbę iteracji ({max_iter}).")
    return xk




def sieczne(f, f_str, x0, epsilon, max_iter):
    print(f"\n--- Metoda Siecznych ---")
    print(f"Równanie: f(x) = {f_str}")
    
    x_prev = x0 - 0.1
    x_curr = x0
    
   
    print(f"Punkt startowy x_-1: x = {x_prev:.5f}, f(x) = {f(x_prev):.5f}")
    print(f"Punkt startowy x_0:  x = {x_curr:.5f}, f(x) = {f(x_curr):.5f}")
    
    for i in range(1, max_iter + 1):
        f_curr = f(x_curr)
        f_prev = f(x_prev)
        
        if f_curr - f_prev == 0:
            print("Dzielenie przez zero w ilorazie różnicowym.")
            return None
            
        
        x_next = x_curr - f_curr * (x_curr - x_prev) / (f_curr - f_prev)
        
        # Obliczanie błędów
        err_x = abs(x_next - x_curr)
        err_f = abs(f(x_next))
        
        print(f"Iteracja {i}: x = {x_next:.5f}, f(x) = {f(x_next):.5f}, |x_k+1 - x_k| = {err_x:.5f}, |f(x_k+1)| = {err_f:.5f}")
        
       
        if err_x < epsilon:
            print(f"Zakończono: Spełniono warunek stopu (2) |x_k+1 - x_k| < epsilon")
            return x_next
        if err_f < epsilon:
            print(f"Zakończono: Spełniono warunek stopu (3) |f_k+1| < epsilon")
            return x_next
            
        x_prev = x_curr
        x_curr = x_next
        
    print(f"Zakończono: Osiągnięto maksymalną liczbę iteracji ({max_iter}).")
    return x_curr


def bisekcja(f, f_str, a, b, epsilon, max_iter):
    print(f"\n--- Metoda Bisekcji ---")
    print(f"Równanie: f(x) = {f_str}")
    print(f"Przedział początkowy: [{a}, {b}]")
    
    if f(a) * f(b) >= 0:
        print("Funkcja musi mieć różne znaki na końcach przedziału")
        return None
    
    for i in range(1, max_iter + 1):
        x0 = (a + b) / 2.0
        val_f = f(x0)
        
        print(f"Iteracja {i}: x = {x0:.5f}, f(x) = {val_f:.5f}")
        
        if abs(val_f) < epsilon:
            print(f"Zakończono: Osiągnięto wymaganą dokładność.")
            return x0
            
        if f(a) * val_f < 0:
            b = x0
        else:
            a = x0
            
    print(f"-> Zakończono: Osiągnięto maksymalną liczbę iteracji ({max_iter}).")
    return (a + b) / 2.0



if __name__ == "__main__":
    epsilon = 0.01
    

    print("Przykład z instrukcji")
    styczne(f1, df1, "-x^3 + 10x + 5", x0=6.0, epsilon=epsilon, max_iter=10)
    sieczne(f1, "-x^3 + 10x + 5", x0=6.0, epsilon=epsilon, max_iter=10)
    bisekcja(f1, "-x^3 + 10x + 5", a=2.0, b=6.0, epsilon=epsilon, max_iter=20)
    
    # print("\n")
    # print(" Dowolny wielomian 1 (Wartość dokładna: x = 2)")
    # styczne(f2, df2, "x^2 - 4", x0=3.0, epsilon=epsilon, max_iter=10)
    # sieczne(f2, "x^2 - 4", x0=3.0, epsilon=epsilon, max_iter=10)
    # bisekcja(f2, "x^2 - 4", a=0.0, b=3.0, epsilon=epsilon, max_iter=20)
    
    # print("\n")
    # print(" Dowolny wielomian 2 (Wartość dokładna: x = 2.09455)")
    # styczne(f3, df3, "x^3 - 2x - 5", x0=2.5, epsilon=epsilon, max_iter=10)
    # sieczne(f3, "x^3 - 2x - 5", x0=2.5, epsilon=epsilon, max_iter=10)
    # bisekcja(f3, "x^3 - 2x - 5", a=2.0, b=3.0, epsilon=epsilon, max_iter=20)