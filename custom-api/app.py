from flask import Flask, jsonify, request
import os
import datetime
import psycopg2

app = Flask(__name__)


def get_conn():
    return psycopg2.connect(
        host=os.getenv("DB_HOST", "app-db"),
        dbname=os.getenv("DB_NAME", "postgres"),
        user=os.getenv("DB_USER", "postgres"),
        password=os.getenv("DB_PASSWORD", ""),
    )


def init_db():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS api_items (
            id SERIAL PRIMARY KEY,
            title TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    """)
    conn.commit()
    cur.close()
    conn.close()


@app.route("/")
@app.route("/api")
@app.route("/api/")
def status():
    db_ok = False
    try:
        init_db()
        conn = get_conn()
        cur = conn.cursor()
        cur.execute("SELECT COUNT(*) FROM api_items;")
        count = cur.fetchone()[0]
        cur.close()
        conn.close()
        db_ok = True
    except Exception as e:
        count = None
        db_error = str(e)

    payload = {
        "service": "custom-devops-api",
        "status": "healthy",
        "version": os.getenv("APP_VERSION", "1.0.0"),
        "database_connected": db_ok,
        "items_count": count,
        "timestamp": datetime.datetime.utcnow().isoformat() + "Z",
    }
    if not db_ok:
        payload["database_error"] = db_error
    return jsonify(payload), 200


@app.route("/items", methods=["GET", "POST"])
@app.route("/api/items", methods=["GET", "POST"])
def items():
    init_db()
    conn = get_conn()
    cur = conn.cursor()

    if request.method == "POST":
        data = request.get_json(silent=True) or {}
        title = (data.get("title") or "").strip()
        if not title:
            cur.close()
            conn.close()
            return jsonify({"error": "title is required"}), 400
        cur.execute(
            "INSERT INTO api_items (title) VALUES (%s) RETURNING id, title, created_at;",
            (title,),
        )
        row = cur.fetchone()
        conn.commit()
        cur.close()
        conn.close()
        return jsonify({
            "id": row[0],
            "title": row[1],
            "created_at": row[2].isoformat(),
        }), 201

    cur.execute("SELECT id, title, created_at FROM api_items ORDER BY id DESC;")
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return jsonify([
        {"id": r[0], "title": r[1], "created_at": r[2].isoformat()}
        for r in rows
    ])


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
