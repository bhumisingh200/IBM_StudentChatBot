document.addEventListener('DOMContentLoaded', () => {
    // Initialize Auth Manager
    window.authManager = new AuthManager();

    // Initialize Module Handlers
    window.tutorModule = new TutorModule();
    window.codingModule = new CodingModule();
    window.documentModule = new DocumentModule();
    window.quizModule = new QuizModule();
    window.summaryModule = new SummaryModule();
    window.collegeModule = new CollegeModule();
    window.complaintsModule = new ComplaintsModule();
    window.analyticsModule = new AnalyticsModule();

    // Setup Sidebar Navigation
    const navItems = document.querySelectorAll('.nav-item');
    const views = document.querySelectorAll('.module-view');
    const intentText = document.getElementById('current-intent-text');

    const intentMap = {
        'tutor': 'STUDY',
        'coding': 'CODING',
        'document': 'DOCUMENT (RAG)',
        'quiz': 'QUIZ',
        'summary': 'SUMMARY',
        'college': 'COLLEGE KB',
        'complaints': 'COMPLAINT',
        'analytics': 'LEARNING PATH'
    };

    navItems.forEach(item => {
        item.addEventListener('click', (e) => {
            e.preventDefault();
            const targetModule = item.getAttribute('data-module');

            // Update Nav Active state
            navItems.forEach(n => n.classList.remove('active'));
            item.classList.add('active');

            // Update View Display
            views.forEach(view => {
                if (view.id === `view-${targetModule}`) {
                    view.classList.add('active');
                } else {
                    view.classList.remove('active');
                }
            });

            // Update Intent Badge
            if (intentText && intentMap[targetModule]) {
                intentText.textContent = intentMap[targetModule];
            }
        });
    });

    // Check Python AI Service Health
    checkAiHealth();
});

async function checkAiHealth() {
    const statusElem = document.getElementById('ai-service-status');
    try {
        const res = await fetch('http://localhost:8000/health');
        if (res.ok) {
            statusElem.textContent = 'FastAPI AI Microservice Connected (Gemini 2.5 Flash)';
            statusElem.style.color = 'var(--success)';
        }
    } catch (e) {
        statusElem.textContent = 'Python AI Service Starting / Standalone Mode';
        statusElem.style.color = 'var(--warning)';
    }
}
