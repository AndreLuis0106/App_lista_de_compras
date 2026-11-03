import streamlit as st
import pandas as pd
import altair as alt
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

def get_valor_total(engine):
    try:
        query = "SELECT SUM(valor_produto) FROM compras"
        df = pd.read_sql(query, engine)
        return df['SUM(valor_produto)'][0]
    except Exception as e:
        print(e)
        return 0.00

def get_valor_mensal(engine):
    try:
        query = """
            SELECT strftime('%Y-%m', dt_compra) as mes, 
                   SUM(valor_produto) as total_gasto 
            FROM compras 
            WHERE dt_compra IS NOT NULL AND dt_compra != ''
            GROUP BY strftime('%Y-%m', dt_compra)
            ORDER BY mes
        """
        df = pd.read_sql(query, engine)
        return df
    except Exception as e:
        print(e)
        return pd.DataFrame()
def show_df_compra(df, numero_dias_adiante):
    df = df.sort_values(["comprar", "dias_desde_ultima_compra"], ascending = False)

    mostrar_tudo = st.checkbox("Mostrar todos os produtos", value = False)

    if not mostrar_tudo:
        df = df[df['comprar']]

    colmuns_config = {
        "produto": st.column_config.TextColumn("Produto"),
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

total_gasto = get_valor_total(engine)

st.markdown("### Total gasto")
st.write(f":red[R$ {total_gasto:.2f}]")

df_mensal = get_valor_mensal(engine)
if not df_mensal.empty:
    st.markdown("### Gasto Mensal")
    
    # Remove rows where mes is None just in case (the SQL query now handles most of it)
    df_mensal = df_mensal.dropna(subset=['mes'])
    
    if not df_mensal.empty:
        bars = alt.Chart(df_mensal).mark_bar().encode(
            x=alt.X('mes:O', title='Mês', axis=alt.Axis(labelAngle=0)),
            y=alt.Y('total_gasto:Q', title='Total Gasto (R$)'),
            color=alt.Color('mes:O', legend=alt.Legend(orient='bottom', title='Mês'))
        )
        
        text = bars.mark_text(
            align='center',
            baseline='bottom',
            dy=-5,
            color='yellow',
            clip=False
        ).encode(
            text=alt.Text('total_gasto:Q', format='.2f')
        )
        
        st.altair_chart(bars + text, use_container_width=True)

try:
    col, _ = st.columns(2)

    numero_dias_adiante = col.number_input("Dias sem voltar ao mercado adiante",
                                           min_value=1, 
                                           max_value=60,
                                           step=1)
    
    df_stats = pd.read_sql(query, engine)
    
    # Ensure columns are numeric to handle None values (converted to NaN)
    df_stats['avg_dias_entre_compras'] = pd.to_numeric(df_stats['avg_dias_entre_compras'], errors='coerce')
    df_stats['dias_desde_ultima_compra'] = pd.to_numeric(df_stats['dias_desde_ultima_compra'], errors='coerce')
    
    df_stats['comprar'] = df_stats['dias_desde_ultima_compra'] + numero_dias_adiante > df_stats['avg_dias_entre_compras']

except Exception as e:
    print(e) 
    df_stats = pd.DataFrame()


if df_stats.empty:
    st.warning("Não há dados disponíveis. Registre uma compra")
else:
    show_df_compra(df_stats, numero_dias_adiante)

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
        # Capitaliza apenas a 1a letra da 1a palavra; demais palavras ficam minusculas
        _palavras = produto.strip().split()
        produto_normalizado = " ".join([_palavras[0].capitalize()] + [p.lower() for p in _palavras[1:]]) if _palavras else produto
        data = {
            "dt_compra": datetime.datetime.now().strftime("%Y-%m-%d"),
            "produto": produto_normalizado,
            "valor_produto": valor
        }

        df_insert = pd.DataFrame([data])
        df_insert.to_sql("compras", engine, if_exists = "append", index = False)
        st.success("Produto registrado com sucesso!")

with tab_historico:
    st.markdown("## Importar histórico de compras")
    open_file = st.file_uploader("Importe o arquivo CSV do histórico de compras", type=["csv"])

    if open_file:
        df = pd.read_csv(open_file)
        if 'dt_compra' in df.columns:
            df['dt_compra'] = pd.to_datetime(df['dt_compra'], format='mixed', dayfirst=True).dt.strftime('%Y-%m-%d')
        df= st.data_editor(df)

        if st.button("Salvar dados da compra", key="salvar_historico"):
            df.to_sql('compras', con=engine, if_exists='append', index=False)
            st.success("Dados salvos com sucesso!")

with tab_nota_fiscal:
    st.markdown("## Importar nota fiscal")

    open_img = st.file_uploader("Importe a nota fiscal", type=["png", "jpg", "jpeg"])

    if open_img:
        df = process_nf(prompt, open_img)
        if 'dt_compra' in df.columns:
            df['dt_compra'] = pd.to_datetime(df['dt_compra'], format='mixed', dayfirst=True).dt.strftime('%Y-%m-%d')
        df = st.data_editor(df)
        if st.button("Salvar dados da compra", key="salvar_nf"):
            df.to_sql('compras', con=engine, if_exists='append', index=False)
            st.success("Dados salvos com sucesso!")