import requests

# api gratuita de cotações
URL_BASE = "https://economia.awesomeapi.com.br/last"


def buscar_cotacao(moeda_origem: str, moeda_destino: str):
    # devolve quanto vale 1 unidade da moeda de origem na moeda de destino
    # ex: buscar_cotacao("USD", "BRL") -> 5.4
    # se der erro (sem internet, par que não existe) devolve None
    par = f"{moeda_origem}-{moeda_destino}"
    url = f"{URL_BASE}/{par}"

    try:
        resposta = requests.get(url, timeout=5)
        resposta.raise_for_status()
        dados = resposta.json()

        # a api devolve a chave sem o hífen, ex: "USDBRL"
        chave = par.replace("-", "")
        taxa = float(dados[chave]["bid"])
        return taxa
    except (requests.RequestException, KeyError, ValueError) as erro:
        # mostra o motivo do erro no log, para eu saber o que deu errado
        print("erro ao buscar cotação:", repr(erro))
        return None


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
