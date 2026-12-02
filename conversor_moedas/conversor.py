import os
import requests
import streamlit as st

# api gratuita de cotações
URL_BASE = "https://economia.awesomeapi.com.br/last"


def obter_chave():
  
    try:
        chave = st.secrets.get("AWESOMEAPI_KEY")
        if chave:
            return chave
    except Exception:
        pass
    return os.environ.get("AWESOMEAPI_KEY")


def buscar_cotacao(moeda_origem: str, moeda_destino: str):
    # devolve (taxa, erro): quanto vale 1 unidade da moeda de origem na de destino
    # ex: buscar_cotacao("USD", "BRL") -> (5.4, None)
    # se der erro devolve (None, "motivo do erro")
    par = f"{moeda_origem}-{moeda_destino}"
    url = f"{URL_BASE}/{par}"

    chave_api = obter_chave()
    cabecalho = {}
    parametros = {}
    if chave_api:
        cabecalho["x-api-key"] = chave_api
        parametros["token"] = chave_api

    try:
        resposta = requests.get(url, headers=cabecalho, params=parametros, timeout=10)
        resposta.raise_for_status()
        dados = resposta.json()

        # a api devolve a chave sem o hífen, ex: "USDBRL"
        chave = par.replace("-", "")
        taxa = float(dados[chave]["bid"])
        return taxa, None
    except (requests.RequestException, KeyError, ValueError) as erro:
        print("erro ao buscar cotação:", repr(erro))
        status = getattr(getattr(erro, "response", None), "status_code", None)
        return None, f"{repr(erro)} | chave carregada: {'sim' if chave_api else 'não'} | status: {status}"


def converter(valor: float, taxa: float) -> float:
    return round(valor * taxa, 2)


def registrar_historico(historico: list, origem: str, destino: str, valor: float, taxa: float, resultado: float):
    # cada conversão vira um dicionário, assim fica fácil mostrar numa tabela
    historico.append(
        {
            "De": origem,
            "Para": destino,
            "Valor original": valor,
            "Cotação": taxa,
            "Valor convertido": resultado,
        }
    )
    return historico
