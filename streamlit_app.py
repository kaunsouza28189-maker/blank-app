import streamlit as st
import pandas as pd

st.set_page_config(page_title="Sistema ARIELO")
st.title("Sistema de Estoque - ARIELO")

if 'usuario' not in st.session_state:
    st.session_state.usuario = ""

if not st.session_state.usuario:
    nome = st.text_input("Por favor, digite seu nome:")
    if nome:
        st.session_state.usuario = nome
        st.rerun()
else:
    st.write(f"Bem-vindo, {st.session_state.usuario}!")

    file_id = '1ltaHWxs36rhlT27kMuM6BWNOyTjLCH1Q'
    url = f'https://docs.google.com/spreadsheets/d/{file_id}/export?format=xlsx'

    @st.cache_data
    def carregar_dados(url_planilha):
        df = pd.read_excel(url_planilha, skiprows=1)
        # Normaliza os nomes das colunas para evitar erro por espaço extra
        df.columns = [str(c).strip() for c in df.columns]
        return df

    colunas_obrigatorias = [
        'Cód. Referência', 'Descrição', 'Qtd. Disponível',
        'Nº Lote', 'Dt. Produção', 'Status',
    ]

    try:
        df = carregar_dados(url)

        if df is None or df.empty:
            st.warning("A planilha está vazia ou não retornou dados.")
        else:
            faltando = [c for c in colunas_obrigatorias if c not in df.columns]
            if faltando:
                st.error(
                    "A planilha não tem estas colunas: "
                    + ", ".join(faltando)
                    + ". Confira o cabeçalho da planilha."
                )
            else:
                cod_busca = st.text_input(
                    "Qual o Cod. Referência você deseja consultar:"
                ).strip()

                if cod_busca:
                    df['Cód. Referência'] = (
                        df['Cód. Referência'].astype(str).str.strip()
                    )
                    resultado = df[df['Cód. Referência'] == cod_busca]

                    if resultado.empty:
                        st.error("Código não cadastrado!!!")
                    else:
                        descricao = resultado['Descrição'].iloc[0]
                        qtd_total = pd.to_numeric(
                            resultado['Qtd. Disponível'], errors='coerce'
                        ).fillna(0).sum()

                        st.success("Código encontrado!")
                        st.metric(
                            label="Total Disponível",
                            value=f"{int(qtd_total)} unidades",
                        )
                        st.info(f"Produto: {descricao}")

                        with st.expander("Ver detalhes por lote"):
                            st.dataframe(resultado[
                                ['Nº Lote', 'Dt. Produção',
                                 'Qtd. Disponível', 'Status']
                            ])

    except Exception as e:
        st.error(f"Erro ao acessar a base de dados: {e}")

    if st.button("Sair / Trocar Usuário"):
        st.session_state.usuario = ""
        st.rerun()
