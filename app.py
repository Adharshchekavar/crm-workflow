
from flask import Flask
from database.db import init_db
from routes.workflow_routes import workflow_bp


app = Flask(__name__)

app.register_blueprint(workflow_bp, url_prefix="/api")

init_db()

if __name__ == "__main__":
    print("URL: http://127.0.0.1:5000")
    print()
    print("Available endpoints:")
    print("  POST  http://127.0.0.1:5000/api/cases")
    print("  GET   http://127.0.0.1:5000/api/metrics/stages")
    print("  GET   http://127.0.0.1:5000/api/metrics/bottlenecks")
    print("  GET   http://127.0.0.1:5000/api/metrics/summary")

    app.run(debug=True)