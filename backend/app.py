from flask import Flask, jsonify
from db import get_connection

app = Flask(__name__)

@app.route("/users")
def get_users():
    conn = get_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()
    conn.close()

    return jsonify({
        "version": "v2",
        "users": users
    })

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)


