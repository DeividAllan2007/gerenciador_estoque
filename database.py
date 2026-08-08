import sqlite3
conexao = sqlite3.connect('estoque.db')
cursor = conexao.cursor()

def tabela_produtos():
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS produtos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT,
        categoria TEXT,
        quantidade INTEGER,
        preco REAL,
        fornecedor TEXT  
    )
    """)
    conexao.commit()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
    print(cursor.fetchall())

def inserir_dados(nome, categoria, quantidade, preco, fornecedor): 
    cursor.execute("""
    INSERT INTO produtos (nome, categoria, quantidade, preco, fornecedor)
    VALUES(?, ?, ?, ?, ?)
    """, (nome, categoria, quantidade, preco, fornecedor))
    conexao.commit()

def listar_produtos():
    cursor.execute("SELECT * FROM produtos")
    produtos = cursor.fetchall()
    if not produtos:
        print("Nenhum produto cadastrado.")
    else:
        print("Lista de produtos:")
        for produto in produtos:
            print("-"*30)
            print(f"ID: {produto[0]}")
            print(f"Nome: {produto[1]}")
            print(f"Categoria: {produto[2]}")
            print(f"Quantidade: {produto[3]}")
            print(f"Preço: R$ {produto[4]:.2f}")
            print(f"Fornecedor: {produto[5]}")

def excluir_produto(produto_id):
    cursor.execute("DELETE FROM produtos WHERE id = ?", (produto_id,))
    conexao.commit()
    if cursor.rowcount >0:
        print("Produto excluído com sucesso!")
    else:
        print("Produto não encontrado.")

def buscar_produto(nome):
    cursor.execute("SELECT * FROM produtos WHERE nome = ?", (nome,))
    produto = cursor.fetchone()
    return produto

def editar_produtos(produto_id, quantidade, preco):
    cursor.execute("""
    UPDATE produtos SET quantidade = ?, preco = ? 
    WHERE id = ?
    """, (quantidade, preco, produto_id))
    conexao.commit()
    if cursor.rowcount > 0:
        print("Produto atualizado com sucesso!")
    else:
        print("Produto não encontrado.")