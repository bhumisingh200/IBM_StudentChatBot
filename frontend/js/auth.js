class AuthManager {
    constructor() {
        this.modal = document.getElementById('auth-modal');
        this.btnOpen = document.getElementById('btn-auth-modal');
        this.btnClose = document.getElementById('btn-close-modal');
        this.tabLogin = document.getElementById('tab-login');
        this.tabRegister = document.getElementById('tab-register');
        this.form = document.getElementById('form-auth');
        this.registerFields = document.getElementById('register-fields');
        this.btnSubmit = document.getElementById('btn-auth-submit');
        
        this.isRegisterMode = false;
        this.initEvents();
        this.checkExistingUser();
    }

    initEvents() {
        if (this.btnOpen) this.btnOpen.addEventListener('click', () => this.openModal());
        if (this.btnClose) this.btnClose.addEventListener('click', () => this.closeModal());
        
        if (this.tabLogin) {
            this.tabLogin.addEventListener('click', (e) => {
                e.preventDefault();
                this.setMode(false);
            });
        }
        if (this.tabRegister) {
            this.tabRegister.addEventListener('click', (e) => {
                e.preventDefault();
                this.setMode(true);
            });
        }

        if (this.form) {
            this.form.addEventListener('submit', (e) => this.handleSubmit(e));
        }
    }

    setMode(isRegister) {
        this.isRegisterMode = isRegister;
        if (isRegister) {
            this.tabRegister.classList.add('active');
            this.tabLogin.classList.remove('active');
            this.registerFields.classList.remove('hidden');
            this.btnSubmit.textContent = 'Create EduMind Account';
        } else {
            this.tabLogin.classList.add('active');
            this.tabRegister.classList.remove('active');
            this.registerFields.classList.add('hidden');
            this.btnSubmit.textContent = 'Login to EduMind';
        }
    }

    openModal() { this.modal.classList.remove('hidden'); }
    closeModal() { this.modal.classList.add('hidden'); }

    async handleSubmit(e) {
        e.preventDefault();
        const email = document.getElementById('auth-email').value;
        const password = document.getElementById('auth-password').value;

        try {
            let res;
            if (this.isRegisterMode) {
                const fullName = document.getElementById('auth-name').value;
                const rollNumber = document.getElementById('auth-roll').value;
                const department = document.getElementById('auth-dept').value;
                
                res = await ApiClient.post('/auth/register', { email, password, fullName, rollNumber, department });
            } else {
                res = await ApiClient.post('/auth/login', { email, password });
            }

            if (res && res.token) {
                localStorage.setItem('edumind_jwt', res.token);
                localStorage.setItem('edumind_user', JSON.stringify(res));
                this.updateUserUI(res);
                this.closeModal();
                alert(`Welcome ${res.fullName || 'Student'}! Logged in successfully.`);
            }
        } catch (err) {
            alert('Authentication failed: ' + err.message);
        }
    }

    checkExistingUser() {
        const stored = localStorage.getItem('edumind_user');
        if (stored) {
            try {
                const user = JSON.parse(stored);
                this.updateUserUI(user);
            } catch (e) {}
        }
    }

    updateUserUI(user) {
        document.getElementById('user-display-name').textContent = user.fullName || 'Student';
        document.getElementById('user-display-email').textContent = user.email || 'student@edumind.edu';
        document.getElementById('user-avatar').textContent = (user.fullName || 'S')[0].toUpperCase();
    }

    static getUserId() {
        const stored = localStorage.getItem('edumind_user');
        if (stored) {
            try { return JSON.parse(stored).userId || 1; } catch (e) {}
        }
        return 1;
    }
}
