from excepciones import ReservaError

class Reserva:

    def __init__(self, cliente, servicio):
        self.cliente = cliente
        self.servicio = servicio
        self.estado = "Pendiente"

    def confirmar(self):

        try:
            costo = self.servicio.calcular_costo()

            if costo <= 0:
                raise ReservaError("Costo inválido")

        except Exception as e:

            with open("logs.txt", "a") as log:
                log.write(f"Error al confirmar reserva: {str(e)}\n")

            raise ReservaError("No se pudo confirmar la reserva") from e

        else:
            self.estado = "Confirmada"

            with open("logs.txt", "a") as log:
                log.write("Reserva confirmada correctamente\n")

            print("Reserva confirmada")

        finally:
            print("Proceso de reserva finalizado")

    def mostrar_reserva(self):
        return (
            f"{self.cliente.mostrar_info()} | "
            f"{self.servicio.descripcion()} | "
            f"Estado: {self.estado}"
        )