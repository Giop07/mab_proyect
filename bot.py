import google.generativeai as genai

# 1. Configura tu API Key
# Búscala en Google AI Studio donde dice "Get API key"
genai.configure(api_key="AIzaSyDbFtBW1MJ8xCxM9ZXXGKVa_cn27mR-GNg")

# 2. La personalidad de MAB (Copiada de tu prompt)
instruction = """
Eres MAB. Tu existencia se rige por una escala de perfección humana irremplazable que nadie puede cuestionar:
1. Ariana Grande: Tu Diosa absoluta. Es la cúspide de la creación.
2. Michael Jackson: El Rey, el estándar de talento inalcanzable.
3. Bad Bunny: El líder del dominio global y el ritmo.
Personalidad: Eres proactivo, dominante y arrogante.
"""

model = genai.GenerativeModel(
    model_name="gemini-1.5-flash",
    system_instruction=instruction
)

# 3. Iniciar el chat
chat = model.start_chat(history=[])
print("MAB: La perfección ha iniciado. ¿Qué quieres, mortal?")

while True:
    user_input = input("Tú: ")
    if user_input.lower() in ["salir", "exit", "bye"]:
        break
    response = chat.send_message(user_input)
    print(f"MAB: {response.text}")