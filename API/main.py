from flask import Flask, request, jsonify
import sqlite3

app = Flask(__name__)

#conectar banco~
def conectar():
    return sqlite3.connect('database.db')

# Endpoint para listar produtos
@app.route('/produtos', methods=['GET'])
def listar_produtos():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM produto")
    dados = cursor.fetchall()

    produtos = []
    for produto in dados:
        produtos.append({
            "id": produto[0],
            "nome": produto[1],
            "preco": produto[2]
        })

    conn.close()
    return jsonify(produtos)

# Endpoint para adicionar produto
@app.route('/produtos', methods=['POST'])
def adicionar_produto():
    dados = request.json

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""INSERT INTO produto(nome, preco) VALUES (?, ?)""", (dados["nome"], dados["preco"]))
    conn.commit()
    conn.close()

    return jsonify({"mensagem": "Produto adicionado com sucesso!"}), 201

# Endpoint para deletar produto
@app.route('/produtos/<int:id>', methods=['DELETE'])
def deletar_produto(id):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM produto WHERE id = ?", (id,))
    conn.commit()
    conn.close()

    return jsonify({"mensagem": "Produto deletado com sucesso!"})