class Notificador:
    def __init__(self, tipo, destinatario, mensaje=None):
        self.tipo = tipo
        self.destinatario = destinatario
        self.mensaje = mensaje   

     def enviar_mensaje(self):
        print(f"Email a {self.destinatario}: {self.mensaje}")


