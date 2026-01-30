import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
import numpy as np
import os

# --- DADOS REAIS ---
# Substitua os arrays abaixo pelos seus dados originais
dados = {
    "media_E1R1": [10.5, 11.2, 10.8], # Exemplo: substitua por teste_media_ensaio_E1R1_UD_2
    "desvio_E1R1": [1.2, 1.5, 1.1],  # Exemplo: substitua por teste_desvio_ensaio_E1R1_UD_2
    "media_E3R1": [12.1, 12.5, 13.0], 
    "desvio_E3R1": [2.1, 2.3, 2.5]
}

# Configuração da página
st.set_page_config(layout="wide", page_title="Avaliação de Rebolo")

st.title("🔬 Sistema de Classificação de Rebolo")
st.markdown("""
Esta interface permite avaliar a condição do rebolo passe a passe. 
Os dados abaixo referem-se aos ensaios de Média e Desvio Padrão.
""")

# --- FUNÇÃO DO GRÁFICO ---
def plot_comparativo():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
    
    x_media = np.arange(1, len(dados["media_E1R1"]) + 1)
    
    # Gráfico 1: Média
    ax1.plot(x_media, dados["media_E1R1"], label='Teste_E1R1_UD_2', marker='o', linestyle='--')
    ax1.plot(x_media, dados["media_E3R1"], label='Teste_E3R1_UD_5.5', marker='s', linestyle='-')
    ax1.set_title('Comparativo de Média (Counts)')
    ax1.set_xlabel('Número do Passe')
    ax1.set_ylabel('Média')
    ax1.legend()
    ax1.grid(True, alpha=0.3)

    # Gráfico 2: Desvio Padrão
    x_desvio = np.arange(1, len(dados["desvio_E1R1"]) + 1)
    ax2.plot(x_desvio, dados["desvio_E1R1"], label='Teste_E1R1_UD_2', marker='o', linestyle='--')
    ax2.plot(x_desvio, dados["desvio_E3R1"], label='Teste_E3R1_UD_5.5', marker='s', linestyle='-')
    ax2.set_title('Comparativo de Desvio Padrão')
    ax2.set_xlabel('Número do Passe')
    ax2.set_ylabel('Desvio Padrão')
    ax2.yaxis.set_major_locator(ticker.MultipleLocator(1.0))
    ax2.legend()
    ax2.grid(True, alpha=0.3)
    
    return fig, x_media

grafico, lista_passes = plot_comparativo()
st.pyplot(grafico)

# --- FORMULÁRIO ---
st.divider()
st.subheader("📝 Avaliação Técnica")

with st.form("form_avaliacao"):
    col1, col2 = st.columns(2)
    with col1:
        passe = st.selectbox("Selecione o Passe para classificar:", lista_passes)
    with col2:
        estado = st.radio("Condição do Rebolo:", ["Não Dressado", "Intermediário", "Dressado"], horizontal=True)
    
    obs = st.text_area("Observações Técnicas:")
    salvar = st.form_submit_button("Registrar Classificação")

# Gerenciamento de Dados (Session State para manter na tela enquanto não salva em arquivo)
if 'historico' not in st.session_state:
    st.session_state.historico = []

if salvar:
    nova_linha = {"Passe": passe, "Condição": estado, "Observação": obs}
    st.session_state.historico.append(nova_linha)
    st.success(f"Passe {passe} classificado como {estado}!")

# Exibição e Download
if st.session_state.historico:
    df_result = pd.DataFrame(st.session_state.historico)
    st.table(df_result)
    
    csv = df_result.to_csv(index=False).encode('utf-8')
    st.download_button("📥 Baixar Relatório Final (CSV)", data=csv, file_name="relatorio_rebolo.csv", mime="text/csv")