class CodingModule {
    constructor() {
        this.snippet = document.getElementById('coding-snippet');
        this.errorMsg = document.getElementById('coding-error-msg');
        this.btnAnalyze = document.getElementById('btn-analyze-code');
        this.output = document.getElementById('coding-output');
        
        this.init();
    }

    init() {
        if (this.btnAnalyze) {
            this.btnAnalyze.addEventListener('click', () => this.handleAnalyzeCode());
        }
    }

    async handleAnalyzeCode() {
        const code = this.snippet.value.trim();
        if (!code) {
            alert('Please paste a code snippet first.');
            return;
        }

        const err = this.errorMsg.value.trim();
        this.output.innerHTML = '<p class="placeholder-text">Diagnosing code syntax, root cause, and generating fix... ⏳</p>';

        try {
            const res = await ApiClient.post('/ai-proxy/coding', {
                code: code,
                error_message: err
            });

            const html = this.formatAnalysis(res.analysis || 'Analysis complete.');
            this.output.innerHTML = html;
        } catch (error) {
            this.output.innerHTML = `<p style="color: var(--danger);">⚠️ Error analyzing code: ${error.message}</p>`;
        }
    }

    formatAnalysis(text) {
        let html = text
            .replace(/### (.*?)\n/g, '<h3 style="color:#a5b4fc; margin-top:14px;">$1</h3>')
            .replace(/#### (.*?)\n/g, '<h4 style="color:#38bdf8; margin-top:10px;">$1</h4>')
            .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
            .replace(/```(java|python|cpp|html|javascript)?\n([\s\S]*?)```/g, '<pre style="background:#000; padding:12px; border-radius:8px; margin:10px 0;"><code style="font-family:var(--font-code); color:#10b981;">$2</code></pre>')
            .replace(/`([^`]+)`/g, '<code style="background:#111; color:#38bdf8; padding:2px 4px;">$1</code>')
            .replace(/\n/g, '<br>');
        return html;
    }
}
