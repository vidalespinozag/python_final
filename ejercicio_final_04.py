import datetime


def decorador_hora(funcion):
    def envoltura(*args, **kwargs):
        ahora = datetime.datetime.now()
        print("El decorador está siendo ejecutado a "
              "las {} con {} minutos y {} segundos."
              .format(ahora.hour, ahora.minute, ahora.second))

        suma = sum(args) + sum(kwargs.values())
        print("La suma de todos los valores es: {}".format(suma))

        resultado = funcion(*args, **kwargs)
        return resultado
    return envoltura


@decorador_hora
def mayor_numero(*args, **kwargs):
    numeros = list(args) + list(kwargs.values())
    mayor = max(numeros)
    print("El número mayor es: {}".format(mayor))
    return mayor


print("--- Ejemplo 1 ---")
mayor_numero(5, 8, 12, 3, 9, 2)

print("--- Ejemplo 2 ---")
mayor_numero(1, 4, 7, 10, value_7=15, value_8=22, value_9=45)

print("--- Ejemplo 3 ---")
mayor_numero(100, 50, 60, 10, value_extra=200)
