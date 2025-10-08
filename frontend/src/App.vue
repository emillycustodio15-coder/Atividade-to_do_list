<template>
  <div class="app">
    <div class="container">
      <h1>📝 Minha Lista de Tarefas</h1>
      
      <div class="add-todo">
        <input 
          v-model="newTodo" 
          @keyup.enter="addTodo"
          placeholder="Digite uma nova tarefa..."
          class="todo-input"
        >
        <button @click="addTodo" class="add-btn">Adicionar</button>
      </div>

      <!-- Lista de tarefas -->
      <div class="todo-list">
        <div 
          v-for="todo in todos" 
          :key="todo.id"
          :class="['todo-item', { completed: todo.completed }]"
        >
          <input 
            type="checkbox" 
            v-model="todo.completed"
            class="checkbox"
          >
          <span class="todo-text">{{ todo.text }}</span>
          <button @click="deleteTodo(todo.id)" class="delete-btn">🗑️</button>
        </div>
      </div>

      <div v-if="todos.length === 0" class="empty-message">
        Nenhuma tarefa encontrada. Adicione uma acima!
      </div>

      <!-- Modo offline -->
      <div v-if="offlineMode" class="offline-notice">
        ⚠️ Modo offline - Dados salvos localmente
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'App',
  data() {
    return {
      todos: [],
      newTodo: '',
      offlineMode: false
    }
  },
  mounted() {
    this.loadTodos();
  },
  methods: {
    loadTodos() {
      // Tenta carregar do localStorage primeiro
      const saved = localStorage.getItem('todos');
      if (saved) {
        this.todos = JSON.parse(saved);
      }
    },
    saveTodos() {
      localStorage.setItem('todos', JSON.stringify(this.todos));
    },
    addTodo() {
      if (this.newTodo.trim() === '') return;
      
      const newTodo = {
        id: Date.now(), // ID único baseado no timestamp
        text: this.newTodo.trim(),
        completed: false
      };
      
      // Adiciona IMEDIATAMENTE na lista
      this.todos.unshift(newTodo);
      this.newTodo = '';
      
      // Salva no localStorage
      this.saveTodos();
      
      // Tenta enviar para a API (opcional)
      this.trySendToAPI(newTodo);
    },
    async trySendToAPI(todo) {
      try {
        // Esta parte é opcional - só funciona se o backend estiver correto
        await fetch('/api/todos', {
          method: 'POST',
          headers: {
            'Content-Type': 'application/json',
          },
          body: JSON.stringify(todo)
        });
      } catch (error) {
        console.log('API offline, mas dados salvos localmente');
        this.offlineMode = true;
      }
    },
    deleteTodo(todoId) {
      this.todos = this.todos.filter(todo => todo.id !== todoId);
      this.saveTodos();
    }
  }
}
</script>

<style>
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

.app {
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  padding: 20px;
  font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
}

.container {
  max-width: 600px;
  margin: 0 auto;
  background: white;
  border-radius: 15px;
  padding: 30px;
  box-shadow: 0 10px 30px rgba(0,0,0,0.2);
}

h1 {
  text-align: center;
  color: #333;
  margin-bottom: 30px;
  font-size: 2.5em;
}

.add-todo {
  display: flex;
  gap: 10px;
  margin-bottom: 30px;
}

.todo-input {
  flex: 1;
  padding: 12px 15px;
  border: 2px solid #ddd;
  border-radius: 8px;
  font-size: 16px;
  outline: none;
  transition: border-color 0.3s;
}

.todo-input:focus {
  border-color: #667eea;
}

.add-btn {
  padding: 12px 25px;
  background: #667eea;
  color: white;
  border: none;
  border-radius: 8px;
  cursor: pointer;
  font-size: 16px;
  transition: background 0.3s;
}

.add-btn:hover {
  background: #5a6fd8;
}

.todo-list {
  space-y: 10px;
}

.todo-item {
  display: flex;
  align-items: center;
  gap: 15px;
  padding: 15px;
  background: #f8f9fa;
  border-radius: 8px;
  margin-bottom: 10px;
  transition: all 0.3s;
}

.todo-item:hover {
  background: #e9ecef;
  transform: translateX(5px);
}

.todo-item.completed {
  opacity: 0.7;
  background: #d4edda;
}

.checkbox {
  width: 20px;
  height: 20px;
  cursor: pointer;
}

.todo-text {
  flex: 1;
  font-size: 16px;
}

.todo-item.completed .todo-text {
  text-decoration: line-through;
  color: #6c757d;
}

.delete-btn {
  background: none;
  border: none;
  cursor: pointer;
  font-size: 18px;
  padding: 5px;
  border-radius: 4px;
  transition: background 0.3s;
}

.delete-btn:hover {
  background: #ffebee;
}

.empty-message {
  text-align: center;
  color: #6c757d;
  font-style: italic;
  padding: 40px;
  font-size: 18px;
}

.offline-notice {
  text-align: center;
  background: #fff3cd;
  color: #856404;
  padding: 10px;
  border-radius: 8px;
  margin-top: 15px;
  border: 1px solid #ffeaa7;
}
</style>