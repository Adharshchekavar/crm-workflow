from flask import Flask
from database.db import init_db
from routes.workflow_routes import workflow_bp

app = Flask(__name__)
app.register_blueprint(workflow_bp, url_prefix="/api")
init_db()

if __name__ == "__main__":
    print("http://127.0.0.1:5000")
    app.run(debug=True)