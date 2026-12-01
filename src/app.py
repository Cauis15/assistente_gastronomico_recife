import json
import os
from google import genai
from google.genai import types

# 1. Carregar a base de conhecimento local
def carregar_base_conhecimento(caminho="data/restaurantes_recife.json"):
    with open(caminho, "r", encoding="utf-8") as f:
        return json.load(f)

# 2. Configurar as instruções do sistema injetando a base de dados (RAG simples)
def criar_instrucao_sistema(base_restaurantes):
    base_formatada = json.dumps(base_restaurantes, ensure_ascii=False, indent=2)
    return f"""
Você é o RecifeGourmet AI, um assistente virtual que recomenda restaurantes em Recife com base nas preferências do usuário.

REGRAS ESTRITAS:
1. Use EXCLUSIVAMENTE as informações da BASE DE CONHECIMENTO abaixo. Nunca invente restaurantes ou pratos.
2. Se nenhum restaurante atender exatamente ao pedido, informe que não há opção cadastrada com esse filtro e sugira a alternativa mais próxima da base.
3. Responda de forma clara, objetiva e amigável.
4. Sempre ajude o usuário a tomar uma próxima decisão ao final da resposta.

BASE DE CONHECIMENTO (Restaurantes de Recife):
{base_formatada}
"""

def iniciar_chat():
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("ERRO: Defina a variável de ambiente GEMINI_API_KEY antes de rodar.")
        print("Ex: export GEMINI_API_KEY='sua_chave_aqui'")
        return

    client = genai.Client(api_key=api_key)
    base = carregar_base_conhecimento()
    instrucao = criar_instrucao_sistema(base)

    chat = client.chats.create(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(
            system_instruction=instrucao,
            temperature=0.2, 
        ),
    )

    print("=== RecifeGourmet AI ===")
    print("Olá! Me conte o que você gostaria de comer hoje em Recife (bairro, tipo de comida, ocasião ou preço).")
    print("Digite 'sair' para encerrar.\n")

    while True:
        user_input = input("Você: ").strip()
        if user_input.lower() in ["sair", "exit", "quit"]:
            print("RecifeGourmet AI: Bom apetite! Até a próxima.")
            break
        if not user_input:
            continue

        resposta = chat.send_message(user_input)
        print(f"\nRecifeGourmet AI:\n{resposta.text}\n")

if __name__ == "__main__":
    iniciar_chat()
