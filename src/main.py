from estudiante import Estudiante
from docente import Docente
from tutoria import Tutoria
from reserva import Reserva
from notificador import Notificador
from servicio_reservas import ServicioReservas
from datetime import datetime

docente = Docente(1, "Juan Pérez")
estudiante = Estudiante(1, "Luis", "luis@example.com")
tutoria = Tutoria(1, "Álgebra", datetime(2026, 8, 24, 10, 0), docente)

notificador.destinatario=estudiante.email
notificador.mensaje=estudiante.email
notificador.enviar_mensaje()

servicio_reservas.crear_reserva(estudiante, tutoria, datetime.now())
servicio_reservas.procesar_reserva(reserva)