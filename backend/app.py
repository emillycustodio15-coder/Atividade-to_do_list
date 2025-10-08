from flask import Flask, jsonify, request
from flask_cors import CORS
from database import Database

app = Flask(__name__)
CORS(app)  # Permite o frontend se conectar
db = Database()

# Rota para pegar todas as tarefas
@app.route('/api/todos', methods=['GET'])
def get_todos():
    todos = db.get_all_todos()
    return jsonify(todos)

# Rota para adicionar nova tarefa
@app.route('/api/todos', methods=['POST'])
def add_todo():
    data = request.get_json()
    todo = db.add_todo(data)
    return jsonify(todo), 201

# Rota para atualizar tarefa
@app.route('/api/todos/<int:todo_id>', methods=['PUT'])
def update_todo(todo_id):
    data = request.get_json()
    updated_todo = db.update_todo(todo_id, data)
    return jsonify(updated_todo)

# Rota para deletar tarefa
@app.route('/api/todos/<int:todo_id>', methods=['DELETE'])
def delete_todo(todo_id):
    success = db.delete_todo(todo_id)
    return jsonify({'success': success})

if __name__ == '__main__':
    print("🚀 Servidor backend rodando em http://localhost:5000")
    app.run(debug=True, port=5000)