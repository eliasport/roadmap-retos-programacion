

"""
Dificultad extra: 
Crea una función que reciba dos parámetros de tipo cadena de texto y retorne un número. 
- La función imprime todos los números del 1 al 100. Teniendo en cuenta que: 
    - Si el número es múltiplo de 2, muestra la cadena de texto del primero parámetro. 
    - Si el número es múltiplo de 5, muestra la cadena de texto del segundo parámetro. 
    - Si el número es múltiplo de 3 y de 5, muestra las dos cadenas de texto concatenadas. 
    - La función retorna el número de veces que se ha impreso el número en lugar de los textos.
"""

def funcion_parametros(cadena1, cadena2): 
    cont = 0
    for i in range(1, 100): 
        if i % 3 == 0 and i % 5 == 0: 
            print(f"{cadena1} {cadena2}")
        elif i % 3 == 0: 
            print(cadena1)
        elif i % 5 == 0: 
            print(cadena2)
        else:
            cont += 1
    
    return cont

# cadena1 = input("Introduce una cadena de texto:")
# cadena2 = input("Introduce otra cadena de texto: ")
cadena1 = "Moure"
cadena2 = "Dev"
resultado = funcion_parametros(cadena1, cadena2)
print(f"Números registrados: {resultado}")