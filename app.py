from flask import(Flask,
                   render_template,
                   request,
                   redirect,
                   url_for,
                   flash,
                   session,
                   jsonify
)

import sqlite3

app = Flask(__name__)

app.secret_key = "Sistema-jiu-jitsu.bd"
# =========================================================
# CONEXÃO COM BANCO
# =========================================================

def conectar():

    conn = sqlite3.connect("database.db")

    conn.row_factory = sqlite3.Row

    return conn

# 1. ROTA DA PÁGINA INICIAL (INDEX)
@app.route('/')
def index():
    # Renderiza a página principal de boas-vindas (hub do sistema)
    return render_template("login.html")

@app.route('/inicio')
def inicio():
    # Renderiza a página principal de boas-vindas (hub do sistema)
    return render_template("inicio.html")

# =========================================================
# LOGIN
# =========================================================

@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        senha = request.form["senha"]

        conn = conectar()
        cursor = conn.cursor()

        cursor.execute(
            """
            SELECT * FROM usuarios
            WHERE email = ? and senha = ?
            """,
            (email,senha)
        )

        usuario = cursor.fetchone()

        conn.close()

        # if usuario and check_password_hash(
        #     usuario["senha"],
        #     senha
        # ):

        session["admin"] = usuario["nome"]

        flash(
                "Login realizado com sucesso!",
                "success"
        )

        return redirect(url_for("inicio"))

       

    return render_template(
        "/login.html"
    )


@app.route('/produtos', methods=['GET', 'POST'])
def cadastrar_produto():

    if request.method == 'POST':

        nome = request.form.get('nome')
        decricao = request.form.get('descricao')
        preco = request.form.get('preco')
        quantidade = request.form.get('quantidade')

        try:
            conn = conectar()
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO produtos (nome, descricao, preco, quantidade)
                VALUES (?, ?, ?, ?)
            """, (nome, decricao, preco, quantidade))

            conn.commit()
            conn.close()

            return redirect(url_for('cadastrar_produto'))

        except Exception as e:
            return f"Erro: {e}"

    return render_template('produtos.html')

# 3. ROTA DO DASHBOARD
@app.route('/dashboard')
def dashboard():
    # Renderiza a página com os gráficos e KPIs do negócio
    return render_template('dashboard.html')
 
@app.route('/clientes')
def clientes():
    # Renderiza a página com os gráficos e KPIs do negócio
    return render_template('clientes.html')

@app.route('/vendas')
def vendas():
    # Renderiza a página com os gráficos e KPIs do negócio
    return render_template('vendas.html')
 
 

@app.route("/lista-produtos")
def visualizar_produtos():

    conexao = sqlite3.connect("database.db")

    cursor = conexao.cursor()

    cursor.execute("""
        SELECT 
            id,
            nome,
            descricao,
            preco,
            quantidade
        FROM produtos
    """)

    dados = cursor.fetchall()

    conexao.close()

    produtos = []

    for produto in dados:

        produtos.append({

            "id": produto[0],
            "nome": produto[1],
            "descricao": produto[2],
            "preco": produto[3],
            "quantidade": produto[4]

        })

    return render_template(

        "lista-de-produtos.html",

        produtos=produtos

    )



# Bloco de inicialização do servidor local
if __name__ == '__main__':
    # debug=True faz o servidor reiniciar automaticamente sempre que salvar o código
    app.run(debug=True)