class Reserva:
    def __init__(self, id, estudiante, tutoria, fecha):
        self.id = id
        self.fecha = fecha
        self.estado = "Pendiente"
        self.estudiante = estudiante
        self.tutoria = tutoria

    def confirmar(self):
        self.estado = "Confirmada"
        print(f"Reserva {self.id} confirmada")

    def cancelar(self):
        self.estado = "Cancelada"
        print(f"Reserva {self.id} cancelada")