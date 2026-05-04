import sqlite3

# Configuração inicial e criação do banco
conn = sqlite3.connect("loja_select.db")
cursor = conn.cursor()

# Remover tabelas antigas, caso existam
cursor.execute("DROP TABLE IF EXISTS venda")
cursor.execute("DROP TABLE IF EXISTS produto")
cursor.execute("DROP TABLE IF EXISTS cliente")

# Criar tabela cliente
cursor.execute("""
CREATE TABLE cliente (
id_cliente INTEGER PRIMARY KEY AUTOINCREMENT,
nome TEXT NOT NULL,
cidade TEXT NOT NULL
)
""")

# Criar tabela produto
cursor.execute("""
CREATE TABLE produto (
id_produto INTEGER PRIMARY KEY AUTOINCREMENT,
nome TEXT NOT NULL,
preco REAL NOT NULL,
estoque INTEGER NOT NULL
)
""")

# Criar tabela venda
cursor.execute("""
CREATE TABLE venda (
id_venda INTEGER PRIMARY KEY AUTOINCREMENT,
id_cliente INTEGER NOT NULL,
valor REAL NOT NULL,
data_venda TEXT NOT NULL,
FOREIGN KEY (id_cliente) REFERENCES cliente(id_cliente)
)
""")

# Inserir clientes[cite: 1]
clientes = [
    ("Ana Silva", "Macapá"), ("Bruno Costa", "Santana"), ("Carlos Almeida", "Macapá"),
    ("Mariana Souza", "Belém"), ("João Silva", "Santana"), ("Fernanda Lima", "Macapá"),
    ("Amanda Rocha", "Belém"), ("Pedro Martins", "Oiapoque"), ("Lucas Ferreira", "Macapá"),
    ("Aline Santos", "Santana")
]
cursor.executemany("INSERT INTO cliente (nome, cidade) VALUES (?, ?)", clientes)

# Inserir produtos[cite: 1]
produtos = [
    ("Notebook Dell", 3500.00, 8), ("Mouse Gamer", 120.00, 25), ("Teclado Mecânico", 280.00, 15),
    ("Monitor 24 Polegadas", 900.00, 6), ("Cabo HDMI", 35.00, 50), ("Headset Bluetooth", 180.00, 12),
    ("Mousepad Grande", 45.00, 30), ("Memória RAM 8GB", 250.00, 10), ("SSD 480GB", 320.00, 4),
    ("Webcam Full HD", 210.00, 7), ("Microfone USB", 450.00, 3), ("Carregador Universal", 85.00, 18)
]
cursor.executemany("INSERT INTO produto (nome, preco, estoque) VALUES (?, ?, ?)", produtos)

# Inserir vendas[cite: 1]
vendas = [
    (1, 3500.00, "2026-05-01"), (2, 120.00, "2026-05-02"), (3, 900.00, "2026-05-03"),
    (1, 280.00, "2026-05-04"), (5, 35.00, "2026-05-05"), (6, 180.00, "2026-05-06"),
    (7, 320.00, "2026-05-07"), (8, 450.00, "2026-05-08")
]
cursor.executemany("INSERT INTO venda (id_cliente, valor, data_venda) VALUES (?, ?, ?)", vendas)
conn.commit()

def executar_consulta(titulo, query):
    print(f"\n--- {titulo} ---")
    cursor.execute(query)
    resultados = cursor.fetchall()
    for linha in resultados:
        print(linha)

executar_consulta("1. Todos os clientes", "SELECT * FROM cliente")

executar_consulta("2. Todos os produtos", "SELECT * FROM produto")

executar_consulta("3. Nome e preço dos produtos", "SELECT nome, preco FROM produto")

executar_consulta("4. Produtos > 100", "SELECT * FROM produto WHERE preco > 100")

executar_consulta("5. Produtos < 500", "SELECT * FROM produto WHERE preco < 500")

executar_consulta("6. Clientes de Macapá", "SELECT * FROM cliente WHERE cidade = 'Macapá'")

executar_consulta("7. Estoque > 10", "SELECT * FROM produto WHERE estoque > 10")

executar_consulta("8. Preço > 100 e Estoque > 5", "SELECT * FROM produto WHERE preco > 100 AND estoque > 5")

executar_consulta("9. Preço < 50 ou Estoque > 20", "SELECT * FROM produto WHERE preco < 50 OR estoque > 20")

executar_consulta("10. Clientes que começam com 'A'", "SELECT * FROM cliente WHERE nome LIKE 'A%'")

executar_consulta("11. Produtos com 'note' no nome", "SELECT * FROM produto WHERE nome LIKE '%note%'")

executar_consulta("12. Preço entre 100 e 500", "SELECT * FROM produto WHERE preco BETWEEN 100 AND 500")

executar_consulta("13. Preço crescente", "SELECT * FROM produto ORDER BY preco ASC")

executar_consulta("14. Preço decrescente", "SELECT * FROM produto ORDER BY preco DESC")

executar_consulta("15. Clientes por nome", "SELECT * FROM cliente ORDER BY nome ASC")

executar_consulta("16. Preço DESC e Nome ASC", "SELECT * FROM produto ORDER BY preco DESC, nome ASC")

conn.close()
