import sqlite3

# ------------------- DATABASE -------------------

def connect():
    return sqlite3.connect('database.db')


def init_db():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute('''CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        password TEXT
    )''')

    cursor.execute('''CREATE TABLE IF NOT EXISTS clientes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT,
        email TEXT
    )''')

    cursor.execute('''CREATE TABLE IF NOT EXISTS produtos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT,
        preco REAL
    )''')

    cursor.execute('''CREATE TABLE IF NOT EXISTS vendas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        cliente_id INTEGER,
        produto_id INTEGER,
        quantidade INTEGER
    )''')

    # usuário padrão
    cursor.execute("INSERT INTO users (username, password) SELECT 'admin','123' WHERE NOT EXISTS (SELECT 1 FROM users WHERE username='admin')")

    conn.commit()
    conn.close()

# ------------------- LOGIN -------------------

def login():
    conn = connect()
    cursor = conn.cursor()

    print("=== LOGIN ===")
    user = input("Usuário: ")
    password = input("Senha: ")

    cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (user, password))
    result = cursor.fetchone()

    conn.close()

    if result:
        print("\nLogin realizado!\n")
        menu()
    else:
        print("Login inválido!\n")
        login()

# ------------------- CLIENTES -------------------

def cadastrar_cliente():
    conn = connect()
    nome = input("Nome: ")
    email = input("Email: ")

    conn.execute("INSERT INTO clientes (nome, email) VALUES (?, ?)", (nome, email))
    conn.commit()
    conn.close()

    print("Cliente cadastrado!\n")


def listar_clientes():
    conn = connect()
    clientes = conn.execute("SELECT * FROM clientes").fetchall()

    print("\n=== CLIENTES ===")
    for c in clientes:
        print(f"ID: {c[0]} | Nome: {c[1]} | Email: {c[2]}")

    conn.close()

# ------------------- PRODUTOS -------------------

def cadastrar_produto():
    conn = connect()
    nome = input("Nome do produto: ")
    preco = float(input("Preço: "))

    conn.execute("INSERT INTO produtos (nome, preco) VALUES (?, ?)", (nome, preco))
    conn.commit()
    conn.close()

    print("Produto cadastrado!\n")


def listar_produtos():
    conn = connect()
    produtos = conn.execute("SELECT * FROM produtos").fetchall()

    print("\n=== PRODUTOS ===")
    for p in produtos:
        print(f"ID: {p[0]} | Nome: {p[1]} | Preço: R${p[2]}")

    conn.close()

# ------------------- VENDAS -------------------

def cadastrar_venda():
    conn = connect()

    listar_clientes()
    cliente_id = int(input("ID do cliente: "))

    listar_produtos()
    produto_id = int(input("ID do produto: "))

    quantidade = int(input("Quantidade: "))

    conn.execute("INSERT INTO vendas (cliente_id, produto_id, quantidade) VALUES (?, ?, ?)",
                 (cliente_id, produto_id, quantidade))
    conn.commit()
    conn.close()

    print("Venda registrada!\n")


def listar_vendas():
    conn = connect()
    vendas = conn.execute("SELECT * FROM vendas").fetchall()

    print("\n=== VENDAS ===")
    for v in vendas:
        print(f"ID: {v[0]} | Cliente: {v[1]} | Produto: {v[2]} | Qtd: {v[3]}")

    conn.close()

# ------------------- MENU -------------------

def menu():
    while True:
        print("""
=== MENU ===
1 - Clientes
2 - Produtos
3 - Vendas
4 - Sair
""")

        op = input("Escolha: ")

        if op == '1':
            cadastrar_cliente()
            listar_clientes()

        elif op == '2':
            cadastrar_produto()
            listar_produtos()

        elif op == '3':
            cadastrar_venda()
            listar_vendas()

        elif op == '4':
            print("Saindo...")
            break

        else:
            print("Opção inválida!")

# ------------------- START -------------------

if __name__ == '__main__':
    init_db()
    login()
