from cliente import Cliente
from servicio import ReservaSala, AlquilerEquipo, AsesoriaEspecializada
from reserva import Reserva

print("=== SIMULACIÓN SOFTWARE FJ ===")

operaciones = []

# Operaciones válidas
try:
    cliente1 = Cliente("Ana", "ana@email.com")
    servicio1 = ReservaSala(3)

    reserva1 = Reserva(cliente1, servicio1)
    reserva1.confirmar()

    operaciones.append(reserva1)

except Exception as e:
    print(e)

# Operación inválida
try:
    cliente2 = Cliente("", "correo_invalido")

except Exception as e:

    with open("logs.txt", "a") as log:
        log.write(f"Error de cliente: {str(e)}\n")

    print("Error controlado:", e)

# Más simulaciones
for i in range(1, 9):

    try:

        cliente = Cliente(f"Cliente{i}", f"cliente{i}@mail.com")

        if i % 3 == 0:
            servicio = ReservaSala(i)

        elif i % 3 == 1:
            servicio = AlquilerEquipo(i)

        else:
            servicio = AsesoriaEspecializada(i)

        reserva = Reserva(cliente, servicio)
        reserva.confirmar()

        operaciones.append(reserva)

    except Exception as e:

        with open("logs.txt", "a") as log:
            log.write(f"Error en simulación: {str(e)}\n")

        print("Error:", e)

print(" RESERVAS ")

for reserva in operaciones:
    print(reserva.mostrar_reserva())