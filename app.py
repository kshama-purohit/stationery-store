from flask import Flask, request, render_template, redirect, url_for
import mysql.connector

app = Flask(__name__)

dbinfo = {
    'host': 'localhost',
    'user': 'root',
    'password': 'xama2003',
    'database': 'abcaproject'
}

@app.route('/register', methods=['GET', 'POST'])
def register():
    message=''
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        email = request.form['email']

        conn = mysql.connector.connect(**dbinfo)
        cursor = conn.cursor()

        cursor.execute("SELECT username FROM users WHERE username=%s", (username,))
        existing_user = cursor.fetchone()

        if existing_user:
            conn.close()
            message = "Username already exists. Please choose a different username."
            return render_template("register.html" , msg=message)
        else:

            cursor.execute("INSERT INTO users (username, password, email) VALUES (%s, %s, %s)", (username, password, email))
            conn.commit()
            conn.close()
            return "Registration successful! You can now log in."

    return render_template("register.html")

if __name__ == "__main__":
    app.run()
    
