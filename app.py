#Flask = servidor
#jsonify = json
#Request = acessando dados da requisição

from flask import Flask, jsonify, request

app = Flask(__name__)

livros = [
    {
        'id': 1,
        'titulo': 'O Senhor dos Anéis',
        'autor': 'J.R.R. Tolkien',
    },
    {
        'id': 2,
        'titulo': 'Harry Potter e a Pedra Filosofal',
        'autor': 'J.R.R. Tolkien',
    },
    {
        'id': 3,
        'titulo': 'Entendendo Algoritmos',
        'autor': 'J.R.R. Tolkien',
    },
    {
        'id': 4,
        'titulo': 'Banco de Dados para Leigos',
        'autor': 'J.R.R. Tolkien',
    },
    {
        'id': 5,
        'titulo': 'sql para iniciantes',
        'autor': 'J.R.R. Tolkien',
    },
]

#consultar todos
@app.route('/livros',methods=['GET'])
def obter_livros():
    return jsonify(livros)
#consultar por id
@app.route('/livros/<int:id>', methods=['GET'])
def obter_livros_por_id(id):
    for livro in livros:
        if livro.get('id') == id:
            return jsonify(livro)
#editar
@app.route('/livros/<int:id>', methods=['PUT'])
def editar_livro_por_id(id):
    livro_alterado = request.get_json()
    for indice, livro in enumerate(livros):
        if livro.get('id') == id:
            livros[indice].update(livro_alterado)
            return jsonify(livros[indice])

#criar
@app.route('/livros', methods=['POST'])
def incluir_novo_livro():
    novo_livro = request.get_json()
    livros.append(novo_livro) 
    return jsonify(livros)

#deletar
app.run(port=5000, host='localhost', debug=True)
