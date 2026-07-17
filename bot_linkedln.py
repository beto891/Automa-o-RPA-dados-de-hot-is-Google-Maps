from playwright.sync_api import sync_playwright
import time
import sqlite3

def salvar_decisor(nome, cargo, empresa, url):
    conn = sqlite3.connect('leads_linkedin.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS decisores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT,
            cargo TEXT,
            empresa TEXT,
            url TEXT UNIQUE
        )
    ''')
    cursor.execute('INSERT OR IGNORE INTO decisores (nome, cargo, empresa, url) VALUES (?, ?, ?, ?)', 
                   (nome, cargo, empresa, url))
    conn.commit()
    conn.close()

def extrair_linkedin(termo_busca):
    with sync_playwright() as p:
        # Carrega o seu login salvo (state.json)
        browser = p.chromium.launch(headless=False)
        context = browser.new_context(storage_state="state.json")
        page = context.new_page()

        # URL de busca do LinkedIn
        search_url = f"https://www.linkedin.com/search/results/people/?keywords={termo_busca.replace(' ', '%20')}"
        page.goto(search_url)
        page.wait_for_selector('.reusable-search__result-container')

        # Itera pelos perfis na página
        perfis = page.locator('.reusable-search__result-container').all()
        
        for perfil in perfis:
            try:
                nome = perfil.locator('.entity-result__title-text').inner_text()
                cargo = perfil.locator('.entity-result__primary-subtitle').inner_text()
                empresa = perfil.locator('.entity-result__secondary-subtitle').inner_text()
                url = perfil.locator('a.app-aware-link').get_attribute('href')
                
                salvar_decisor(nome, cargo, empresa, url)
                print(f"Coletado: {nome} | {cargo} em {empresa}")
            except:
                continue
        
        browser.close()

# Exemplo de uso: buscar gerentes de eventos em São Paulo
extrair_linkedin("Gerente de Eventos São Paulo")