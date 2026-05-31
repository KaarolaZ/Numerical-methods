import math
import matplotlib.pyplot as plt

def f1(x):
    return math.sin(x)
def f2(x):
    return x*x +2*x+5
def f3(x):
    return math.exp(x)

def m_prostokat(f, a, b, n):
    s= (b-a)/n #szerokość podprzedziału
    calka=0

    for i in range(n):
        x_i = a+i*s
        calka+=f(x_i + 0.5*s)
    return calka*s

def m_trapez(f, a, b, n):
    s= (b-a)/n 
    calka = 0

    for i in range(n):
        x_i = a+i*s
        x_i1 = a +(i+1)*s
        calka +=((x_i1-x_i)/2.0)* (f(x_i)+f(x_i1))
    return calka

def Simpson(f, a, b, n):

    s=(b-a)/n
    calka=0
    for i in range(n):
        x_0 = a+i*s
        x_2=a +(i+1)*s
        x_1=(x_0+x_2)/2.0
        calka += (((x_2-x_0)/6.0) *(f(x_0)+4*f(x_1)+f(x_2)))
    return calka

def result():
    calki=[
        {"f": f1, "nazwa": "sin(x)", "a": 0.5, "b": 2.5},
        {"f": f2, "nazwa": "x^2 + 2x + 5", "a": 0.5, "b": 5.0},
        {"f": f3, "nazwa": "exp(x)", "a": 0.5, "b": 5.0}
    ]

    #n=4
    while True:
        try:
            n = int(input("Podaj parzystą liczbę n: "))
            
            if n % 2 == 0:
                print("")
                break  
            else:
                print(f"Liczba {n} jest nieparzysta.\n")
                
        except ValueError:
            print("Błąd\n")

    

    
    for c in calki:
        # Obliczenia trzema metodami
        res_p = m_prostokat(c["f"], c["a"], c["b"], n)
        res_t = m_trapez(c["f"], c["a"], c["b"], n)
        res_s = Simpson(c["f"], c["a"], c["b"], n)
        
        przedzial = f"[{c['a']}, {c['b']}]"
        print(f"Wzór funkcji: {c['nazwa']}; \nPrzedział: {c['a']} - {c['b']} \n n:{n}\n Metoda prostokątów: {res_p} \n Metoda trapezow: {res_t} \n Metoda Simsona: {res_s}\n")


def zbieznosc():
    calki=[
        {"f": f1, "nazwa": "sin(x)", "a": 0.5, "b": 2.5},
        {"f": f2, "nazwa": "x^2 + 2x + 5", "a": 0.5, "b": 5.0},
        {"f": f3, "nazwa": "exp(x)", "a": 0.5, "b": 5.0}
    ]

    n_values = range(2, 51, 2)

    for c in calki:
        p_val, t_val, s_val = [], [], []
        for n in n_values:
            p_val.append(m_prostokat(c["f"], c["a"], c["b"], n))
            t_val.append(m_trapez(c["f"], c["a"], c["b"], n))
            s_val.append(Simpson(c["f"], c["a"], c["b"], n))

        plt.figure(figsize=(10,5))
        plt.plot(n_values, p_val, label="Prostokaty", color='green')
        plt.plot(n_values, t_val, label="Trapezy", color='red')
        plt.plot(n_values, s_val, label="Parabole", color='blue')
        plt.title(f"Zbieżność metod całkowania dla: {c['nazwa']}")
        plt.xlabel("Liczba przedziałów (n)")
        plt.ylabel("Wartość całki")
        plt.legend()
        plt.grid(True, linestyle='--', alpha=0.7)
        plt.show()


if __name__ == "__main__":
    result()
    zbieznosc()

