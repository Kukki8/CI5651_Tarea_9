import numpy as np
import math

np.set_printoptions(precision=4) 
np.random.seed(42) 

def verificarInversa(A, B, epsilon):

    n = A.shape[0]

    if epsilon <= 0 or epsilon >= 1:
        print("Epsilon debe estar en el rango (0, 1).")
        return None
    
    k = math.ceil(math.log2(1 / epsilon))
    print(f"El valor de k es: {k}")

    for i in range(k):
        r = np.random.randint(0, 2, size=(n, 1))
        y = B.dot(r)
        v = A.dot(y)
        u = r

        if not np.allclose(v, u):
            print(f"Resultado en iteración {i + 1}: Compuesto!")
            return False

    print("Resultado Final: Probablemente inversa~.")
    return True

# Ejemplo 1:
print("Ejemplo 1: Caso Verdadero (A * inv(A))")
A1 = np.array([[2, 1], [4, 3]], dtype=float)
B1 = np.linalg.inv(A1) 
verificarInversa(A1, B1, 0.01) 

# Ejemplo 2:
print("\nEjemplo 2: Caso Falso (B no es la inversa)")
A2 = np.array([[5, 0], [0, 5]], dtype=float)
B2 = np.array([[0.2, 0.001], [0, 0.2]], dtype=float)
verificarInversa(A2, B2, 0.01) 

# Ejemplo 3:
print("\nEjemplo 3: Matriz Grande (n=500)")
nGrande = 500
A3 = np.random.rand(nGrande, nGrande)
B3 = np.linalg.inv(A3)
epsilonGrande = 0.1

verificarInversa(A3, B3, epsilonGrande)