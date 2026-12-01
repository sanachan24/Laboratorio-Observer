
# Importación de las clases
from observador import CanalWeb, CanalTV, CanalApp
from noticias import SistemaNoticias
from reporteros import Reportero


# Crear el sistema de noticias
sistema = SistemaNoticias()


# Crear los tres canales de comunicación
canal_web = CanalWeb()
canal_tv = CanalTV()
canal_app = CanalApp()


# Registrar los canales en el sistema
sistema.agregar_observador(canal_web)
sistema.agregar_observador(canal_tv)
sistema.agregar_observador(canal_app)


# Crear los cuatro reporteros
reportero1 = Reportero("Reportero 1", sistema)
reportero2 = Reportero("Reportero 2", sistema)
reportero3 = Reportero("Reportero 3", sistema)
reportero4 = Reportero("Reportero 4", sistema)


# Simulación de noticias
reportero1.enviar_noticia("La bolsa ha caído")

reportero2.enviar_noticia("Se anuncia una nueva misión espacial")

reportero3.enviar_noticia("El Real Madrid de nuevo gana la Champions")

reportero4.enviar_noticia("Colombia presenta nuevos avances tecnológicos")
