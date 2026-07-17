import sqlite3

def criar_banco():
    conn = sqlite3.connect('leads_eventos.db')
    cursor = conn.cursor()
    
    # Criando a tabela de leads
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS leads (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            telefone TEXT,
            url TEXT UNIQUE,
            status TEXT DEFAULT 'Nao Contatado',
            data_coleta TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            observacao TEXT
        )
    ''')
    
    conn.commit()
    conn.close()
    print("Banco de dados criado com sucesso!")

criar_banco()