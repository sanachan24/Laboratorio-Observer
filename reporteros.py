
# Clase que representa a los reporteros

class Reportero:

    def __init__(self, nombre, sistema):
        self.nombre = nombre
        self.sistema = sistema

    # Enviar una noticia al sistema
    def enviar_noticia(self, noticia):
        print(f"\nEsperando noticia: {self.nombre} - {noticia}")
        self.sistema.publicar_noticia(noticia)
