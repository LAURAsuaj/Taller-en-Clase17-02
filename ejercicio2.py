import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

# 1. Cargar configuración de variables de entorno
load_dotenv()
clave_api = os.getenv("GEMINI_API_KEY")

# 2. Inicializar el Cliente
client = genai.Client(api_key=clave_api)


# Función procesar_articulo
def procesar_articulo(texto, tarea):
    # Definir el system_instruction
    system_instruction = "Eres un Editor Editorial de prestigio." \
    "Tienes la capacidad de resumir textos largos de manera concisa" \
    "o de profesionalizar el tono de cualquier escrito para hacerlo formal" \
    "y técnico."

    # Configuración del prompt según la tarea
    if tarea == "resumir":
        prompt = f"{system_instruction}\n\nResumen ejecutivo del siguiente texto: {texto}"
    elif tarea == "profesionalizar":
        prompt = f"{system_instruction}\n\nEdita este texto para que suene más formal y técnico: {texto}"
    else:
        return "Tarea no reconocida. Sólo son 'resumir' y 'profesionalizar'."

    # Configuración de generación de contenido
    configuracion = types.GenerateContentConfig(
        temperature=0.7,
        max_output_tokens=1500
    )

    # Llamada directa al servicio de modelos de Google
    try:
        response = client.models.generate_content(
            model="gemini-3-flash-preview",
            contents=prompt,
            config=configuracion
        )
    except Exception as e:
        return f"❌ Ocurrió un error en la conexión: {e}"

    # Retornar la respuesta generada por el modelo
    if response:
        return response.text
    

# Texto de ejemplo
texto = """ 
El avance de la inteligencia artificial en los últimos años
ha sido impresionante. Las aplicaciones más destacadas incluyen
el procesamiento de lenguaje natural, la visión por computadora
y el aprendizaje profundo. Estas tecnologías están cambiando rápidamente
la forma en que interactuamos con el mundo digital, desde la automatización
de procesos hasta la mejora de la toma de decisiones empresariales.
"""
# Interacción para que el usuario seleccione la tarea
tarea = input("Seleccione una tarea ('resumir' o 'profesionalizar'): ").strip().lower()

# Llamar a la función según la selección del usuario
resultado = procesar_articulo(texto, tarea)
print("\nResultado:")
print(resultado)