import math
from obliczanie_calek import m_prostokat, m_trapez, Simpson


def gauss_legenre(f, a, b, n):
    if n==2:
        x = [-math.sqrt(3.0)/3.0, math.sqrt(3.0)/3.0]
        A= [1.0,1.0]
    elif n== 3:
        x = [-math.sqrt(3.0/5.0), 0, math.sqrt(3.0/5.0)]
        A = [5.0/9.0, 8.0/9.0, 5.0/9.0]
    elif n==4:
        x =[-math.sqrt(525.0 + math.sqrt(30.0)*70.0)*(1.0/35.0),
            -math.sqrt(525.0 - math.sqrt(30.0)*70.0)*(1.0/35.0),
            math.sqrt(525.0 - math.sqrt(30.0)*70.0)*(1.0/35.0),
            math.sqrt(525.0 + math.sqrt(30.0)*70.0)*(1.0/35.0),]
        A= [(1.0/36.0)*(18 -math.sqrt(30)), (1.0/36.0)*(18 +math.sqrt(30)),
            (1.0/36.0)*(18 +math.sqrt(30)), (1.0/36.0)*(18 -math.sqrt(30)),]
    else:
        print("Tylko n = 2, 3, 4")
        return 0.0
    
    #Zamiana zmiennych przedziału
    srodek = (a+b)/2.0
    pol_dl = (b-a)/2.0

    suma =0.0
    for i in range(n):
        t_i=srodek+pol_dl*x[i]

        suma+=A[i]*f(t_i)
    return pol_dl*suma
    
def f1(x): return math.sin(x)
def f2(x): return x**2 + 2*x + 5
def f3(x): return math.exp(x)
#zad2
def f4(x): return 2*x**3 - 3*x**2 + 4*x - 1
def f5(x): return x**5 - 2*x**4 + x**2 + 2
def f6(x): return 0.5*x**7 - x**3 + 1



def main():
    n_por = 20

    # print("Całka 1: sin(x) na przedziale [0.5, 2.5]")
    # print("Kwadratury Gaussa:")
    # print(f"\tn=2: {gauss_legenre(f1, 0.5, 2.5, 2):.6f}")
    # print(f"\tn=3: {gauss_legenre(f1, 0.5, 2.5, 3):.6f}")
    # print(f"\tn=4: {gauss_legenre(f1, 0.5, 2.5, 4):.6f}")
    # print(f"Prostokaty: {m_prostokat(f1, 0.5, 2.5, n_por):.6f}")
    # print(f"Trapezy: {m_trapez(f1, 0.5, 2.5, n_por):.6f}")
    # print(f"Simson: {Simpson(f1, 0.5, 2.5, n_por):.6f}")
    # dokladne_rozw1 = -math.cos(2.5) - (-math.cos(0.5))
    # print(f"Dokladne: {dokladne_rozw1:.6f}\n")

    # print("Całka 2: x^2 + 2x + 5 na przedziale [0.5, 5.0]")
    # print("Kwadratury Gaussa:")
    # print(f"\tn=2: {gauss_legenre(f2, 0.5, 5.0, 2):.6f}")
    # print(f"\tn=3: {gauss_legenre(f2, 0.5, 5.0, 3):.6f}")
    # print(f"\tn=4: {gauss_legenre(f2, 0.5, 5.0, 4):.6f}")
    # print(f"Prostokaty: {m_prostokat(f2, 0.5, 5.0, n_por):.6f}")
    # print(f"Trapezy: {m_trapez(f2, 0.5, 5.0, n_por):.6f}")
    # print(f"Simson: {Simpson(f2, 0.5, 5.0, n_por):.6f}")
    # # (1/3)x^3 + x^2 + 5*x
    # dokladne_rozw2 = (5.0**3/3.0 + 5.0**2.0 +5.0*5.0) - (0.5**3/3.0 + 0.5**2.0 +0.5*5.0)
    # print(f"Dokladne: {dokladne_rozw2:.6f}\n")

    # print("Całka 3: exp(x) na przedziale [0.5, 5.0]")
    # print("Kwadratury Gaussa:")
    # print(f"\tn=2: {gauss_legenre(f3, 0.5, 5.0, 2):.6f}")
    # print(f"\tn=3: {gauss_legenre(f3, 0.5, 5.0, 3):.6f}")
    # print(f"\tn=4: {gauss_legenre(f3, 0.5, 5.0, 4):.6f}")
    # print(f"Prostokaty: {m_prostokat(f3, 0.5, 5.0, n_por):.6f}")
    # print(f"Trapezy: {m_trapez(f3, 0.5, 5.0, n_por):.6f}")
    # print(f"Simson: {Simpson(f3, 0.5, 5.0, n_por):.6f}")
    # dokladne_rozw3 = math.exp(5.0) - math.exp(0.5)
    # print(f"Dokladne: {dokladne_rozw3:.6f}\n")


    #zad2
    print("Całka 4: 2x^3 - 3x^2 + 4*x - 1 na przedziale [0.5, 5.0]")
    # 2x**3 - 3x**2 + 4x - 1
    dokladne_rozw4 = (0.5*5.0**4 - 5.0**3 + 2*5.0**2 - 5.0) - (0.5*0.5**4 - 0.5**3 + 2*0.5**2 - 0.5)
    print(f"Dokladne: {dokladne_rozw4:.6f}\n")
    print("Kwadratury Gaussa:")
    print(f"\tn=2: {gauss_legenre(f4, 0.5, 5.0, 2):.6f} (Blad = {abs(dokladne_rozw4 - gauss_legenre(f4, 0.5, 5.0, 2))})")
    print(f"\tn=3: {gauss_legenre(f4, 0.5, 5.0, 3):.6f} (Blad = {abs(dokladne_rozw4 - gauss_legenre(f4, 0.5, 5.0, 2))})")
    print(f"\tn=4: {gauss_legenre(f4, 0.5, 5.0, 4):.6f} (Blad = {abs(dokladne_rozw4 - gauss_legenre(f4, 0.5, 5.0, 2))})")
    print(f"Prostokaty: {m_prostokat(f4, 0.5, 5.0, n_por):.6f}")
    print(f"Trapezy: {m_trapez(f4, 0.5, 5.0, n_por):.6f}")
    print(f"Simson: {Simpson(f4, 0.5, 5.0, n_por):.6f}")

    print("\nCałka 5: x^5 - 2x^4 + x^2 + 2 na przedziale [0.5, 5.0]")
    # x**5 - 2*x**4 + x**2 + 2
    dokladne_rozw5 = ((1/6)*5.0**6 - (2/5)*5.0**5 + (1/3)*5.0**3 + 2*5.0) - ((1/6)*0.5**6 - (2/5)*0.5**5 + (1/3)*0.5**3 + 2*0.5)
    print(f"Dokladne: {dokladne_rozw5:.6f}\n")
    print("Kwadratury Gaussa:")
    print(f"\tn=2: {gauss_legenre(f5, 0.5, 5.0, 2):.6f} (Blad = {abs(dokladne_rozw5 - gauss_legenre(f5, 0.5, 5.0, 2))})")
    print(f"\tn=3: {gauss_legenre(f5, 0.5, 5.0, 3):.6f} (Blad = {abs(dokladne_rozw5 - gauss_legenre(f5, 0.5, 5.0, 3))})")
    print(f"\tn=4: {gauss_legenre(f5, 0.5, 5.0, 4):.6f} (Blad = {abs(dokladne_rozw5 - gauss_legenre(f5, 0.5, 5.0, 4))})")
    print(f"Prostokaty: {m_prostokat(f5, 0.5, 5.0, n_por):.6f}")
    print(f"Trapezy: {m_trapez(f5, 0.5, 5.0, n_por):.6f}")
    print(f"Simson: {Simpson(f5, 0.5, 5.0, n_por):.6f}")

    print("\nCałka 6: 0.5x^7 - x^3 + 1 na przedziale [0.5, 5.0]")
    # 0.5x**7 - x**3 + 1
    dokladne_rozw6 = ((0.5/8)*5.0**8 - 0.25*5.0**4 + 5.0) - ((0.5/8)*0.5**8 - 0.25*0.5**4 + 0.5)
    print(f"Dokladne: {dokladne_rozw6:.6f}\n")
    print("Kwadratury Gaussa:")
    print(f"\tn=2: {gauss_legenre(f6, 0.5, 5.0, 2):.6f} (Blad = {abs(dokladne_rozw6 - gauss_legenre(f6, 0.5, 5.0, 2))})")
    print(f"\tn=3: {gauss_legenre(f6, 0.5, 5.0, 3):.6f} (Blad = {abs(dokladne_rozw6 - gauss_legenre(f6, 0.5, 5.0, 3))})")
    print(f"\tn=4: {gauss_legenre(f6, 0.5, 5.0, 4):.6f} (Blad = {abs(dokladne_rozw6 - gauss_legenre(f6, 0.5, 5.0, 4))})")
    print(f"Prostokaty: {m_prostokat(f6, 0.5, 5.0, n_por):.6f}")
    print(f"Trapezy: {m_trapez(f6, 0.5, 5.0, n_por):.6f}")
    print(f"Simson: {Simpson(f6, 0.5, 5.0, n_por):.6f}")    

if __name__ == "__main__":
    main()