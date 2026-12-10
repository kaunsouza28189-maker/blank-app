# Sistema de Estoque - ARIELO

App em Streamlit para consultar o estoque por código de referência, usando uma planilha do Google Sheets como base de dados.

## O que faz

- Pede o nome do usuário na abertura
- Lê a planilha do Google Sheets (exportada em XLSX)
- Busca pelo **Cód. Referência**
- Mostra a descrição do produto e o total disponível somando os lotes
- Mostra os detalhes por lote: número do lote, data de produção, quantidade disponível e status

## Colunas esperadas na planilha

- Cód. Referência
- Descrição
- Qtd. Disponível
- Nº Lote
- Dt. Produção
- Status

A primeira linha da planilha é o título e é ignorada na leitura (`skiprows=1`).

## Como rodar

```bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Arquivos

- `streamlit_app.py` - app principal em Streamlit
- `requirements.txt` - dependências (streamlit, pandas, openpyxl)
