from flask import Flask, render_template, request, jsonify

from orchestrator.router import QueryRouter

app = Flask(__name__)

print("Starting Healthcare AI Assistant...")

router = QueryRouter()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/chat", methods=["POST"])
def chat():

    data = request.get_json()

    question = data.get("message", "").strip()

    if question == "":
        return jsonify({
            "agent": "System",
            "answer": "Please enter a question."
        })

    try:

        response = router.ask(question)

        return jsonify(response)

    except Exception as e:

        return jsonify({

            "agent": "System",

            "answer": str(e)

        })


if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=8000,
        debug=True
    )