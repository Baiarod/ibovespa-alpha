import streamlit as st
import yfinance as yf
import pandas as pd
import plotly.express as px

st.set_page_config(layout="wide", page_title="Ibovespa Alpha")
st.title("🏦 IBOVESPA Earnings Alpha Engine")
st.markdown("### Dados reais B3 + Sinais automáticos")

tickers = ['ITUB4.SA','BBDC4.SA','SANB11.SA','BBAS3.SA','BPAC11.SA']
nomes = ['Itaú','Bradesco','Santander','BB','BTG']

dados = []
for ticker, nome in zip(tickers, nomes):
    acao = yf.Ticker(ticker)
    info = acao.info
    preco = info.get('currentPrice', 0)
    roe = info.get('returnOnEquity', 0)*100
    dados.append([nome, ticker, preco, roe])

df = pd.DataFrame(dados, columns=['Banco','Ticker','Preço','ROE_%'])
df['ROE_%'] = pd.to_numeric(df['ROE_%'], errors='coerce').fillna(0)

col1, col2 = st.columns(2)
col1.metric("Média ROE", f"{df['ROE_%'].mean():.1f}%")
col2.metric("Top ROE", f"{df['ROE_%'].max():.1f}%")

st.dataframe(df.round(2))
fig = px.bar(df, x='Banco', y='ROE_%', color='ROE_%', title="ROE Real-Time")
st.plotly_chart(fig)

st.subheader("🤖 Sinais Alpha")
for _, row in df.iterrows():
    if row['ROE_%'] > 20: st.success(f"🟢 {row['Banco']} - ROE {row['ROE_%']:.1f}%")
    elif row['ROE_%'] < 10: st.error(f"🔴 {row['Banco']} - ROE {row['ROE_%']:.1f}%")
    else: st.warning(f"🟡 {row['Banco']} - ROE {row['ROE_%']:.1f}%")

