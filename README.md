# Nombre del Proyecto
Tarea Fintual

## Descripción
Tarea Fintual es un proyecto que tiene como objetivo rebalancear un portafolio de acciones basado en la asignación deseada.

## Requisitos previos
- Python = ">=3.11"
- uv = ">=0.7.12"

## Instalación
Para instalar las dependencias del proyecto, ejecute el siguiente comando:

```bash
uv sync 
```

## Uso
Para ejecutar el proyecto en local ejecute el siguiente comando:

```bash
uv run python main.py
```
Para ejecutar el proyecto en un contenedor Docker con docker compose, ejecute los siguientes comandos:

```bash
docker compose up --build 
```