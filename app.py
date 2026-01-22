from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route('/')
def login():
    return render_template('login.html')

@app.route('/forgot_password')
def forgot_password():
    return render_template('forgot_password.html')

@app.route('/login', methods=['POST'])
def do_login():
    username = request.form.get('username')
    password = request.form.get('password')
    if not username or not password:
        return jsonify({'success': False, 'message': 'Please fill in all fields'})
    if username == 'admin' and password == 'admin123':
        return jsonify({'success': True, 'message': 'Login successful'})
    else:
        return jsonify({'success': False, 'message': 'Invalid username or password'})

@app.route('/reset_password', methods=['POST'])
def reset_password():
    email = request.form.get('email')
    if not email:
        return jsonify({'success': False, 'message': 'Please enter a valid email'})
    # Simulate email validation (simple check for @)
    if '@' not in email:
        return jsonify({'success': False, 'message': 'Invalid email format'})
    return jsonify({'success': True, 'message': 'Password reset link sent to registered email'})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)