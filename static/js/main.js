// Mobile navigation toggle
document.addEventListener('DOMContentLoaded', function () {
    const mobileToggle = document.getElementById('mobileToggle');
    const navLinks = document.getElementById('navLinks');

    if (mobileToggle) {
        mobileToggle.addEventListener('click', function () {
            navLinks.classList.toggle('active');
        });
    }

    // Update auth link based on session
    updateAuthLink();
});

// Check if user is logged in
function isLoggedIn() {
    return sessionStorage.getItem('user') !== null;
}

// Get current user
function getCurrentUser() {
    const userStr = sessionStorage.getItem('user');
    return userStr ? JSON.parse(userStr) : null;
}

// Update auth link
function updateAuthLink() {
    const authLink = document.getElementById('authLink');
    if (authLink) {
        if (isLoggedIn()) {
            const user = getCurrentUser();
            authLink.textContent = user ? user.name : 'Perfil';
            authLink.href = '#';
            authLink.addEventListener('click', function (e) {
                e.preventDefault();
                logout();
            });
        } else {
            authLink.textContent = 'Entrar';
            authLink.href = '/auth';
        }
    }
}

// Logout function
async function logout() {
    try {
        const response = await fetch('/api/auth/logout', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            }
        });

        if (response.ok) {
            sessionStorage.removeItem('user');
            window.location.href = '/';
        }
    } catch (error) {
        console.error('Logout error:', error);
    }
}

// Show alert message
function showAlert(message, type = 'info') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type}`;
    alertDiv.textContent = message;

    // Find a container to insert the alert
    const container = document.querySelector('main .container') || document.querySelector('main');
    if (container) {
        container.insertBefore(alertDiv, container.firstChild);

        // Auto-remove after 5 seconds
        setTimeout(() => {
            alertDiv.remove();
        }, 5000);
    }
}

// API helper function
async function apiRequest(url, options = {}) {
    try {
        const response = await fetch(url, {
            ...options,
            headers: {
                'Content-Type': 'application/json',
                ...options.headers
            }
        });

        const data = await response.json();

        return {
            ok: response.ok,
            status: response.status,
            data: data
        };
    } catch (error) {
        console.error('API request error:', error);
        return {
            ok: false,
            status: 500,
            data: { message: 'Network error' }
        };
    }
}
