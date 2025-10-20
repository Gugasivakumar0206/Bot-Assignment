// Chat functionality with Rasa integration
class ChatManager {
    constructor() {
        this.baseURL = 'http://localhost:5005';
        this.currentSessionId = null;
        this.isProcessing = false;
        this.init();
    }

    init() {
        this.bindEvents();
        this.loadChatHistory();
    }

    bindEvents() {
        const sendBtn = document.getElementById('send-btn');
        const userInput = document.getElementById('user-input');
        const quickActionBtns = document.querySelectorAll('.quick-action-btn');

        sendBtn.addEventListener('click', () => this.sendMessage());
        userInput.addEventListener('keypress', (e) => {
            if (e.key === 'Enter' && !e.shiftKey) {
                e.preventDefault();
                this.sendMessage();
            }
        });

        // Auto-resize textarea
        userInput.addEventListener('input', () => {
            this.autoResizeTextarea(userInput);
        });

        quickActionBtns.forEach(btn => {
            btn.addEventListener('click', () => {
                userInput.value = btn.textContent;
                this.sendMessage();
            });
        });

        // Mobile menu
        document.getElementById('mobile-menu-btn').addEventListener('click', this.toggleSidebar);
        document.getElementById('sidebar-overlay').addEventListener('click', this.toggleSidebar);
    }

    toggleSidebar() {
        const sidebar = document.getElementById('sidebar');
        const overlay = document.getElementById('sidebar-overlay');
        sidebar.classList.toggle('active');
        overlay.classList.toggle('active');
    }

    autoResizeTextarea(textarea) {
        textarea.style.height = 'auto';
        textarea.style.height = Math.min(textarea.scrollHeight, 120) + 'px';
    }

    async sendMessage() {
        if (this.isProcessing) return;

        const userInput = document.getElementById('user-input');
        const message = userInput.value.trim();

        if (!message) return;

        this.isProcessing = true;
        const sendBtn = document.getElementById('send-btn');
        sendBtn.disabled = true;

        try {
            // Hide welcome screen
            const welcomeScreen = document.getElementById('welcome-screen');
            if (welcomeScreen && !welcomeScreen.classList.contains('hidden')) {
                welcomeScreen.classList.add('hidden');
            }

            // Add user message
            this.addMessage(message, 'user');
            userInput.value = '';
            this.autoResizeTextarea(userInput);

            // Show typing indicator
            this.showTypingIndicator();

            // Send to Rasa backend
            const response = await this.sendToBackend(message);
            this.removeTypingIndicator();
            this.addMessage(response, 'bot');

        } catch (error) {
            this.removeTypingIndicator();
            console.error('Chat error:', error);
            this.addMessage("I'm having trouble connecting right now. Please try again later.", 'bot');
        } finally {
            this.isProcessing = false;
            sendBtn.disabled = false;
            userInput.focus();
        }
    }

    // ✅ Fixed: Correct Rasa API integration
    async sendToBackend(message) {
        try {
            const response = await fetch(`${this.baseURL}/webhooks/rest/webhook`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    sender: this.currentSessionId || "user",
                    message: message
                })
            });

            if (!response.ok) {
                throw new Error(`Failed to connect to Rasa server (HTTP ${response.status})`);
            }

            const data = await response.json();

            // ✅ Rasa returns an array of messages
            if (Array.isArray(data) && data.length > 0) {
                return data.map(msg => msg.text || '').join('\n');
            } else {
                return "No response received from Rasa.";
            }

        } catch (error) {
            console.error("Error communicating with Rasa:", error);
            return "⚠️ Cannot connect to the Rasa server. Please make sure it's running.";
        }
    }

    async loadChatHistory() {
        const token = window.authManager ? window.authManager.getToken() : null;
        if (!token) return;

        try {
            const response = await fetch(`${this.baseURL}/chat/history`, {
                headers: {
                    'Authorization': `Bearer ${token}`
                }
            });

            if (response.ok) {
                const data = await response.json();
                if (data.success && data.chats.length > 0) {
                    this.displayChatHistory(data.chats);
                }
            }
        } catch (error) {
            console.error('Error loading chat history:', error);
        }
    }

    displayChatHistory(chats) {
        const savedChats = document.getElementById('saved-chats');
        savedChats.innerHTML = '';

        if (chats.length === 0) {
            savedChats.innerHTML = '<div class="no-chats">No chat history yet</div>';
            return;
        }

        chats.forEach(chat => {
            const chatItem = document.createElement('div');
            chatItem.className = 'saved-chat-item';
            chatItem.innerHTML = `
                <strong>${chat.title}</strong>
                <small>${new Date(chat.createdAt).toLocaleDateString()}</small>
            `;
            chatItem.addEventListener('click', () => this.loadChatSession(chat._id));
            savedChats.appendChild(chatItem);
        });
    }

    async loadChatSession(sessionId) {
        const token = window.authManager ? window.authManager.getToken() : null;
        if (!token) return;

        try {
            const response = await fetch(`${this.baseURL}/chat/session/${sessionId}`, {
                headers: {
                    'Authorization': `Bearer ${token}`
                }
            });

            if (response.ok) {
                const data = await response.json();
                if (data.success) {
                    this.displayChatSession(data.chat);
                    this.toggleSidebar(); // Close sidebar on mobile
                }
            }
        } catch (error) {
            console.error('Error loading chat session:', error);
        }
    }

    displayChatSession(chat) {
        const chatHistory = document.getElementById('chat-history');
        const welcomeScreen = document.getElementById('welcome-screen');

        chatHistory.innerHTML = '';
        if (welcomeScreen) {
            welcomeScreen.classList.add('hidden');
        }

        chat.messages.forEach(message => {
            this.addMessage(message.content, message.sender, false);
        });

        this.currentSessionId = chat._id;
        chatHistory.scrollTop = chatHistory.scrollHeight;
    }

    addMessage(content, sender, scroll = true) {
        const chatHistory = document.getElementById('chat-history');

        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${sender}`;

        const avatarDiv = document.createElement('div');
        avatarDiv.className = 'avatar';
        avatarDiv.textContent = sender === 'user' ? 'U' : 'TN';

        const contentDiv = document.createElement('div');
        contentDiv.className = 'message-content';

        // Format message with line breaks and markdown-style bold/italic
        const formattedContent = content
            .replace(/\n/g, '<br>')
            .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
            .replace(/\*(.*?)\*/g, '<em>$1</em>');

        contentDiv.innerHTML = formattedContent;

        messageDiv.appendChild(avatarDiv);
        messageDiv.appendChild(contentDiv);
        chatHistory.appendChild(messageDiv);

        if (scroll) {
            setTimeout(() => {
                chatHistory.scrollTop = chatHistory.scrollHeight;
            }, 100);
        }
    }

    showTypingIndicator() {
        const chatHistory = document.getElementById('chat-history');

        const typingDiv = document.createElement('div');
        typingDiv.className = 'message bot';
        typingDiv.id = 'typing-indicator';

        const avatarDiv = document.createElement('div');
        avatarDiv.className = 'avatar';
        avatarDiv.textContent = 'TN';

        const contentDiv = document.createElement('div');
        contentDiv.className = 'message-content typing-indicator';
        contentDiv.innerHTML = 'Typing<span class="typing-dots"><span></span><span></span><span></span></span>';

        typingDiv.appendChild(avatarDiv);
        typingDiv.appendChild(contentDiv);
        chatHistory.appendChild(typingDiv);
        chatHistory.scrollTop = chatHistory.scrollHeight;
    }

    removeTypingIndicator() {
        const typingIndicator = document.getElementById('typing-indicator');
        if (typingIndicator) {
            typingIndicator.remove();
        }
    }

    clearChat() {
        const chatHistory = document.getElementById('chat-history');
        const welcomeScreen = document.getElementById('welcome-screen');

        chatHistory.innerHTML = '';
        if (welcomeScreen) {
            welcomeScreen.classList.remove('hidden');
        }

        this.currentSessionId = null;
    }
}

// Initialize chat manager when the page loads
document.addEventListener('DOMContentLoaded', function() {
    window.chatManager = new ChatManager();

    // Add keyboard shortcut to clear chat (Ctrl+K)
    document.addEventListener('keydown', function(e) {
        if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
            e.preventDefault();
            if (window.chatManager && confirm('Clear current chat?')) {
                window.chatManager.clearChat();
            }
        }
    });
});
