
from abc import ABC, abstractmethod


# Interfaz del observador
class Observador(ABC):

    @abstractmethod
    def actualizar(self, noticia):
        pass


# Observador concreto: Página Web
class CanalWeb(Observador):

    def actualizar(self, noticia):
        print(f"Web - {noticia}")


# Observador concreto: Canal de televisión
class CanalTV(Observador):

    def actualizar(self, noticia):
        print(f"TV - {noticia}")


# Observador concreto: Aplicación móvil
class CanalApp(Observador):

    def actualizar(self, noticia):
        print(f"App - {noticia}")
