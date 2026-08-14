class ComplaintsModule {
    constructor() {
        this.descInput = document.getElementById('complaint-desc');
        this.btnClassify = document.getElementById('btn-classify-ticket');
        this.btnSubmit = document.getElementById('btn-submit-ticket');
        this.tagPreview = document.getElementById('ticket-tag-preview');
        this.tagCategory = document.getElementById('tag-category');
        this.tagSub = document.getElementById('tag-sub');
        this.tagPriority = document.getElementById('tag-priority');
        this.ticketsContainer = document.getElementById('tickets-container');

        this.classifiedData = null;
        this.init();
    }

    init() {
        if (this.btnClassify) {
            this.btnClassify.addEventListener('click', () => this.handleClassify());
        }
        if (this.btnSubmit) {
            this.btnSubmit.addEventListener('click', () => this.handleSubmitTicket());
        }
    }

    async handleClassify() {
        const desc = this.descInput.value.trim();
        if (!desc) return alert('Please enter issue description.');

        try {
            const res = await ApiClient.post('/ai-proxy/complaint/classify', { description: desc });
            this.classifiedData = res;

            this.tagCategory.textContent = res.category;
            this.tagSub.textContent = res.subcategory;
            this.tagPriority.textContent = res.priority;
            this.tagPriority.className = `badge-priority ${res.priority.toLowerCase()}`;
            this.tagPreview.classList.remove('hidden');
        } catch (err) {
            alert('Classification error: ' + err.message);
        }
    }

    async handleSubmitTicket() {
        const desc = this.descInput.value.trim();
        if (!desc) return alert('Please enter issue description.');

        if (!this.classifiedData) {
            await this.handleClassify();
        }

        const userId = AuthManager.getUserId();

        try {
            const ticket = {
                userId: userId,
                studentName: 'Student Account',
                description: desc,
                category: this.classifiedData.category,
                subcategory: this.classifiedData.subcategory,
                priority: this.classifiedData.priority
            };

            const saved = await ApiClient.post('/complaints/create', ticket);
            alert(`Ticket #${saved.id || 'TICK-101'} created successfully! Assigned to ${saved.category}.`);
            
            this.descInput.value = '';
            this.tagPreview.classList.add('hidden');
            this.classifiedData = null;
            this.loadTickets();
        } catch (err) {
            alert('Ticket submission error: ' + err.message);
        }
    }

    async loadTickets() {
        const userId = AuthManager.getUserId();
        const tickets = await ApiClient.get(`/complaints/my-tickets/${userId}`);
        
        if (tickets && tickets.length > 0) {
            let html = '';
            tickets.forEach(t => {
                html += `
                    <div class="ticket-item">
                        <div class="ticket-header">
                            <span class="ticket-id">#TICK-${t.id}</span>
                            <span class="badge-priority ${t.priority ? t.priority.toLowerCase() : 'medium'}">${t.priority}</span>
                        </div>
                        <h4>${t.category} (${t.subcategory})</h4>
                        <p>${t.description}</p>
                        <div class="ticket-footer" style="margin-top:8px; font-size:12px;">Status: <strong style="color: var(--accent);">${t.status}</strong></div>
                    </div>
                `;
            });
            this.ticketsContainer.innerHTML = html;
        }
    }
}
