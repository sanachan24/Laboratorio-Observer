
# Sistema encargado de gestionar las noticias

class SistemaNoticias:

    def __init__(self):
        self.observadores = []

    # Registrar un nuevo observador
    def agregar_observador(self, observador):
        self.observadores.append(observador)

    # Eliminar un observador
    def eliminar_observador(self, observador):
        if observador in self.observadores:
            self.observadores.remove(observador)

    # Notificar a todos los observadores
    def notificar_observadores(self, noticia):
        for observador in self.observadores:
            observador.actualizar(noticia)

    # Publicar una noticia
    def publicar_noticia(self, noticia):
        print(f"\nNueva noticia: {noticia}")
        self.notificar_observadores(noticia)
