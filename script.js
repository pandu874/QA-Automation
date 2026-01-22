// script.js

document.addEventListener('DOMContentLoaded', function() {
    const loginForm = document.getElementById('loginForm');
    const forgotForm = document.getElementById('forgotForm');

    if (loginForm) {
        loginForm.addEventListener('submit', function(e) {
            e.preventDefault();
            const username = document.getElementById('username').value.trim();
            const password = document.getElementById('password').value.trim();
            const errorMsg = document.getElementById('errorMsg');

            if (!username || !password) {
                errorMsg.textContent = 'Please fill in all fields';
                errorMsg.className = 'message';
                return;
            }

            // Simulate loading
            const btn = document.getElementById('loginBtn');
            btn.disabled = true;
            btn.textContent = 'Logging in...';

            fetch('/login', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/x-www-form-urlencoded',
                },
                body: new URLSearchParams({
                    username: username,
                    password: password
                })
            })
            .then(response => response.json())
            .then(data => {
                btn.disabled = false;
                btn.textContent = 'Login';
                if (data.success) {
                    errorMsg.textContent = data.message;
                    errorMsg.className = 'message success';
                } else {
                    errorMsg.textContent = data.message;
                    errorMsg.className = 'message';
                }
            })
            .catch(error => {
                btn.disabled = false;
                btn.textContent = 'Login';
                errorMsg.textContent = 'An error occurred';
                errorMsg.className = 'message';
            });
        });
    }

    if (forgotForm) {
        forgotForm.addEventListener('submit', function(e) {
            e.preventDefault();
            const email = document.getElementById('email').value.trim();
            const messageDiv = document.getElementById('message');

            if (!email) {
                messageDiv.textContent = 'Please enter a valid email';
                messageDiv.className = 'message';
                return;
            }

            const btn = document.getElementById('submitBtn');
            btn.disabled = true;
            btn.textContent = 'Submitting...';

            fetch('/reset_password', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/x-www-form-urlencoded',
                },
                body: new URLSearchParams({
                    email: email
                })
            })
            .then(response => response.json())
            .then(data => {
                btn.disabled = false;
                btn.textContent = 'Submit';
                messageDiv.textContent = data.message;
                if (data.success) {
                    messageDiv.className = 'message success';
                } else {
                    messageDiv.className = 'message';
                }
            })
            .catch(error => {
                btn.disabled = false;
                btn.textContent = 'Submit';
                messageDiv.textContent = 'An error occurred';
                messageDiv.className = 'message';
            });
        });
    }
});