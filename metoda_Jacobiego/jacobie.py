import numpy as np

def odczytaj_dane_z_pliku(plik: str) -> np.ndarray:
    dane = []
    with open(plik, 'r', encoding='utf-8') as f:
        for linia in f:
            # strip() usuwa niewidoczne znaki z początku i końca 
            oczyszczona_linia = linia.strip()
            if oczyszczona_linia:
                wiersz = [float(x) for x in oczyszczona_linia.split()]
                dane.append(wiersz)
    return np.array(dane)

def diagonal_domination(A):
    n = len(A)
    weakly_dominant = True
    strict_in_one_row = False

    for i in range(n):
        diagonal = abs(A[i,i])
        sum_without_diagonal = sum(abs(A[i,j]) for j in range(n) if i != j)

        if diagonal < sum_without_diagonal:
            weakly_dominant = False
        
        # Sprawdzanie czy co najmniej w 1 wierszu jest dominacja ostra
        if diagonal > sum_without_diagonal:
            strict_in_one_row = True

    
    if weakly_dominant and strict_in_one_row:
        print("Macierz jest diagonalnie słabo dominująca i zachodzi dominacja ostra w co najmniej jednym wierszu.")
    elif weakly_dominant:
        print("Macierz jest tylko diagonalnie słabo dominująca.")
    else:
        print("Macierz jest diagonalnie słabo dominująca.")

def Jacobie_approach(A, b, max_i, epsilon=None):
    n = len(A)
    D = np.diag(A)
    L_U = A - np.diag(D)
    D_inverse = np.diag(1/D)

    x = np.zeros(n) # wektor startowy
    iteration = 0
    iteration_error = np.zeros(n)

    while iteration < max_i:
        x_new = D_inverse @ (b - L_U @ x) # wzór iteracyjny
        
        iteration_error = np.abs(x_new - x)

        # Warunek stopu po osiągnięciu epsilon
        if epsilon is not None:
            if np.all(iteration_error < epsilon):
                x = x_new
                iteration += 1
                break

        x = x_new
        iteration += 1
        
    return x, iteration, iteration_error

def zadanie_1():
   
    matrix_extend = odczytaj_dane_z_pliku("dane.txt")

    A = matrix_extend[:, :-1]
    b = matrix_extend[:, -1]

    print("Macierz rozszerzona [A|b]: \n", matrix_extend)
    diagonal_domination(A)
    

    wybor = input("Wybierz warunek stopu (1 - ilość iteracji, 2 - warunek epsilon): ")

    if wybor == '1':
        zad1_iter = int(input("Podaj ilość iteracji: "))
        x_jacobi, done_iter, error = Jacobie_approach(A, b, zad1_iter)

        print(f"\nWynik po {done_iter} iteracjach:")
        print("Rozwiązanie układu:")
        for index, val in enumerate(x_jacobi):
            print(f"x[{index}] = {val:.6f} (błąd: {error[index]:.6e})")

    elif wybor == '2':
        epsilons = [0.001, 0.000001] 
        limit_i = 10000 
        
        for eps in epsilons:
            print(f"\nepsilon = {eps} ")
            x_jacobi, done_iter, error = Jacobie_approach(A, b, limit_i, epsilon=eps)

            print(f"Ilość wykonanych iteracji: {done_iter}")
            print("Rozwiązanie układu równań:")
            for index, val in enumerate(x_jacobi):
                print(f"x[{index}] = {val:.6f} (obliczony błąd: {error[index]:.6e})")
    else:
        print("Błędny wybór")

if __name__ == "__main__":
    zadanie_1()