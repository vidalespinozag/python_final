import random


def generar_lista_aleatoria(x):
    try:
        x = int(x)
        lista = []
        for i in range(x):
            lista.append(random.randint(1, 100))
        print("Lista generada: {}".format(lista))

        try:
            indice = int(input("Ingrese un índice para "
                               " un elemento de la lista: "))
            print("Elemento en el índice {}: {}".format(indice, lista[indice]))
        except ValueError:
            print("Debe ingresar un número entero como índice.")
        except IndexError:
            print("El índice no existe en la lista.")

        return lista

    except ValueError:
        print("Error: X debe ser un número entero.")
        return []


def obtener_no_repetidos(lista):
    no_repetidos = []
    for n in lista:
        if n not in no_repetidos:
            no_repetidos.append(n)
    print("Lista sin números repetidos: {}".format(no_repetidos))
    return no_repetidos


def ordenar_lista(lista):
    descendente = sorted(lista, reverse=True)
    ascendente = sorted(lista)
    print("Lista ordenada de mayor a menor: {}".format(descendente))
    print("Lista ordenada de menor a mayor: {}".format(ascendente))
    return descendente, ascendente


def mayor_par(lista):
    pares = []
    for n in lista:
        if n % 2 == 0:
            pares.append(n)
    if len(pares) > 0:
        mayor = max(pares)
        print("El mayor número par es: {}".format(mayor))
        return mayor
    else:
        print("No hay números pares en la lista.")
        return None
