from playwright.sync_api import sync_playwright
import time
import random
import sqlite3

def salvar_lead(nome, telefone, url):
    conn = sqlite3.connect('leads_eventos.db')
    cursor = conn.cursor()
    try:
        cursor.execute('''
            INSERT OR IGNORE INTO leads (nome, telefone, url) 
            VALUES (?, ?, ?)        
            ''', (nome, telefone, url))
        conn.commit()
    except Exception as e:
        print(f'Erro ao salvar no banco: {e}')
    finally:
        conn.close()

def extrair_dados_maps(pesquisa):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(
            user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        )
        page = context.new_page()
        
        page.goto(f"https://www.google.com/maps/search/{pesquisa.replace(' ', '+')}")
        page.wait_for_selector('div[role="feed"]')

        # Scroll para carregar a lista lateral
        lista = page.locator('div[role="feed"]')
        for _ in range(3):
            lista.evaluate("node => node.scrollTop = node.scrollHeight")
            time.sleep(2)

        links = [el.get_attribute('href') for el in page.locator('a.hfpxzc').all()]
        
        for url in links:
            page.goto(url)
            page.wait_for_selector('h1.DUwDvf', timeout=10000)
            time.sleep(random.uniform(3, 5))
            
            try:
                # Extração do nome
                nome = page.locator('h1.DUwDvf').inner_text()
                
                telefone_limpo = None  # Inicializa a variável telefone_limpo

                # Extração do telefone com tratamento de erro
                # Verificamos se o botão existe antes de tentar extrair
                seletor_telefone = page.locator('button[data-item-id^="phone:tel:"]')
                

                # Verifica se o botão de telefone existe e se é visível
                if seletor_telefone.count() > 0:
                    # Extrai o atributo
                    telefone_raw = seletor_telefone.get_attribute('aria-label')
                    # Limpa o texto
                    telefone_limpo = telefone_raw.replace('Telefone: ', '').strip()
                else:
                    telefone_limpo = "Não informado"
        
                
                # SÓ SALVAR DEPOIS QUE AS VARIÁVEIS FOREM DEFINIDAS
                salvar_lead(nome, telefone_limpo, url)
                print(f"Sucesso: {nome} | Telefone: {telefone_limpo}")
                
            except Exception as e:
                print(f"Erro ao processar {url}: {e}")
                continue
                
        browser.close()

# Executar
extrair_dados_maps("Hotéis em São Paulo")