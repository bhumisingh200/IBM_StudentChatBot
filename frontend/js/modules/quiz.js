class QuizModule {
    constructor() {
        window.quizModule = this;
        this.btnGenerate = document.getElementById('btn-generate-quiz');
        this.topicInput = document.getElementById('quiz-topic');
        this.countInput = document.getElementById('quiz-count');
        this.diffInput = document.getElementById('quiz-diff');
        this.playerCard = document.getElementById('quiz-player');

        this.currentQuiz = null;
        this.userAnswers = {};

        this.init();
    }

    init() {
        if (this.btnGenerate) {
            this.btnGenerate.addEventListener('click', (e) => {
                if (e) e.preventDefault();
                this.handleGenerateQuiz();
            });
        }
    }

    async handleGenerateQuiz() {
        const topic = this.topicInput.value.trim();
        const count = parseInt(this.countInput.value) || 5;
        const diff = this.diffInput.value;

        if (!topic) return alert('Please enter a quiz topic.');

        this.playerCard.classList.remove('hidden');
        this.playerCard.innerHTML = '<h3>Generating AI Quiz on "' + topic + '"... ⏳</h3>';

        try {
            const res = await ApiClient.post('/ai-proxy/quiz/generate', {
                topic: topic,
                count: count,
                difficulty: diff
            });

            this.currentQuiz = res;
            this.renderQuizPlayer(res);
        } catch (err) {
            this.playerCard.innerHTML = `<p style="color: var(--danger);">⚠️ Quiz generation failed: ${err.message}</p>`;
        }
    }

    renderQuizPlayer(quiz) {
        this.userAnswers = {};
        const questions = quiz.questions || [];

        let html = `
            <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:20px;">
                <h2><i class="fa-solid fa-graduation-cap"></i> Quiz: ${quiz.topic}</h2>
                <span class="badge-priority medium">${quiz.difficulty} Level (${questions.length} Questions)</span>
            </div>
            <form id="quiz-form" onsubmit="event.preventDefault(); window.quizModule.submitQuiz();">
        `;

        questions.forEach((q, qIndex) => {
            html += `
                <div class="quiz-question-block">
                    <h4>Q${qIndex + 1}: ${q.question}</h4>
            `;

            q.options.forEach((opt, optIndex) => {
                html += `
                    <label class="quiz-option-label">
                        <input type="radio" name="q_${q.id}" value="${optIndex}" onchange="window.quizModule.selectAnswer('${q.id}', ${optIndex})">
                        <span>${opt}</span>
                    </label>
                `;
            });

            html += `</div>`;
        });

        html += `
                <button type="button" class="btn-primary btn-block" onclick="window.quizModule.submitQuiz(event)">
                    <i class="fa-solid fa-check-double"></i> Submit Quiz & Evaluate
                </button>
            </form>
        `;

        this.playerCard.innerHTML = html;
    }

    selectAnswer(qId, optIdx) {
        this.userAnswers[String(qId)] = optIdx;
    }

    async submitQuiz(e) {
        if (e) e.preventDefault();
        if (!this.currentQuiz) return;

        this.playerCard.innerHTML = '<h3>Evaluating your answers and calculating score... 📊</h3>';

        try {
            const evaluation = await ApiClient.post('/ai-proxy/quiz/evaluate', {
                quiz: this.currentQuiz,
                user_answers: this.userAnswers
            });

            this.renderResults(evaluation);
            
            // Save result to Spring Boot database
            try {
                const userId = AuthManager.getUserId();
                ApiClient.post('/quiz/save-result', {
                    userId: userId,
                    topic: evaluation.topic,
                    difficulty: this.currentQuiz.difficulty,
                    totalQuestions: evaluation.total_questions,
                    correctCount: evaluation.correct_count,
                    scorePercentage: evaluation.score_percentage
                });
            } catch (dbErr) {
                console.warn('DB result save warning:', dbErr);
            }
        } catch (err) {
            this.playerCard.innerHTML = `<p style="color: var(--danger);">⚠️ Quiz evaluation error: ${err.message}</p>`;
        }
    }

    renderResults(res) {
        let html = `
            <div style="text-align:center; padding:20px; background:#18223a; border-radius:14px; margin-bottom:20px;">
                <h2 style="font-size:32px; color:var(--success);">${res.score_percentage}% Score</h2>
                <p>You answered ${res.correct_count} out of ${res.total_questions} questions correctly.</p>
            </div>
            <h3>Detailed Answer Breakdown</h3>
        `;

        res.details.forEach((item, idx) => {
            const isCorrect = item.is_correct;
            html += `
                <div class="quiz-question-block" style="border-color:${isCorrect ? 'var(--success)' : 'var(--danger)'}">
                    <h4>Q${idx + 1}: ${item.question} ${isCorrect ? '✅' : '❌'}</h4>
                    <p style="margin-top:6px;"><strong>Explanation:</strong> ${item.explanation}</p>
                </div>
            `;
        });

        html += `<button type="button" class="btn-secondary btn-block" onclick="window.quizModule.handleGenerateQuiz()">Retake / Try Another Quiz</button>`;
        this.playerCard.innerHTML = html;
    }
}

let quizModule;
