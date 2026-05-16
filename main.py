#streamlit - Framework para apps e site
#usar a documentacao do streamlit
#instalar streamlit
#pip install streamlit
#pandas vem junto -> ja que ele trabalha com dados
#importar as bibliotecas 
#criar as funcoes de carregamento de dados
#Cotacoes do itau - ITUB4 - 2010  a 2024
#interessante que na estrutura do stream lit, que os dados que vao ser consumidos, estejam dentro de uma funcao
#preparar as visualizacoes
#criar a interface do streamlit
#yfinance 
#streamlit run <nome_file
#usar python -m streamlit <nome_file> -> aqui tava dando erro
#configurar por projeto -> esse arquivo que executa o stream lit, procura por uma pasta chamada .streamlit -> que possui alguns arquivos que sao de acesso pro projeto stream lit 
#arquivo config.toml -> para o dark mode -> toml -> formato padrao pra configuracoes -> linguagem muito simplificada -> estrutura de como voce configura as coisas
import streamlit as st
import pandas as pd 
import yfinance as yf

@st.cache_data #decorator -> funcao para atribuir funcionalidade pra funcao -> pra salvar os dados no cache do navegador -> boa pratica
def load_data(empresas):
    texto_tickers = ' '.join(empresas) #join junta todos os valores da lista juntando o separador que esta entre aspas
    #criar dados da acao
    #internacional, entao se passar somente o codigo, ele busca somente na bolsa internacional, entao precisa especificar que é sa
    dados_acao = yf.Tickers(empresas)
    cotacoes = dados_acao.history(period="14y", start="2010-01-01") #historico de cotacoes, mas precisa passar alguns parametros, so pode settar 2 (periodo, comeco e fim)
    print(cotacoes)
    cotacoes = cotacoes['Close'] #lista de colunas
    return cotacoes



acoes = ['ITUB4.SA', 'PETR4.SA', 'MGLU3.SA', 'VALE3.SA', 'ABEV3.SA', 'GGBR4.SA']
data = load_data(acoes)

#carregar os dados e a visualização 
st.write(
    """
# App Preco de Acoes
O gráfico abaixo representa a evolucao do preco das acoes ao longo dos anos
    """
) #markdown -> sempre que escreve um texto no streamlit, pode formatar nesse modo (formato de edicao de texto simples)
# a # siginifica titulo, é algo como o readme  ##subtitle ###titulo menor ainda

#criar grafico -> linha, pra passar p ele funcionar, so passar os dados carregados
st.line_chart(data)

st.write(
    """
#### Fim do app
    """
)
