import sqlite3
from fastapi import FastAPI, requests
import uvicorn

app = FastAPI()

#Conectar banco de dados
def conectar():
    return sqlite3.connect('basedata.db')

# Endpoint para listar produto
@app.route('/product', methods=['GET'])
def listar_product():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM product")
    dados = cursor.fetchall()

    product = []
    for product in dados:
        product.append({
            'id': product[0],
            'nome': product[1],
            'preco': product[2]
        })

    conn.commit()
    conn.close()

    return {'product': product}

# Endpoint para criar produto
@app.route('/product', methods=['POST'])
def criar_product():
    conn = conectar()
    cursor = conn.cursor()

    data = requests.get_json()
    nome = data['nome']
    preco = data['preco']

    cursor.execute("INSERT INTO product (nome, preco) VALUES (?, ?)", (nome, preco))
    conn.commit()
    conn.close()

    return {'message': 'Produto criado com sucesso!'}

# Endpoint para atualizar produto
@app.route('/product/<int:id>', methods=['PUT'])
def atualizar_product(id):
    conn = conectar()
    cursor = conn.cursor()

    data = requests.get_json()
    nome = data['nome']
    preco = data['preco']

    cursor.execute("UPDATE product SET nome = ?, preco = ? WHERE id = ?", (nome, preco, id))
    conn.commit()
    conn.close()

    return {'message': 'Produto atualizado com sucesso!'}

# Endpoint para deletar produto
@app.route('/product/<int:id>', methods=['DELETE'])
def deletar_product(id):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM product WHERE id = ?", (id,))
    conn.commit()
    conn.close()

    return {'message': 'Produto deletado com sucesso!'}

if __name__ == '__main__':
    uvicorn.run(app, host='127.0.0.1', port=8000)