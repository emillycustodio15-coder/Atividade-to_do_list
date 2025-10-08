from pymongo import MongoClient
from datetime import datetime

class Database:
    def __init__(self):
        self.client = MongoClient('mongodb://localhost:27017/')
        self.db = self.client['todo_app']
        self.todos = self.db['todos']
    
    def get_all_todos(self):
        todos = list(self.todos.find({}, {'_id': 0}))
        return todos
    
    def add_todo(self, todo_data):
        todo_data['id'] = self.get_next_id()
        todo_data['created_at'] = datetime.now().isoformat()
        todo_data['status'] = 'pendente'
        self.todos.insert_one(todo_data)
        return todo_data
    
    def update_todo(self, todo_id, updates):
        self.todos.update_one(
            {'id': todo_id}, 
            {'$set': updates}
        )
        return self.todos.find_one({'id': todo_id}, {'_id': 0})
    
    def delete_todo(self, todo_id):
        result = self.todos.delete_one({'id': todo_id})
        return result.deleted_count > 0
    
    def get_next_id(self):
        last_todo = self.todos.find_one(sort=[("id", -1)])
        return last_todo['id'] + 1 if last_todo else 1
    
    def mark_as_completed(self, todo_id):
        return self.update_todo(todo_id, {'status': 'concluido'})
    
    def mark_as_pending(self, todo_id):
        return self.update_todo(todo_id, {'status': 'pendente'})
    
    def get_todos_by_status(self, status):
        todos = list(self.todos.find({'status': status}, {'_id': 0}))
        return todos