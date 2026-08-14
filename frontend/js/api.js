class ApiClient {
    static getAuthHeader() {
        const token = localStorage.getItem('edumind_jwt');
        return token ? { 'Authorization': `Bearer ${token}` } : {};
    }

    static async post(endpoint, body, useDirectPython = false) {
        const baseUrl = useDirectPython ? CONFIG.PYTHON_AI_URL : CONFIG.JAVA_BACKEND_URL;
        const url = `${baseUrl}${endpoint}`;

        try {
            const response = await fetch(url, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                    ...this.getAuthHeader()
                },
                body: JSON.stringify(body)
            });

            if (!response.ok) {
                const errText = await response.text();
                throw new Error(errText || `Server error: ${response.status}`);
            }

            return await response.json();
        } catch (error) {
            console.error(`API Error on ${url}:`, error);
            // Fallback for direct AI execution if Spring Boot is offline
            if (!useDirectPython) {
                console.warn("Attempting direct Python AI fallback...");
                return this.post(endpoint.replace('/ai-proxy', ''), body, true);
            }
            throw error;
        }
    }

    static async uploadFile(endpoint, formData) {
        const url = `${CONFIG.PYTHON_AI_URL}${endpoint}`;
        try {
            const response = await fetch(url, {
                method: 'POST',
                headers: {
                    ...this.getAuthHeader()
                },
                body: formData
            });

            if (!response.ok) {
                throw new Error(`Upload error: ${response.status}`);
            }
            return await response.json();
        } catch (error) {
            console.error(`Upload error on ${url}:`, error);
            throw error;
        }
    }

    static async get(endpoint) {
        const url = `${CONFIG.JAVA_BACKEND_URL}${endpoint}`;
        try {
            const response = await fetch(url, {
                headers: {
                    ...this.getAuthHeader()
                }
            });
            return await response.json();
        } catch (error) {
            console.error(`GET error on ${url}:`, error);
            return null;
        }
    }
}
