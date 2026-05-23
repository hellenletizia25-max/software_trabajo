from abc import ABC, abstractmethod

class Servicio(ABC):

    def __init__(self, nombre, precio_base):
        self.nombre = nombre
        self.precio_base = precio_base

    @abstractmethod
    def calcular_costo(self):
        pass

    @abstractmethod
    def descripcion(self):
        pass


class ReservaSala(Servicio):

    def __init__(self, horas):
        super().__init__("Reserva de Sala", 50)
        self.horas = horas

    def calcular_costo(self):
        return self.precio_base * self.horas

    def descripcion(self):
        return f"Reserva de sala por {self.horas} horas"


class AlquilerEquipo(Servicio):

    def __init__(self, dias):
        super().__init__("Alquiler de Equipo", 30)
        self.dias = dias

    def calcular_costo(self):
        return self.precio_base * self.dias

    def descripcion(self):
        return f"Alquiler por {self.dias} días"


class AsesoriaEspecializada(Servicio):

    def __init__(self, sesiones):
        super().__init__("Asesoría Especializada", 100)
        self.sesiones = sesiones

    def calcular_costo(self):
        return self.precio_base * self.sesiones

    def descripcion(self):
        return f"Asesoría de {self.sesiones} sesiones"