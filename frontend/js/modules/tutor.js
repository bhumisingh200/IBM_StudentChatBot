class TutorModule {
    constructor() {
        this.input = document.getElementById('tutor-input');
        this.btnSend = document.getElementById('btn-tutor-send');
        this.pdfInput = document.getElementById('tutor-pdf-input');
        this.activeDocBar = document.getElementById('tutor-active-doc-bar');
        this.docNameElem = document.getElementById('tutor-doc-name');
        this.chatHistory = document.getElementById('tutor-chat-history');
        this.difficulty = document.getElementById('tutor-difficulty');
        this.mode = document.getElementById('tutor-mode');
        
        this.attachedDocId = null;
        this.attachedDocName = '';
        this.init();
    }

    init() {
        if (this.btnSend) {
            this.btnSend.addEventListener('click', () => this.handleSendMessage());
        }
        if (this.pdfInput) {
            this.pdfInput.addEventListener('change', (e) => {
                if (e.target.files.length > 0) {
                    this.handleAttachDocument(e.target.files[0]);
                    e.target.value = '';
                }
            });
        }
        if (this.input) {
            this.input.addEventListener('keydown', (e) => {
                if (e.key === 'Enter' && !e.shiftKey) {
                    e.preventDefault();
                    this.handleSendMessage();
                }
            });
        }
    }

    async handleAttachDocument(file) {
        const formData = new FormData();
        formData.append('file', file);
        
        this.appendMessage('ai', `📄 *Uploading and indexing "${file.name}" into RAG Vector Store... ⏳*`);

        try {
            const res = await ApiClient.uploadFile('/rag/upload', formData);
            this.attachedDocId = res.document_id;
            this.attachedDocName = file.name;
            
            if (this.docNameElem) this.docNameElem.textContent = file.name;
            if (this.activeDocBar) this.activeDocBar.classList.remove('hidden');

            this.appendMessage('ai', `✅ *Document "${file.name}" successfully indexed into RAG (${res.chunk_count} vector chunks). Ask any question related to this document!*`);
        } catch (err) {
            this.appendMessage('ai', `⚠️ *Failed to upload document: ${err.message}*`);
        }
    }

    clearDocument() {
        this.attachedDocId = null;
        this.attachedDocName = '';
        if (this.activeDocBar) this.activeDocBar.classList.add('hidden');
        this.appendMessage('ai', 'ℹ️ *Cleared attached document. Returned to standard AI tutor mode.*');
    }

    async handleSendMessage() {
        const text = this.input.value.trim();
        if (!text) return;

        // Render user message
        this.appendMessage('user', text);
        this.input.value = '';

        // Show typing indicator
        const typingId = this.appendTyping();

        try {
            let res;
            if (this.attachedDocId) {
                // Grounded RAG Query on Attached PDF
                res = await ApiClient.post('/rag/query', {
                    document_id: this.attachedDocId,
                    question: text
                }, true);
                
                this.removeTyping(typingId);
                const replyText = res.answer || 'No response generated from document.';
                this.appendMessage('ai', replyText);
            } else {
                const diff = this.difficulty.value;
                const modeVal = this.mode.value;
                
                res = await ApiClient.post('/ai-proxy/chat', {
                    message: text,
                    difficulty: diff,
                    mode: modeVal
                });

                this.removeTyping(typingId);
                this.appendMessage('ai', res.reply || 'No response generated.');
            }
        } catch (err) {
            this.removeTyping(typingId);
            this.appendMessage('ai', `⚠️ Error getting response: ${err.message}`);
        }
    }

    appendMessage(sender, text) {
        const msgDiv = document.createElement('div');
        msgDiv.className = `chat-message ${sender === 'user' ? 'user-message' : 'ai-message'}`;
        
        const avatarIcon = sender === 'user' ? '<i class="fa-solid fa-user"></i>' : '<i class="fa-solid fa-robot"></i>';
        const formattedText = this.formatMarkdown(text);
        
        msgDiv.innerHTML = `
            <div class="message-avatar">${avatarIcon}</div>
            <div class="message-content">${formattedText}</div>
        `;
        
        this.chatHistory.appendChild(msgDiv);
        this.chatHistory.scrollTop = this.chatHistory.scrollHeight;
    }

    appendTyping() {
        const id = 'typing-' + Date.now();
        const msgDiv = document.createElement('div');
        msgDiv.className = 'chat-message ai-message';
        msgDiv.id = id;
        msgDiv.innerHTML = `
            <div class="message-avatar"><i class="fa-solid fa-robot"></i></div>
            <div class="message-content"><p><em>EduMind AI is thinking... 💭</em></p></div>
        `;
        this.chatHistory.appendChild(msgDiv);
        this.chatHistory.scrollTop = this.chatHistory.scrollHeight;
        return id;
    }

    removeTyping(id) {
        const elem = document.getElementById(id);
        if (elem) elem.remove();
    }

    formatMarkdown(text) {
        if (!text) return '';
        let html = text
            .replace(/### (.*?)\n/g, '<h3>$1</h3>')
            .replace(/#### (.*?)\n/g, '<h4>$1</h4>')
            .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
            .replace(/\*(.*?)\*/g, '<em>$1</em>')
            .replace(/```(java|python|cpp|javascript)?\n([\s\S]*?)```/g, '<pre><code>$2</code></pre>')
            .replace(/`([^`]+)`/g, '<code>$1</code>')
            .replace(/\n\n/g, '<br><br>');
        return html;
    }
}
