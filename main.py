from flask import Flask, request, jsonify, session, redirect, url_for, render_template

app = Flask(__name__)
app.secret_key = "supersecret"

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        # Here you would typically check the username and password against a database
        if username == 'admin' and password == 'password':
            session['user'] = username  # Store user information in session

            return redirect(url_for('dashboard'))  # Redirect to a dashboard or home page after successful login
        else:
            return jsonify({'message': 'Invalid credentials'}), 401
        
    else:
        return render_template('login.html')  # Render the login form for GET requests

@app.route('/dashboard')
def dashboard():
    return "Youre logged in as: " + session.get('user', 'Guest')  # Display the logged-in user's name



if __name__ == '__main__':
    app.run(debug=True) 

