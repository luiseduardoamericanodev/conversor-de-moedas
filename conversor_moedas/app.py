import sys
import subprocess
import streamlit as st
from streamlit.runtime.scriptrunner import get_script_run_ctx
from conversor import buscar_cotacao, converter, registrar_historico

# se eu der play direto no VS Code, o streamlit ainda não está rodando.
# aí o programa abre sozinho com "streamlit run" e encerra esta execução
if get_script_run_ctx(suppress_warning=True) is None:
    try:
        subprocess.run([sys.executable, "-m", "streamlit", "run", __file__])
    except KeyboardInterrupt:
        print("Programa encerrado.")
    sys.exit()

st.set_page_config(page_title="Conversor de Moedas", page_icon="💱")

st.title("💱 Conversor de Moedas")
st.write("Converta valores entre moedas usando a cotação atual da AwesomeAPI.")

moedas = ["USD", "EUR", "BRL", "GBP", "ARS", "JPY", "CAD", "AUD", "CHF"]

# o streamlit roda o arquivo inteiro a cada clique,
# então o histórico precisa ficar guardado no session_state
if "historico" not in st.session_state:
    st.session_state.historico = []

coluna1, coluna2 = st.columns(2)
with coluna1:
    origem = st.selectbox("Moeda de origem", moedas, index=0)
with coluna2:
    destino = st.selectbox("Moeda de destino", moedas, index=2)

valor = st.number_input("Valor a converter", min_value=0.01, value=1.0, step=1.0, format="%.2f")

if st.button("Converter"):
    if origem == destino:
        st.warning("Escolha moedas diferentes para fazer a conversão.")
    else:
        taxa = buscar_cotacao(origem, destino)

        if taxa is None:
            st.error("Não foi possível buscar a cotação. Verifique sua internet ou tente outro par de moedas.")
        else:
            resultado = converter(valor, taxa)

            st.success(f"{valor:.2f} {origem} = {resultado:.2f} {destino}")
            st.info(f"Cotação utilizada: 1 {origem} = {taxa:.4f} {destino}")

            registrar_historico(st.session_state.historico, origem, destino, valor, taxa, resultado)

st.subheader("Histórico de conversões")
if len(st.session_state.historico) == 0:
    st.write("Nenhuma conversão realizada ainda.")
else:
    st.dataframe(st.session_state.historico, width="stretch")
