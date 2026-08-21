import streamlit as st
import pandas as pd
import sqlalchemy 
import datetime
import json
import os
import dotenv
dotenv.load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

from gen_ai import generate

engine = sqlalchemy.create_engine('sqlite:///compras.db')

with open("query_inteligente.sql", "r") as query_file:
    query = query_file.read()

with open("prompt_template.md", "r") as prompt_file:
    prompt = prompt_file.read()

@st.cache_resource(ttl = '10minutes')
def process_nf(prompt, img_file):
    st.image(img_file)
    
    resp = generate(prompt, img_file.getvalue(), img_file.type)
    df = pd.DataFrame(json.loads(resp.text))
    return df

def get_produtos(engine):
    try:
        query = "SELECT DISTINCT produto FROM compras"
        df = pd.read_sql(query, engine)
        return df['produto'].sort_values().tolist()
    except Exception as e:
        print(e)
        return [] 

def show_df_compra(df):
    df = df.sort_values(["comprar", "dias_desde_ultima_compra"], ascending = False)

    mostrar_tudo = st.checkbox("Mostrar todos os produtos", value = False)

    if not mostrar_tudo:
        df = df[df['comprar']]

    colmuns_config = {
        "produto": st.column_config.TextColumn("Valor do produto"),
        "dt_ultima_compra": st.column_config.DateColumn(label = "Última compra"),
        "media_valor": st.column_config.NumberColumn(label = "Valor médio", format = "R$ %.2f"),
        "avg_diff_dias": st.column_config.NumberColumn(label = "Intervalo entre compras", format = "%.2f"),
        "dias_desde_ultima_compra": st.column_config.NumberColumn(label = "Dias desde última compra", format = "%.2f"),
        "comprar": st.column_config.CheckboxColumn(label = "Comprar")
    }
    st.dataframe(df, column_config=colmuns_config, hide_index = True)

    if df["comprar"].max() == 0:
        st.success(f"Não há a nada a ser comprado considerando {numero_dias_adiante} de mercado.")

st.set_page_config(page_title = "Lista Inteligente")

st.markdown("# Lista de compras inteligente")

produtos = get_produtos(engine)

try:
    col, _ = st.columns(2)

    numero_dias_adiante = col.number_input("Dias sem voltar ao mercado adiante",
                                           min_value=1, 
                                           max_value=60,
                                           step=1)
    
    df_stats = pd.read_sql(query, engine)
    df_stats['comprar'] = df_stats['dias_desde_ultima_compra'] + numero_dias_adiante > df_stats['avg_dias_entre_compras']

except Exception as e:
    print(e) 
    df_stats = pd.DataFrame()


if df_stats.empty:
    st.warning("Não há dados disponíveis. Registre uma compra")
else:
    show_df_compra(df_stats)

st.markdown("## Adicionar compras")

tab_produto, tab_historico, tab_nota_fiscal = st.tabs(["Produto", "Histórico de compras", "Nota fiscal"])

with tab_produto:
    st.markdown("## Registrar compra")
    produto = st.selectbox("Produto", options = ["Novo Produto"] + produtos)

    if produto == "Novo Produto":
        produto_novo = st.text_input("Inserir novo produto")
        produto = produto_novo

    valor = st.number_input("Valor", min_value=0.01)

    if st.button("Registrar compra"):
        data = {
            "dt_compra": datetime.datetime.now().strftime("%Y-%m-%d"),
            "produto": produto.title(),
            "valor_produto": valor
        }

        df_insert = pd.DataFrame([data])
        df_insert.to_sql("Compras", engine, if_exists = "append", index = False)
        st.success("Produto registrada com sucesso!")

with tab_historico:
    st.markdown("## Importar histórico de compras")
    open_file = st.file_uploader("Importe o arquivo CSV do histórico de compras", type=["csv"])

    if open_file:
        df = pd.read_csv(open_file)
        df= st.data_editor(df)

        if st.button("Salvar dados da compra", on_click = None):
            df.to_sql('compras', con=engine, if_exists='append', index=False)
            st.success("Dados salvos com sucesso!")

with tab_nota_fiscal:
    st.markdown("## Importar nota fiscal")

    open_img = st.file_uploader("Importe a nota fiscal", type=["png", "jpg", "jpeg"])

    if open_img:
        df = process_nf(prompt, open_img)
        st.data_editor(df)
        if st.button("Salvar dados da compra", on_click = None):
                df.to_sql('compras', con=engine, if_exists='append', index=False)
                st.success("Dados salvos com sucesso!")