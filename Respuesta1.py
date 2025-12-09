import random

def bTestBase(a, n):
    s = 0 
    t = n - 1 
    
    while t % 2 == 0:
        s += 1
        t //= 2
    
    x = pow(a, t, n) 
    
    if x == 1 or x == n - 1:
        return True
    
    for i in range(1, s): 
        x = pow(x, 2, n)
        
        if x == n - 1:
            return True
            
    return False

def millRab(n):

    a = random.randint(2, n - 2) 
    print(f"  Base 'a' seleccionada: {a}")
    
    esPrimoProb = bTestBase(a, n)
    
    if esPrimoProb:
        print(f"  -> Prueba con a={a}: Pasada (Probable Primo)")
    else:
        print(f"  -> Prueba con a={a}: Fallida... (Testigo de Composición)")

    return esPrimoProb

def millRabRep(n, k):

    print("Iniciamos el Test de Miller-Rabin Repetido ")
    print(f"Número a evaluar: n = {n}")
    print(f"Iteraciones requeridas: k = {k}")

    if n <= 1: return False 
    if n == 2 or n == 3: return True 
    if n % 2 == 0: return False

    for i in range(1, k + 1):
        print(" ")
        print(f"Iteración {i} de {k}")

        if not millRab(n): 
            print(" ")
            print(f"Resultado final: Compuesto (Testigo encontrado en iteración {i})")
            return False 
            
    print(" ")
    print(f"Resultado final: Prbablemente primo... (Pasó {k} pruebas)")
    return True

# Ejemplo de uso:
n = 141061114106111410611
k = 10

millRabRep(n, k)