"""
Ejercicio
- Muestra ejemplos de creación de todas las escructuras soportadas por defecto en tu lenguaje
- Utiliza operaciones de inserción, borrado, actualización y ordenación
"""

def listas(): 
    print("Listas: ")
    lista = [1, 2, 3, 4, 5]
    print(f"Lista inicial: {lista}")
    lista.append(6)
    print(f"Lista añandiendo un elementos: {lista}")
    lista.remove(3)
    print(f"Lista eliminando un elemento: {lista}")
    lista.pop()
    print(f"Lista eliminando especificamente el último elemento: {lista}")
    lista[0] = 10
    print(f"Lista actualizando un elemento: {lista}")
    lista.sort(reverse=True)
    print(f"Lista ordenada: {lista}")
    lista.reverse()
    print(f"Lista invertida: {lista}")
    lista.clear()
    print(f"Lista vaciada: {lista}")


def tuplas(): 
    print("\nTuplas: ")
    tupla = (1, 2, 3, 4, 5)
    print(f"Tupla inicial: {tupla}")
    
    print(f"Accediendo a un elemento de la tupla: {tupla[0]}")

    print(f"Intentando modificar un elemento de la tupla (esto dará error):")
    try: 
        tupla[0] = 10
    except TypeError as e: 
        print(f"Error: Las tuplas no se pueden modificar.")


def arrays(): 
    print("\nArrays: ")
    import array
    array_ejemplo = array.array('i', [1, 2, 3, 4, 5])
    print(f"Array inicial: {array_ejemplo}")

    array_ejemplo.append(6)
    print(f"Array añadiendo un elemento: {array_ejemplo}")
    
    array_ejemplo.remove(3)
    print(f"Array eliminando un elemento: {array_ejemplo}")
    
    array_ejemplo[0] = 10
    print(f"Array actualizando un elemento: {array_ejemplo}")

    array_ejemplo = array.array('i', sorted(array_ejemplo, reverse = True))
    print(f"Array ordenado de mayor a menor: {array_ejemplo}")

    array_ejemplo = array.array('i', sorted(array_ejemplo))
    print(f"Array ordenado de menor a mayor: {array_ejemplo}")


def cadenas(): 
    print("\nCadenas:")
    cadena = "Hola, mundo"
    print(f"Cadena inicial: {cadena}")

    cadena = cadena.replace("mundo", "python")
    print(f"Cadena actualizando 'mundo' a 'python': {cadena}")

    cadena = cadena.replace("python", "")
    print(f"Cadena eliminando una palabra: {cadena}")

    cadena = "Hola, mundo"

    cadena = cadena + " , python"
    print(f"Cadena añadiendo una palabra: {cadena}")


def conjuntos(): 
    print("\nConjuntos:")
    conjunto = {1, 2, 3, 4, 5}

    print(f"Conjunto inicial: {conjunto}")

    conjunto.add(6)
    print(f"Conjunto añadiendo un elemento: {conjunto}")

    conjunto.add(3)
    print(f"Conjunto añadiendo un elemento repetido (no se añade): {conjunto}\tEl elemento ya existe dentro del conjunto")

    conjunto.remove(2)
    print(f"Conjunto eliminando un elemento: {conjunto}")

    conjunto.discard(10)
    print(f"Conjunto eliminando un elemento que no existe (no da error): {conjunto}\tEl elemento no existe dentro del conjunto")

    conjunto.pop()
    print(f"Conjunto eliminando el primer elemento: {conjunto}")

    conjunto.update({7, 8, 9})
    print(f"Conjunto añadiendo varios elementos en una misma operación: {conjunto}")

    print(f"Conjunto ordenado: {sorted(conjunto)}")

    print(f"Conjunto ordenado inversamente: {sorted(conjunto, reverse=True)}")


def conjuntos_inmutables(): 
    print("\nConjuntos inmutables:")
    conjunto = frozenset([1, 2, 3, 4, 5])
    print(f"Conjunto inmutable inicial: {conjunto}")

    print(f"Tratando de añadir un valor: ")
    try: 
        conjunto.add(6)
    except AttributeError as e: 
        print(f"\tError: No se pueden modificar los conjuntos inmutables.")
    
    print(f"Tratando de eliminar un valor: ")
    try: 
        conjunto.remove(2)
    except AttributeError as e: 
        print(f"\tError: No se pueden modificar los conjuntos inmutables.")


def diccionarios(): 
    print("\nDiccionarios:")
    diccionario = {
        "llave1" : "valor1", 
        "llave2" : "valor2", 
        "llave3" : "valor3"
    }

    print(f"Diccionario inicial: {diccionario}")

    print(f"Accediendo a un valor mediante su llave: {diccionario["llave1"]}")
    
    diccionario["llave4"] = "valor4"    
    print(f"Diccionario añadiendo un nuevo valor con su llave: {diccionario}")

    diccionario["llave2"] = "valor_actualizado"
    print(f"Diccionario actualizando el valor de una llave existente: {diccionario}")

    diccionario.pop("llave3")
    print(f"Diccionario eliminando un valor mediante su llave: {diccionario}")

    print(f"Diccionario ordenado de manera inversa: {sorted(diccionario, reverse = True)}")
    print(f"Diccionario ordenado de manera normal: {sorted(diccionario)}")


def diccionario_ordenado(): 
    print("\nDiccionario ordenado:")
    from collections import OrderedDict
    diccionario = OrderedDict(
        {
            "primero" : "uno",
            "segundo" : "dos",
            "tercero" : "tres"
        }
    )

    print(f"Diccionario ordenado inicial: {diccionario}")

    diccionario["cuarto"] = "cuatro"
    print(f"Diccionario ordenado insertando un nuevo valor: {diccionario}")

    diccionario.pop("segundo")
    print(f"Diccionario ordenado eliminando un valor: {diccionario}")

    diccionario["primero"] = "uno_actualizado"
    print(f"Diccionario ordenado actualizando un valor: {diccionario}")


def defaultdict_(): 
    print("\nDefaultDict:")
    from collections import defaultdict
    diccionario = defaultdict(int)
    diccionario2 = defaultdict(str)
    diccionario["valor uno"] += 1
    diccionario["valor dos"] += 2
    diccionario["valor tres"] += 3

    diccionario2["valor uno"] += "uno"
    diccionario2["valor uno"] += " dos"

    print(f"Diccionario defaultdict inicial: {diccionario}")
    print(f"Diccionario2 defaultdict inicial: {diccionario2}")
    
    diccionario["valor cuatro"] += 4
    print(f"Diccionario defaultdict añadiendo un nuevo valor: {diccionario}")





def pilas(): 
    pilas_lista()
    
    pilas_deque()

def pilas_lista(): 
    print("Pilas utilizando listas.")

def pilas_deque(): 
    print("Pilas utilizando deque.")


def estructuras(): 
    listas()
    
    tuplas()

    arrays()

    cadenas()

    conjuntos()

    conjuntos_inmutables()

    diccionarios()

    diccionario_ordenado()

    defaultdict_()

    # pilas()

    # colas()

    # montones_binarios()

    # max_heap()

    # colas_prioridad()





# estructuras()


"""
Dificultad extra: 
Crea una agenda de contactos por terminal 
- Debes implementar funcionalidades de busqueda, inserción, actualización y eliminacióin de contactos 
- Cada contacto debe tener un nombre y un número de teléfono 
- El proghrama solicita en primer lugar cuál es la operación que se quiere realizar, y a continuación los datos necesarios para llevarla a cabo
- El programa no puede dejar introducir números de teléfono no numéricos y con más de 11 dígitos (o el número de dígitos que quieras)
- También se debe proponer una operación de finalización del programa
"""
import array

class Contacto: 
    nombre: str
    telefono: str
    def __init__(self, nombre, telefono):
        self.nom = nombre
        self.tel = telefono
    
    def __str__(self):
        return f"Nombre: {self.nom} - Teléfono: {self.tel}"

def agenda_nombres(agenda): 
    nombre = []
    for contacto in agenda: 
        nombre.append(contacto.nom)
    return nombre 

def agenda_telefonos(agenda): 
    telefono = []
    for contacto in agenda: 
        telefono.append(contacto.tel)
    return telefono

def buscar_contacto(nombres, telefonos): 
    dato = input("Introduce el nombre o el número del contacto a buscar: ")
    if dato in nombres: 
        print(f"Contacto encontrado: {dato} - {telefonos[nombres.index(dato)]}")
        return nombres.index(dato)
    elif dato in telefonos: 
        print(f"Contacto encontrado - {nombres[telefonos.index(dato)]} - {dato}")
        return telefonos.index(dato)
    else: 
        print("Contacto no encontrado o no existe en la agenda.")
        return None


def verificar_contacto(agenda, n, t, nombres, telefonos): 
    if n in nombres: 
        print(f"Error: Este contacto ya existe: {n} con el número: {telefonos[nombres.index(n)]}")
    elif t in telefonos: 
        print(f"Error: Este contacto ya existe: {t} con el nombre: {nombres[telefonos.index(t)]}")
    else: 
        agenda.append(Contacto(n, t))
        print(f"Contacto añadido: Nombre: {n} - Telefono: {t}")

def insertar_contacto(agenda, nombres, telefonos):
    print("insertar contacto")
    nombre = input("Introduce el nombre del contacto: ")
    telefono = input("Introduce el nro de teléfono del contacto: ")
    verificar_contacto(agenda, nombre, telefono, nombres, telefonos)



def verificar_telefono(t):
    if t.isdigit() and len(t) == 10: 
        return True
    else: 
        print("Error: El número de teléfono no cumple con las condiciones. Ser numérico y tener 10 digitos")
        return False

def verificar_nombre(n): 
    if len(n) > 0 and n.replace(" ", "").isalpha():
        return True
    else: return False

def verificar_cambios(agenda, i, n, t): 
    if verificar_nombre(n): 
        if verificar_telefono(t): 
            agenda[i].nom = n
            agenda[i].tel = t
            print(f"Datos actualizados: {agenda[i].nom} - {agenda[i].tel}")
        else: 
            agenda[i].nom = n
            print(f"Nombre actualizado: {agenda[i].nom} - {agenda[i].tel}")
    elif verificar_telefono(t): 
        agenda[i].tel = t
        print(f"Teléfono actualizado: {agenda[i].nom} - {agenda[i].tel}")

def actualizar_datos(agenda, nombres, telefonos, dato): 
    # print("Actuzando datos del contacto.")
    if dato in nombres: 
        indice = nombres.index(dato)
        print(f"Contacto encontrado: {dato} - {telefonos[indice]}")
        nuevo_nombre = input("Introduce el nuevo nombre del contacto (dejar en blanco para no cambiar): ")
        nuevo_telefono = input("Introduce el nuevo número del contacto (dejar en blanco para no cambiar): ")
        # falta completar esta función, verificar el nuevo número y nuevo telefono
        verificar_cambios(agenda, indice, nuevo_nombre, nuevo_telefono)       

        # if len(nuevo_telefono) == 10: 
        #     agenda[indice].tel = nuevo_telefono
        # falta agregar otra sentencia para verificar en el caso de que el dato sea el número telefónico

def actualizar_contacto(agenda, nombres, telefonos): 
    print("Actualizar contacto")
    dato = input("Introduce el nombre o el número del contacto a actualizar: ")
    actualizar_datos(agenda, nombres, telefonos, dato)


def verificar_eliminacion(agenda, dato): 
    confirmacion = input(f"¿Estás seguro de que deseas eliminar el contacto '{agenda[dato].nom} - {agenda[dato].tel}'? (s/n): ")
    if confirmacion.lower() == "s": 
        eliminado = agenda.pop(dato)
        print(f"Contacto eliminado: {eliminado.nom} - {eliminado.tel}")
    else : 
        print("Eliminación cancelada.")

def eliminar_contacto(agenda, nombres, telefonos): 
    print("Eliminar contacto")
    # dato = input("Introduce el nombre o el número del contacto a eliminar: ")
    index = buscar_contacto(nombres, telefonos)
    if index != None: 
        verificar_eliminacion(agenda, index)
    # verificar_eliminacion(agenda, index)

def mostrar_contactos(agenda): 
    cont = 0
    print("Listado de contactos:")
    for contacto in agenda: 
        print(f"{contacto.nom} - {contacto.tel}")
        cont += 1
    print(f"Total de contacto: {cont}")

def verificar_opcion(opcion, agenda): 
    nombres = agenda_nombres(agenda)
    telefonos = agenda_telefonos(agenda)
    match opcion: 
        case "1": 
            buscar_contacto(nombres, telefonos)
        case "2": 
            insertar_contacto(agenda, nombres, telefonos)
        case "3":
            actualizar_contacto(agenda, nombres, telefonos)
        case "4": 
            eliminar_contacto(agenda, nombres, telefonos)
        case "5": 
            mostrar_contactos(agenda)
        case "6": 
            print("Saliendo del programa...")
            exit()
        case _: 
            print("Opcion no valida, Intenta de nuevo.")

def opciones(): 
    print("1. Buscar contacto\n2- Añadir Contacto\n3- Actualizar datos de un contacto\n4- Eliminar contactos\n5- Mostrar todos los contactos\n6- Salir")

def menu_principal(agenda): 
    while True:    
        print("\nMenú Principal")
        opciones()
        opcion = input("Elige una opción: ")
        verificar_opcion(opcion, agenda)


# agenda = {}
agenda = []

# agenda["Ana"] = "0992837465"
# agenda["Luis"] = "0984729103"
# agenda["Carla"] = "0973849201"
# agenda["Pedro"] = "0967382910"
# agenda["Sofia"] = "0958392017"
# agenda["Diego"] = "0947382912"
# agenda["Valeria"] = "0938472910"
# agenda["Javier"] = "0923849203"
# agenda["Camila"] = "0917384920"
# agenda["Tomás"] = "0903847291"

agenda.append(Contacto("Ana", "0992837465"))
agenda.append(Contacto("Luis", "0984729103"))
agenda.append(Contacto("Carla", "0973849201"))
agenda.append(Contacto("Pedro", "0967382910"))
agenda.append(Contacto("Sofia", "0958392017"))
agenda.append(Contacto("Diego", "0947382912"))
agenda.append(Contacto("Valeria", "0938472910"))
agenda.append(Contacto("Javier", "0923849203"))
agenda.append(Contacto("Camila", "0917384920"))
agenda.append(Contacto("Tomás", "0903847291"))

# print(agenda)
print("\nAgenda de contactos:")
menu_principal(agenda)


