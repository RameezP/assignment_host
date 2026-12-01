
from flask import Flask, request, Response
from pathlib import Path

app = Flask(__name__)

ASSIGNMENT_FOLDER = Path("assignments")

@app.route("/")
def get_assignment():
    number = request.args.get("assign", type=int)

    if number is None:
        return "Use ?assign=1 to get an assignment", 400

    if number < 1 or number > 10:
        return "Invalid assignment number. Choose 1 to 10.", 404

    file_path = ASSIGNMENT_FOLDER / f"{number}.txt"

    if not file_path.exists():
        return "Assignment not uploaded yet.", 404

    content = file_path.read_text(encoding="utf-8")

    return Response(content, content_type="text/plain; charset=utf-8")

if __name__ == "__main__":
    app.run(debug=True)
