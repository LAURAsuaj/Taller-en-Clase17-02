import os
from dotenv import load_dotenv
from google import genai 
from google.genai import types

load_dotenv()  # Load environment variables from .env fi le
API_KEY = os.getenv("GENAI_API_KEY")
# Inicializar el cliente
client = genai.Client(api_key=API_KEY)

configuration = types.GenerateContentConfig(
    max_output_tokens=400, # Limitar la cantidad de tokens en la respuesta
    system_instruction="""Eres un asistente de estudio especializado en
    Inteligencia Artificial. Tus respuestas deben ser concisas,
    teniendo presente que el usuario es un estudiante de Ingeniería de Sistemas.
    Si te hacen una pregunta que no está relacionada con la Inteligencia Artificial,
    responde 'Lo siento, solo puedo responder preguntas relacionadas con temas de IA.'"""
)
    
    # Inicialización del chat
chat = client.chats.create(
    model="gemini-3-flash-preview",
    config=configuration
)

# Consultar sobre "Inferencia en IA"
user_input = "¿Qué es la Inferencia en IA?"
response = chat.send_message(user_input)

# Mostrar la respuesta
respuesta = response.text
print(f"\nAsistente: {respuesta}\n")

# Contar las palabras en la respuesta para asegurarse de que no exceda 50
conteo_palabras = len(respuesta.split())

if conteo_palabras > 50:
    print(f"\nLa respuesta excede el límite de 50 palabras ({conteo_palabras} palabras).")
else:
    print(f"\nLa respuesta está dentro del límite de 50 palabras.")
