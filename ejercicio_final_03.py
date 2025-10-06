import datetime


def conteo(funcion):
    def envoltura(*args, **kwargs):
        cantidad = len(args) + len(kwargs)
        if cantidad <= 1:
            print("Debe ingresar más de un "
                  "parámetro para ejecutar la función.")
            return
        resultado = funcion(*args, **kwargs)
        print("La función fue ejecutada exitosamente.")
        return resultado
    return envoltura


@conteo
def registrar_alumno(nombre, edad, hora, minuto, n1, n2, n3, n4):
    promedio = (n1 + n2 + n3 + n4) / 4
    print("{} de {} años ha sido registrado a las {} horas con {} minutos."
          .format(nombre, edad, hora, minuto))
    print("El promedio del estudiante es: {:.2f}".format(promedio))


ahora = datetime.datetime.now()
registrar_alumno("Vidal", 26, ahora.hour, ahora.minute, 15, 18, 17, 20)

registrar_alumno("Hugo",)
