class CollegeModule {
    constructor() {
        this.input = document.getElementById('college-question');
        this.btnAsk = document.getElementById('btn-ask-college');
        this.box = document.getElementById('college-answer-box');

        this.init();
    }

    init() {
        if (this.btnAsk) {
            this.btnAsk.addEventListener('click', () => this.handleAsk());
        }
    }

    async handleAsk() {
        const q = this.input.value.trim();
        if (!q) return;

        this.box.innerHTML = '<p class="placeholder-text">Querying official college knowledge database... 🏛️</p>';

        try {
            const res = await ApiClient.post('/ai-proxy/college/ask', { question: q });
            this.box.innerHTML = `<h4><i class="fa-solid fa-building-columns"></i> Official Administrative Response:</h4><p style="margin-top:10px; line-height:1.6;">${res.answer.replace(/\n/g, '<br>')}</p>`;
        } catch (err) {
            this.box.innerHTML = `<p style="color: var(--danger);">⚠️ College KB query error: ${err.message}</p>`;
        }
    }
}
