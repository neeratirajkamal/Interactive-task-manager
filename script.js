document.addEventListener('DOMContentLoaded', () => {
    // --- State ---
    let tasks = [];
    let currentFilter = 'all';

    // --- DOM Elements ---
    const taskForm = document.getElementById('task-form');
    const taskInput = document.getElementById('task-input');
    const priorityInput = document.getElementById('priority-input');
    const dueDateInput = document.getElementById('due-date-input');
    const taskList = document.getElementById('task-list');
    const totalCountBtn = document.getElementById('total-count');
    const activeCountBtn = document.getElementById('active-count');
    const completedCountBtn = document.getElementById('completed-count');
    const filterBtns = document.querySelectorAll('.filter-btn');
    const themeToggle = document.getElementById('theme-toggle');

    // --- Initialization ---
    init();

    function init() {
        loadTasks();
        loadTheme();
        renderTasks();
        setupEventListeners();
    }

    // --- Event Listeners ---
    function setupEventListeners() {
        // Form Submission
        taskForm.addEventListener('submit', (e) => {
            e.preventDefault();
            const text = taskInput.value.trim();
            const priority = priorityInput.value;
            const dueDate = dueDateInput.value;
            
            if (text) {
                addTask(text, priority, dueDate);
                taskForm.reset();
                // Reset defaults
                priorityInput.value = 'medium';
            }
        });

        // Filters
        filterBtns.forEach(btn => {
            btn.addEventListener('click', () => {
                // Update active state
                filterBtns.forEach(b => b.classList.remove('active'));
                btn.classList.add('active');
                
                // Set filter and render
                currentFilter = btn.dataset.filter;
                renderTasks();
            });
        });

        // Theme Toggle
        themeToggle.addEventListener('click', toggleTheme);

        // Task List Delegation (Delete, Complete, Edit)
        taskList.addEventListener('click', handleTaskAction);

        // Drag and Drop
        taskList.addEventListener('dragover', handleDragOver);
    }

    // --- Task Logic ---
    function addTask(text, priority, dueDate) {
        const task = {
            id: Date.now().toString(),
            text,
            priority,
            dueDate,
            completed: false,
            createdAt: new Date().toISOString()
        };
        
        tasks.unshift(task); // Add to top
        saveTasks();
        renderTasks();
    }

    function deleteTask(id) {
        tasks = tasks.filter(t => t.id !== id);
        saveTasks();
        renderTasks();
    }

    function toggleComplete(id) {
        const task = tasks.find(t => t.id === id);
        if (task) {
            task.completed = !task.completed;
            saveTasks();
            renderTasks();
        }
    }

    /* 
     * In a real app we might use a modal, but for simplicity we'll prompt.
     * Could be improved with inline editing later.
     */
    function editTask(id) {
        const task = tasks.find(t => t.id === id);
        if (!task) return;

        const newText = prompt("Edit task:", task.text);
        if (newText !== null && newText.trim() !== "") {
            task.text = newText.trim();
            saveTasks();
            renderTasks();
        }
    }

    function handleTaskAction(e) {
        const target = e.target;
        const item = target.closest('.task-item');
        if (!item) return;
        const id = item.dataset.id;

        if (target.classList.contains('delete-btn') || target.closest('.delete-btn')) {
            deleteTask(id);
        } else if (target.classList.contains('edit-btn') || target.closest('.edit-btn')) {
            editTask(id);
        } else if (target.classList.contains('task-checkbox')) {
            toggleComplete(id);
        }
    }

    // --- Rendering ---
    function renderTasks() {
        // Filter
        let filteredTasks = tasks;
        if (currentFilter === 'active') {
            filteredTasks = tasks.filter(t => !t.completed);
        } else if (currentFilter === 'completed') {
            filteredTasks = tasks.filter(t => t.completed);
        }

        // Stats Update
        updateStats();

        // Clear list
        taskList.innerHTML = '';

        filteredTasks.forEach(task => {
            const li = createTaskElement(task);
            taskList.appendChild(li);
        });
    }

    function createTaskElement(task) {
        const li = document.createElement('li');
        li.className = `task-item ${task.completed ? 'completed' : ''}`;
        li.draggable = true;
        li.dataset.id = task.id;

        // Date formatting
        const dateDisplay = task.dueDate ? new Date(task.dueDate).toLocaleDateString() : '';

        li.innerHTML = `
            <div class="checkbox-wrapper">
                <input type="checkbox" class="task-checkbox" ${task.completed ? 'checked' : ''} aria-label="Mark as complete">
            </div>
            <div class="task-content">
                <span class="task-text">${escapeHtml(task.text)}</span>
                <div class="task-meta">
                    <span class="priority-badge priority-${task.priority}">${task.priority}</span>
                    ${dateDisplay ? `<span class="due-date">📅 ${dateDisplay}</span>` : ''}
                </div>
            </div>
            <div class="task-actions">
                <button class="action-btn edit-btn" aria-label="Edit">✏️</button>
                <button class="action-btn delete-btn" aria-label="Delete">🗑️</button>
            </div>
        `;

        // Add drag events
        li.addEventListener('dragstart', () => {
            li.classList.add('dragging');
        });

        li.addEventListener('dragend', () => {
            li.classList.remove('dragging');
            
            // Reorder array based on new DOM order
            updateOrder();
        });

        return li;
    }

    function updateStats() {
        const total = tasks.length;
        const completed = tasks.filter(t => t.completed).length;
        const active = total - completed;

        totalCountBtn.textContent = total;
        activeCountBtn.textContent = active;
        completedCountBtn.textContent = completed;
    }

    function escapeHtml(text) {
        const div = document.createElement('div');
        div.textContent = text;
        return div.innerHTML;
    }

    // --- Drag & Drop ---
    function handleDragOver(e) {
        e.preventDefault();
        const draggingItem = document.querySelector('.dragging');
        const siblings = [...taskList.querySelectorAll('.task-item:not(.dragging)')];
        
        const nextSibling = siblings.find(sibling => {
            return e.clientY <= sibling.getBoundingClientRect().top + sibling.getBoundingClientRect().height / 2;
        });
        
        taskList.insertBefore(draggingItem, nextSibling);
    }

    function updateOrder() {
        // Init logic to sync DOM order to array `tasks`
        // We need to rebuild the `tasks` array based on the DOM IDs
        // However, we must be careful with filters. Dragging is usually only enabled on 'All' or we handle complex logic.
        // For simplicity, we only allow reordering when filter is 'All' or we warn user.
        // Or we just reorder the visible ones and keep invisible ones at bottom?
        
        if (currentFilter !== 'all') return; // Disable reordering on filtered views for simplicity

        const newOrderIds = [...taskList.querySelectorAll('.task-item')].map(item => item.dataset.id);
        
        // Sort tasks array based on the new order
        tasks.sort((a, b) => {
            return newOrderIds.indexOf(a.id) - newOrderIds.indexOf(b.id);
        });
        
        saveTasks();
    }

    // --- Persistence ---
    function saveTasks() {
        localStorage.setItem('tasks', JSON.stringify(tasks));
    }

    function loadTasks() {
        const saved = localStorage.getItem('tasks');
        if (saved) {
            tasks = JSON.parse(saved);
        }
    }

    // --- Theme ---
    function toggleTheme() {
        const html = document.documentElement;
        const currentTheme = html.getAttribute('data-theme');
        const newTheme = currentTheme === 'light' ? 'dark' : 'light';
        
        html.setAttribute('data-theme', newTheme);
        localStorage.setItem('theme', newTheme);
        
        // Update icon
        const btn = document.getElementById('theme-toggle').querySelector('span');
        btn.textContent = newTheme === 'light' ? '🌙' : '☀️';
    }

    function loadTheme() {
        const savedTheme = localStorage.getItem('theme') || 'light';
        document.documentElement.setAttribute('data-theme', savedTheme);
        const btn = document.getElementById('theme-toggle').querySelector('span');
        btn.textContent = savedTheme === 'light' ? '🌙' : '☀️';
    }
});
