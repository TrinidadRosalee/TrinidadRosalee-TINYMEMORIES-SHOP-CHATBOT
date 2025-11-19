document.addEventListener('DOMContentLoaded', function() {
    const chatForm = document.getElementById('chat-form');
    const userInput = document.getElementById('user-input');
    const chatBox = document.getElementById('chat-box');
    const csrftoken = document.querySelector('[name=csrfmiddlewaretoken]').value;

    // Add send icon to button
    const sendButton = chatForm.querySelector('button');
    sendButton.innerHTML = '&#10148;'; // Send icon

    chatForm.addEventListener('submit', function(e) {
        e.preventDefault();
        const userMessage = userInput.value.trim();

        if (userMessage) {
            appendMessage(userMessage, 'user-message');
            userInput.value = '';
            showTypingIndicator();

            // --- ITO ANG BINAGO NATIN ---
            // Tinanggal natin ang '/chatbot' sa unahan
            fetch('/get-response/', {
            // -----------------------------
                method: 'POST',
                headers: {
                    'Content-Type': 'application/x-www-form-urlencoded',
                    'X-CSRFToken': csrftoken,
                },
                body: `message=${encodeURIComponent(userMessage)}`
            })
            .then(response => response.json())
            .then(data => {
                removeTypingIndicator();
                appendMessage(data.response, 'bot-message');
            })
            .catch(error => {
                removeTypingIndicator();
                appendMessage('Error: Could not get a response.', 'bot-message');
                console.error('Error:', error);
            });
        }
    });

    function appendMessage(message, className) {
        const messageDiv = document.createElement('div');
        messageDiv.className = `message ${className}`;
        
        const p = document.createElement('p');
        p.textContent = message;
        messageDiv.appendChild(p);

        chatBox.appendChild(messageDiv);
        chatBox.scrollTop = chatBox.scrollHeight;
    }

    function showTypingIndicator() {
        const typingDiv = document.createElement('div');
        typingDiv.id = 'typing-indicator';
        typingDiv.className = 'message bot-message';
        typingDiv.innerHTML = `<p>...</p>`;
        chatBox.appendChild(typingDiv);
        chatBox.scrollTop = chatBox.scrollHeight;
    }

    function removeTypingIndicator() {
        const typingIndicator = document.getElementById('typing-indicator');
        if (typingIndicator) {
            typingIndicator.remove();
        }
    }
});