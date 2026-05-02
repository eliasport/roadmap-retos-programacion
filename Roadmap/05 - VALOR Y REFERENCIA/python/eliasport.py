"""
EJERCICIO:
- Muestra ejemplos de asignación de variables "por valor" y "por referencia", según
su tipo de dato.
- Muestra ejemplos de funciones con variables que se les pasan "por valor" y 
"por referencia", y cómo se comportan en cada caso en el momento de ser modificadas.
(Entender estos conceptos es algo esencial en la gran mayoría de lenguajes)
"""
def tipos_inmutables(): 
    # tipos inmutables(por valor)
    # los tipos inmutables, como números, cadenas, tuplas, etc, se comportan como si se asignaran por valor. Esto significa que al asignar una variable a otra, se copia el valor. y cualquier cambio en una no afecta a la otra. 
    a = 10 
    b = a

    b = 20 

    print(f"a: {a}, b: {b}")

    str1 = "Hola"
    str2 = str1

    str2 = "adios"

    print(f"str1: {str1}, str2: {str2}")

def tipos_mutables(): 
    # tipos mutables (por referencia)
    # Para tipos mutabhles, com listas (list), diccionarios (dict) y conjuntos (set), la asignación no copia el valor, sino que ambas variables apuntan al mismo objeto en memoria. Cambiar el contenido del objeto afecta a ambas variables. 
    lista1 = [1, 2, 3]
    lista2 = lista1

    print(f"\nInicialmente: Lista1: {lista1}, Lista2: {lista2}")

    lista2.append(4)

    print(f"Lista1: {lista1}, Lista2: {lista2}")

def copia_superficial(): 
    # Si necesitas que una variable mutable no comparta referencia, puedes usar una copia explícita: 
    import copy 
    original = [1, 2, 3]
    copia = original.copy()

    print(f"\nOriginal: {original}, Copia: {copia}")

    copia.append(4)

    print(f"Original: {original}, Copia: {copia}")

def copia_profunda(): 
    import copy
    nested = [[1, 2], [3, 4]]
    deep_copia = copy.deepcopy(nested)

    print(f"\nOriginal: {nested}, Deep Copia: {deep_copia}")

    deep_copia[0].append(5)

    print(f"Original: {nested}, Deep Copia: {deep_copia}")

def asignacion_valor(): 
    tipos_inmutables()
    tipos_mutables()
    copia_superficial()
    copia_profunda()

print("Asignación de variables por valor")
# La asignación de variables por valor significa que se copia el valor de una variable en otra. Sin embargo, es importante entender como funciona esto dependiendo del tipo de dato: 

# asignacion_valor()


"""
DIFICULTAD EXTRA (opcional):
Crea dos programas que reciban dos parámetros (cada uno) definidos como
variables anteriormente.
- Cada programa recibe, en un caso, dos parámetros por valor, y en otro caso, por referencia.
Estos parámetros los intercambia entre ellos en su interior, los retorna, y su retorno
se asigna a dos variables diferentes a las originales. A continuación, imprime
el valor de las variables originales y las nuevas, comprobando que se ha invertido
su valor en las segundas.
Comprueba también que se ha conservado el valor original en las primeras.
"""

def programa1(a, b): 
    a, b = b, a
    return a, b

num1 = 5
num2 = 10

r1, r2 = programa1(num1, num2)
print(f"\nInicial: num1: {num1}, num2: {num2}\nResultado: nuevo_num1: {r1}, nuevo_num2: {r2}")


def programa2(a:list, b:list): 
    a, b = b, a
    return a, b

lista1 = [1, 2, 3]
lista2 = [4, 5, 6]

r1, r2, = programa2(lista1, lista2)
print(f"\nInicial: lista1: {lista1}, lista2: {lista2}\nResultado: nuevo_lista1: {r1}, nuevo_lista2: {r2}")