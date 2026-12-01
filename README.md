# Laboratorio Observer – Sistema de Noticias

## Descripción del proyecto

Este proyecto consiste en la implementación del patrón de diseño de comportamiento **Observer** utilizando el lenguaje de programación Python.

El sistema permite distribuir noticias enviadas por cuatro reporteros hacia tres medios de comunicación: una página web, un canal de televisión y una aplicación móvil.

## Objetivo

Aplicar el patrón Observer para establecer un mecanismo de notificaciones automáticas entre un sistema central de noticias y diferentes canales de comunicación, facilitando la organización, el mantenimiento y la ampliación del software.

## Patrón de diseño utilizado

**Observer (Observador):** permite que varios objetos reciban notificaciones automáticamente cuando se produce una actualización en el objeto principal.

## Estructura del proyecto

| Archivo | Descripción |
|---|---|
| `main.py` | Ejecuta la simulación del sistema. |
| `observador.py` | Define la clase abstracta y los canales de comunicación. |
| `noticias.py` | Administra los observadores y distribuye las noticias. |
| `reporteros.py` | Define los reporteros y el envío de noticias. |

## Requisitos

- Python 3 instalado.

No se requieren librerías externas para ejecutar el proyecto.

## Ejecución

Desde la terminal, ejecutar:

```bash
python main.py
```

## Resultados

El sistema realiza una simulación con cuatro reporteros y tres canales de comunicación.

Cada noticia publicada se distribuye automáticamente a los tres canales registrados, generando un total de doce notificaciones.

## Autoría

Laboratorio académico – Asignatura Reutilización de Software.
