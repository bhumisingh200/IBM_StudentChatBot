class SummaryModule {
    constructor() {
        this.input = document.getElementById('summary-input');
        this.btnSummarize = document.getElementById('btn-summarize');
        this.output = document.getElementById('summary-output');

        this.init();
    }

    init() {
        if (this.btnSummarize) {
            this.btnSummarize.addEventListener('click', () => this.handleSummarize());
        }
    }

    async handleSummarize() {
        const text = this.input.value.trim();
        if (!text) return alert('Please paste or type study notes to summarize.');

        this.output.innerHTML = '<p class="placeholder-text">Generating structured key concepts and exam revision tips... ⚡</p>';

        try {
            const res = await ApiClient.post('/ai-proxy/chat', {
                message: text,
                mode: 'Summarize'
            });

            const html = this.formatSummary(res.reply || 'Summary generated.');
            this.output.innerHTML = html;
        } catch (err) {
            this.output.innerHTML = `<p style="color: var(--danger);">⚠️ Summarizer error: ${err.message}</p>`;
        }
    }

    formatSummary(text) {
        return text
            .replace(/### (.*?)\n/g, '<h3 style="color:#a5b4fc; margin-top:12px;">$1</h3>')
            .replace(/\*\*(.*?)\*\*/g, '<strong>$1</strong>')
            .replace(/\n/g, '<br>');
    }
}
