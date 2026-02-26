import json
import re


CATEGORIAS_PERMITIDAS = ["Suporte", "Vendas", "Financeiro", "Geral"]


def extrair_json(texto):
    """
    Tenta extrair JSON mesmo se vier misturado com texto
    """

    match = re.search(r"\{.*\}", texto, re.DOTALL)

    if not match:
        raise ValueError("Nenhum JSON encontrado")

    return match.group()


def parse_json(resposta):
    """
    Converte texto em JSON
    """

    try:
        return json.loads(resposta)

    except:
        json_extraido = extrair_json(resposta)
        return json.loads(json_extraido)


def validar_categoria(dados):
    """
    Valida categoria
    """

    categoria = dados.get("categoria")

    if categoria not in CATEGORIAS_PERMITIDAS:
        raise ValueError("Categoria inválida")

    return categoria


def fallback():
    """
    Retorno seguro
    """

    return {"categoria": "Geral"}


def processar_resposta(resposta):
    """
    Pipeline completo
    """

    try:
        dados = parse_json(resposta)
        categoria = validar_categoria(dados)

        return {"categoria": categoria}

    except Exception as e:
        print("Erro no processamento:", e)
        return fallback()