import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

load_dotenv()  # Cargar las variables de entorno desde el archivo .env
API_KEY = os.getenv("GENAI_API_KEY")

# Inicializar el cliente
client = genai.Client(api_key=API_KEY)

# Configuración para la generación de contenido con el vendedor amable
configuration = types.GenerateContentConfig(
    max_output_tokens=150,  # Limitar la cantidad de tokens en la respuesta
    system_instruction="""Eres un asistente de ventas amable y profesional en una tienda de tecnología. 
    Tu tarea es proporcionar información sobre productos de manera clara y amigable, siempre con un tono cordial y servicial.
    Si el cliente hace una pregunta relacionada con productos de tecnología, responde detalladamente con las especificaciones del producto. 
    Si la pregunta no está relacionada con tecnología, responde amablemente que solo puedes proporcionar información sobre productos tecnológicos."""
)

# Inicialización del chat
chat = client.chats.create(
    model="gemini-3-flash-preview",
    config=configuration
)

print("--- Chat de Tienda de Tecnología ---")
print("(Escribe 'finalizar' para terminar)\n")

# Historial de mensajes para el contexto (Few-shot)
history = [
    {"role": "user", "content": "¿Qué especificaciones tiene el iPhone 13?"},
    {"role": "assistant", "content": "El iPhone 13 tiene una pantalla de 6.1 pulgadas, un chip A15 Bionic, y una cámara dual de 12 MP. Está disponible en versiones de 128 GB, 256 GB y 512 GB."},
    {"role": "user", "content": "¿Cuánto cuesta el MacBook Air con M1?"},
    {"role": "assistant", "content": "El MacBook Air con chip M1 tiene un precio a partir de $999 USD. Cuenta con 8 GB de RAM y 256 GB de almacenamiento SSD, con una pantalla Retina de 13.3 pulgadas."}
]

# Enviar el historial inicial al modelo como contexto en el primer mensaje
for message in history:
    chat.send_message(message['content'])

# Interacción continua
while True:
    user_input = input("Cliente: ")
    if user_input.lower() in ["finalizar", "exit", "salir", "quit"]:
        print("Asistente: ¡Gracias por visitar nuestra tienda! ¡Hasta pronto!")
        break
    try:
        # Enviar el mensaje del usuario y obtener la respuesta
        response = chat.send_message(user_input)
        # Mostrar la respuesta del modelo
        print(f"\nAsistente: {response.text}\n")
    except Exception as e:
        # Manejo de errores
        print(f"Error al procesar la solicitud: {e}")
