# AskAi

Programa escrito en python que permite hacer un prompt a una IA y enviar la respuesta a una dirección de email.

## Instalación del programa

1. Para instalar primero se deben descargar los archivos del repo:

```bash
   git clone https://github.com/Juanlu3095/AskAi.git
```

2. Se recomienda activar un entorno virtual para guardar las dependencias en local y no en global con venv:

```bash
  env\Scripts\activate
```

3. Para instalar las dependencias:

```bash
  pip install -r requirements.txt
```

4. Crear un archivo .env con las variables de entorno descritas en .env.example

Para desactivar el entorno:

```bash
  deactivate
```

## Ejecución del programa

Para ejecutar el programa, edita el archivo prompt.txt y luego usa el siguiente comando por consola:

```bash
  python src/main.py
```