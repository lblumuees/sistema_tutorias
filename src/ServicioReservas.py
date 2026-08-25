class ServicioReservas:
    def __init__(self, notificador):
        self.notificador = notificador

    def crear_reserva(self, estudiante, tutoria, fecha):
        if tutoria.evaluar_disponibilidad():
            
            #pendiente contador reserva
            reserva = Reserva(id=1, estudiante=estudiante, tutoria=tutoria, fecha=fecha)
            tutoria.asignar_reserva(reserva)
            self.notificador.destinatario=estudiante.email
            self.notificador.mensaje="Reserva creada exitosamente"
            self.notificador.enviar_mensaje()
            return reserva
        else:
            print("No se pudo crear la reserva, tutoría no disponible")
            return None

    def procesar_reserva(self, reserva):
        reserva.confirmar()
        self.notificador.mensaje="Reserva procesada correctamente"
        self.notificador.enviar_mensaje()