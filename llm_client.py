import os
import time
from dotenv import load_dotenv
import google.generativeai as genai

load_dotenv()

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))

model = genai.GenerativeModel("gemini-2.5-flash")


def gerar_resposta(prompt, temperature=0.2, tentativas=3):

    for i in range(tentativas):

        try:
            response = model.generate_content(
                prompt,
                generation_config={
                    "temperature": temperature
                }
            )

            return response.text

        except Exception as e:

            print(f"Erro na API (tentativa {i+1}):", e)

            # Se for erro de limite → espera
            if "429" in str(e) or "quota" in str(e).lower():
                print("Aguardando 30 segundos...")
                time.sleep(30)

            else:
                break

    # Se falhar tudo
    return ""