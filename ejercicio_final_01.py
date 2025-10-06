class Persona:
    def __init__(self, nombre, edad, nacionalidad="peruana", saldo=0.0):
        self.nombre = nombre
        self.edad = edad
        self.nacionalidad = nacionalidad
        self.saldo = saldo

    def actualizar_nombre(self, nombre):
        self.nombre = nombre

    def actualizar_edad(self, edad):
        if edad > 0:
            self.edad = edad
        else:
            print("Edad inválida. Debe ser mayor que 0.")

    def cumplir_anios(self):
        self.edad += 1

    def mostrar_saldo(self):
        print("{} tiene un saldo de: S/{}".format(self.nombre, self.saldo))

    def transferir(self, destino, monto):
        if self.saldo < monto:
            print("Saldo insuficiente.")
        else:
            self.saldo -= monto
            destino.saldo += monto
            print("Transferencia de S/{} "
                  "realizada de {} a {}."
                  .format(monto, self.nombre, destino.nombre))


class Empleado(Persona):
    def __init__(self,
                 nombre,
                 edad,
                 sueldo,
                 nacionalidad="peruana",
                 saldo=0.0):
        super().__init__(nombre, edad, nacionalidad, saldo)
        self.sueldo = sueldo

    def aumento_sueldo(self, porcentaje=0.30):
        aumento = self.sueldo * porcentaje
        self.sueldo += aumento
        print("{} recibió un aumento. Nuevo sueldo: S/{}"
              .format(self.nombre, self.sueldo))

    def prediccion(self, anio_objetivo, edad_param=None):
        anio_actual = 2025
        anios_diferencia = anio_objetivo - anio_actual
        if edad_param is not None:
            if edad_param < self.edad:
                print("No es posible realizar la operación.")
                return
            else:
                edad_futura = edad_param
        else:
            edad_futura = self.edad + anios_diferencia
        print("En el año {} tendrá {} años."
              .format(anio_objetivo, edad_futura))


empleado1 = Empleado("Vidal", 30, 2000.0, saldo=1500.0)
empleado2 = Empleado("Hugo", 25, 2500.0, saldo=1300.0)

print("\n--- Aumentos de sueldo ---")
empleado1.aumento_sueldo()
empleado1.aumento_sueldo(0.10)
print("Sueldo final de {}: S/{}".format(empleado1.nombre, empleado1.sueldo))

print("\n--- Transferencias ---")
empleado1.mostrar_saldo()
empleado2.mostrar_saldo()
empleado1.transferir(empleado2, 200)
empleado1.mostrar_saldo()
empleado2.mostrar_saldo()
empleado2.transferir(empleado1, 1000)

print("\n--- Predicciones ---")
empleado1.prediccion(2030)
empleado2.prediccion(2030, edad_param=20)
empleado2.prediccion(2030, edad_param=30)
