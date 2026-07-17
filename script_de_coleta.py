# Coleta de dados de um site especifico para salvar em um arquivo CSV

from playwright.sync_api import sync_playwright
import time
import pandas as pd

def coletar_dados_maps():
    with sync_playwright() as p:
        navegador = p.chromium.launch(headless=False) # Headless=False ajuda a ver o que está acontecendo
        pagina = navegador.new_page()

    # Acessar site do Google Maps
    page.goto(f"https://www.google.com/maps/search/{pesquisa.replace(' ', '+')}")

    # Scroll down para carregar mais resultados
    # Container da lista lateral
    lista_container = page.locator('div[role="feed"]')

    for _ in range(5): # Rola 5 vezes para carregar mais resultados
        lista_container.evaluate("node => node.scrollTop = node.scrollHeight")
        time.sleep(random.uniform(4, 8)) # Intervalo variável entre 4 e 8 segundos 


    # Extração de dados
    itens = page.locator('div.m6QErb.DxyBCb.kA9KIf.dS8AEf').all()
    resultados = []

    for item in itens:
        nome = item.locator('div.qBF1Pd').inner_text()
        endereco = item.locator('span.LrzXr').inner_text()
        telefone = item.locator('span.zZhnYe').inner_text()
        email = item.locator('span.yYlJEf').inner_text()
        resultados.append({"Empresa": nome, "Endereço": endereco, "Telefone": telefone, "Email": email})

    # Salvar em CSV
    df = pd.DataFrame(resultados)
    df.to_csv("leads_coletados.csv", index=False)
    print("Dados coletados e salvos com sucesso!")
    browser.close()
    
# Execução
coletar_dados_maps("Hoteis em São Paulo")
