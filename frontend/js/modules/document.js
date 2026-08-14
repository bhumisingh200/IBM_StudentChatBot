class DocumentModule {
    constructor() {
        this.dropZone = document.getElementById('drop-zone');
        this.fileInput = document.getElementById('pdf-file-input');
        this.indexedCard = document.getElementById('indexed-doc-info');
        this.docFilename = document.getElementById('doc-filename');
        this.docChunksInfo = document.getElementById('doc-chunks-info');
        this.questionInput = document.getElementById('rag-question-input');
        this.btnQuery = document.getElementById('btn-rag-query');
        this.responseBox = document.getElementById('rag-response-box');

        this.currentDocId = null;
        this.init();
    }

    init() {
        if (this.fileInput) {
            this.fileInput.addEventListener('change', (e) => {
                if (e.target.files.length > 0) {
                    this.uploadFile(e.target.files[0]);
                    e.target.value = '';
                }
            });
        }
        if (this.dropZone) {
            this.dropZone.addEventListener('dragover', (e) => {
                e.preventDefault();
                this.dropZone.style.borderColor = 'var(--primary)';
            });
            this.dropZone.addEventListener('dragleave', () => {
                this.dropZone.style.borderColor = 'var(--border-color)';
            });
            this.dropZone.addEventListener('drop', (e) => {
                e.preventDefault();
                this.dropZone.style.borderColor = 'var(--border-color)';
                if (e.dataTransfer.files.length > 0) this.uploadFile(e.dataTransfer.files[0]);
            });
        }
        if (this.btnQuery) {
            this.btnQuery.addEventListener('click', (e) => {
                if (e) e.preventDefault();
                this.handleQuery();
            });
        }
        
        const btnIndexPaste = document.getElementById('btn-rag-index-paste');
        if (btnIndexPaste) {
            btnIndexPaste.addEventListener('click', (e) => {
                if (e) e.preventDefault();
                this.handleIndexPastedText();
            });
        }

        if (this.questionInput) {
            this.questionInput.addEventListener('keydown', (e) => {
                if (e.key === 'Enter') {
                    e.preventDefault();
                    this.handleQuery();
                }
            });
        }
    }

    async handleIndexPastedText() {
        const pasteElem = document.getElementById('rag-paste-text');
        const text = pasteElem ? pasteElem.value.trim() : '';
        if (!text) return alert('Please paste lecture notes text first.');

        this.responseBox.innerHTML = '<p class="placeholder-text">Chunking & Indexing pasted notes into RAG Vector Store... ⚡</p>';

        try {
            const res = await ApiClient.post('/rag/index-text', {
                title: 'Pasted_Notes.txt',
                text: text
            }, true);

            this.currentDocId = res.document_id;
            this.docFilename.textContent = res.filename;
            this.docChunksInfo.textContent = `Indexed into ${res.chunk_count} vector chunks`;
            this.indexedCard.classList.remove('hidden');

            this.responseBox.innerHTML = `<p style="color: var(--success);"><i class="fa-solid fa-circle-check"></i> Pasted notes successfully indexed into RAG! Type your question above.</p>`;
        } catch (err) {
            this.responseBox.innerHTML = `<p style="color: var(--danger);">⚠️ Indexing failed: ${err.message}</p>`;
        }
    }

    async uploadFile(file) {
        const formData = new FormData();
        formData.append('file', file);

        this.responseBox.innerHTML = '<p class="placeholder-text">Extracting text & indexing PDF into RAG Vector Store... ⏳</p>';

        try {
            const res = await ApiClient.uploadFile('/rag/upload', formData);
            this.currentDocId = res.document_id;
            
            this.docFilename.textContent = res.filename;
            this.docChunksInfo.textContent = `Indexed into ${res.chunk_count} vector chunks`;
            this.indexedCard.classList.remove('hidden');

            this.responseBox.innerHTML = `<p style="color: var(--success);"><i class="fa-solid fa-circle-check"></i> Document "${res.filename}" successfully uploaded and indexed! Ask any question above.</p>`;
        } catch (err) {
            this.responseBox.innerHTML = `<p style="color: var(--danger);">⚠️ Upload failed: ${err.message}</p>`;
        }
    }

    async handleQuery() {
        if (!this.currentDocId) {
            alert('Please upload a PDF document first.');
            return;
        }

        const q = this.questionInput.value.trim();
        if (!q) return;

        this.responseBox.innerHTML = '<p class="placeholder-text">Searching RAG vector store & retrieving grounded answer... 🔍</p>';

        try {
            const res = await ApiClient.post('/rag/query', {
                document_id: this.currentDocId,
                question: q
            }, true); // direct Python RAG route

            let html = `<h4><i class="fa-solid fa-file-invoice"></i> Grounded AI Response:</h4><p>${res.answer.replace(/\n/g, '<br>')}</p>`;
            
            if (res.sources && res.sources.length > 0) {
                html += `<div style="margin-top:15px; font-size:12px; color:var(--text-muted);">
                    <strong>Retrieved Vector Sources:</strong> Chunks ${res.sources.map(s => s.chunk_id).join(', ')}
                </div>`;
            }

            this.responseBox.innerHTML = html;
        } catch (err) {
            this.responseBox.innerHTML = `<p style="color: var(--danger);">⚠️ RAG query error: ${err.message}</p>`;
        }
    }
}
