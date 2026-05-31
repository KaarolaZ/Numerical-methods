import numpy as np
import time 


def generuj_macierz(n: int):
    # Generujemy losowe wartości od 1 do 10
    A = np.random.rand(n, n) * 10
    b = np.random.rand(n) * 10
    
    # Modyfikacja przekątnej, aby zapewnić zbieżność metody Jacobiego (dominacja ostra)
    for i in range(n):
        # Suma modułów elementów w wierszu poza przekątną
        suma_poza_przekatna = np.sum(np.abs(A[i, :])) - np.abs(A[i, i])
        # Ustawiamy element na przekątnej tak, aby był większy od tej sumy
        A[i, i] = suma_poza_przekatna + np.random.rand() * 5 + 1
        
    return A, b

def diagonal_domination(A):
    n = len(A)
    weakly_dominant = True
    strict_in_one_row = False

    for i in range(n):
        diagonal = abs(A[i,i])
        sum_without_diagonal = sum(abs(A[i,j]) for j in range(n) if i != j)

        if diagonal < sum_without_diagonal:
            weakly_dominant = False
        if diagonal > sum_without_diagonal:
            strict_in_one_row = True

    if weakly_dominant and strict_in_one_row:
        pass 
    elif weakly_dominant:
        print("Macierz jest tylko diagonalnie słabo dominująca.")
    else:
        print("Macierz nie jest diagonalnie słabo dominująca.")

def Jacobie_approach(A, b, max_i, epsilon=None):
    n = len(A)
    D = np.diag(A)
    L_U = A - np.diag(D)
    D_inverse = np.diag(1/D)

    x = np.zeros(n)
    iteration = 0
    iteration_error = np.zeros(n)

    while iteration < max_i:
        x_new = D_inverse @ (b - L_U @ x)
        iteration_error = np.abs(x_new - x)

        if epsilon is not None:
            if np.all(iteration_error < epsilon):
                x = x_new
                iteration += 1
                break

        x = x_new
        iteration += 1
        
    return x, iteration, iteration_error

def final_outcome_2():
    
    rozmiary_n = int(input("Podaj rozmiar macierzy: "))
    
    epsilon = 0.000001
    limit_i = 10000 


    A, b = generuj_macierz(rozmiary_n)
    diagonal_domination(A) 

        
    start_gauss = time.time()
    gauss_wynik = np.linalg.solve(A, b) # metoda wbudowana - Gauss
    czas_gauss = time.time() - start_gauss

    #Jacobi
    start_jacobi = time.time()
    jacobi_wynik, wykonane_iter, _ = Jacobie_approach(A, b, limit_i, epsilon)
    czas_jacobi = time.time() - start_jacobi

       
    
    max_blad = np.max(np.abs(jacobi_wynik - gauss_wynik))

    print(f"Rozmiar: {rozmiary_n} \nCzas Gauss:{czas_gauss:<15.6f} \nCzas Jacobie: {czas_jacobi:<15.6f} \nLiczba iteracji: {wykonane_iter:<10} \nMax blad: {max_blad:.5e}")

if __name__ == "__main__":
    final_outcome_2()