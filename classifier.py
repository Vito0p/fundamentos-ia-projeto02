from llm_client import gerar_resposta
from validator import processar_resposta

CATEGORIAS = ["Suporte", "Vendas", "Financeiro", "Geral"]


def classificar_mensagem(mensagem, temperature=0.2):

    prompt = f"""
Você é um classificador.

Categorias possíveis:
{', '.join(CATEGORIAS)}

Regras:
- Responda APENAS JSON
- Não escreva explicações
- Não escreva texto extra
- Não use markdown

Formato obrigatório:

{{"categoria":"NOME"}}

Mensagem:
"{mensagem}"
"""

    resposta = gerar_resposta(prompt, temperature)

    resultado = processar_resposta(resposta)

    return resultado