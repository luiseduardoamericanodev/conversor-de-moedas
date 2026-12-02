import os
import requests

# api gratuita de cotações
URL_BASE = "https://economia.awesomeapi.com.br/last"


CHAVE_API = os.environ.get("AWESOMEAPI_KEY")


def buscar_cotacao(moeda_origem: str, moeda_destino: str):
    # devolve (taxa, erro): quanto vale 1 unidade da moeda de origem na de destino
    # ex: buscar_cotacao("USD", "BRL") -> (5.4, None)
    # se der erro (sem internet, par que não existe) devolve (None, "motivo do erro")
    par = f"{moeda_origem}-{moeda_destino}"
    url = f"{URL_BASE}/{par}"

    # se tiver chave, manda junto no cabeçalho da requisição
    cabecalho = {}
    if CHAVE_API:
        cabecalho["x-api-key"] = CHAVE_API

    try:
        resposta = requests.get(url, headers=cabecalho, timeout=10)
        resposta.raise_for_status()
        dados = resposta.json()

        # a api devolve a chave sem o hífen, ex: "USDBRL"
        chave = par.replace("-", "")
        taxa = float(dados[chave]["bid"])
        return taxa, None
    except (requests.RequestException, KeyError, ValueError) as erro:
        # guarda o motivo do erro para mostrar na tela e no log
        print("erro ao buscar cotação:", repr(erro))
        return None, repr(erro)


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
