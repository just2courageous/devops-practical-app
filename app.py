from flask import Flask
import os
import psycopg2

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello from the DevOps practical app!\n"

@app.route("/db")
def db_check():
    try:
        conn = psycopg2.connect(
            host=os.environ.get("DB_HOST", "db"),
            database=os.environ.get("DB_NAME", "appdb"),
            user=os.environ.get("DB_USER", "postgres"),
            password=os.environ.get("DB_PASS", "postgres")
        )
        conn.close()
        return "Database connection OK\n"
    except Exception as e:
        return f"Database connection failed: {e}\n", 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
