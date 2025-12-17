document.addEventListener('DOMContentLoaded', () => {
    const startBtn = document.getElementById('send-btn');
    const inputField = document.getElementById('user-input');
    const chatArea = document.getElementById('chat-area');

    // Generate a random session ID for this browser tab
    const sessionId = "web_session_" + Math.random().toString(36).substr(2, 9);

    function formatTime() {
        const now = new Date();
        return now.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
    }

    function appendMessage(text, type) {
        const msgDiv = document.createElement('div');
        msgDiv.classList.add('message', type);

        const bubble = document.createElement('div');
        bubble.classList.add('bubble');

        // Handle simple newlines
        bubble.innerHTML = text.replace(/\n/g, '<br>') + `<span class="time">${formatTime()}</span>`;

        msgDiv.appendChild(bubble);
        chatArea.appendChild(msgDiv);
        chatArea.scrollTop = chatArea.scrollHeight;
    }

    async function sendMessage() {
        const text = inputField.value.trim();
        if (!text) return;

        // Clear input
        inputField.value = '';

        // Add user message to UI
        appendMessage(text, 'sent');

        try {
            const response = await fetch('/chat', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    user_input: text,
                    session_id: sessionId
                })
            });

            if (!response.ok) {
                throw new Error('Network response was not ok');
            }

            const data = await response.json();

            // Artificial delay for realism (1s)
            setTimeout(() => {
                appendMessage(data.response, 'received');
            }, 500 + Math.random() * 500);

        } catch (error) {
            console.error('Error:', error);
            appendMessage('⚠️ Error connecting to Ramakant.', 'received');
        }
    }

    // Event Listeners
    startBtn.addEventListener('click', sendMessage);

    inputField.addEventListener('keypress', (e) => {
        if (e.key === 'Enter') {
            sendMessage();
        }
    });
});
