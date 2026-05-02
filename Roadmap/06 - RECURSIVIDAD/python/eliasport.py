"""
EJERCICIO:
Entiende el concepto de recursividad creando una función recursiva que imprima
números del 100 al 0.
"""

def cuenta_atras(n): 
    if n < 0: 
        return 
    print(n)
    cuenta_atras(n - 1)

def factorial(n): 
    if n == 0: 
        return 1
    print(n)
    return n * factorial(n - 1)

def fibonacci(n): 
    if n == 0: 
        return 0
    elif n == 1: 
        return 1
    else: 
        print(n) 
        return fibonacci(n - 1) + fibonacci(n - 2)

def main(): 
    cuenta_atras(100)
    print("\n")
    
    print(factorial(5))
    print("\n")

    print(fibonacci(10))

# main()


"""
DIFICULTAD EXTRA (opcional):
Utiliza el concepto de recursividad para:
- Calcular el factorial de un número concreto (la función recibe ese número).
- Calcular el valor de un elemento concreto (según su posición) en la 
sucesión de Fibonacci (la función recibe la posición).
"""

def factorial_num(n): 
    if n == 0: 
        return 1
    return n * factorial_num(n - 1)

print(factorial_num(10))