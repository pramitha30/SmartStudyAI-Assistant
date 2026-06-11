from flask import Flask, render_template, request, jsonify
from utils.pdf_reader import extract_text
from utils.embeddings import create_embeddings, search_text
from utils.quiz_generator import generate_quiz
from utils.summarizer import summarize_text
from utils.generator import generate_answer
from utils.history_manager import (
    initialize_db,
    save_chat,
    get_history
)

import os

app = Flask(__name__)

UPLOAD_FOLDER = "static/uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

stored_text = ""


@app.route("/")
def home():

    return render_template(
        "index.html"
    )


@app.route("/upload", methods=["POST"])
def upload():

    global stored_text

    file = request.files.get(
        "file"
    )

    if not file or file.filename == "":

        return jsonify({

            "message":

            "Please select a PDF first."

        })

    filepath = os.path.join(

        app.config[
            "UPLOAD_FOLDER"
        ],

        file.filename

    )

    file.save(
        filepath
    )

    with open(
        filepath,
        "rb"
    ) as f:

        text = extract_text(
            f
        )

    stored_text = text.strip()

    create_embeddings(
        stored_text
    )

    return jsonify({

        "message":

        "PDF uploaded successfully."

    })


@app.route("/ask", methods=["POST"])
def ask():

    global stored_text

    question = request.json.get(
        "question",
        ""
    ).strip()

    if question == "":

        return jsonify({

            "response":

            "Please type a question."

        })

    greetings = [

        "hi",
        "hello",
        "hey",
        "how are you"
    ]

    if question.lower() in greetings:

        return jsonify({

            "response":

            "Hey 👋 I'm SmartStudy AI. Ask me anything or upload notes."

        })

    if stored_text == "":

        return jsonify({

            "response":

            "Please upload notes first."

        })

    context = search_text(
        question
    )

    answer = generate_answer(

        context,

        question

    )

    save_chat(

        question,

        answer

    )

    return jsonify({

        "response":

        answer

    })


@app.route("/summary")
def summary():

    global stored_text

    if stored_text == "":

        return jsonify({

            "summary":

            "Please upload notes first."

        })

    result = summarize_text(
        stored_text
    )

    return jsonify({

        "summary":

        result

    })


@app.route("/quiz")
def quiz():

    global stored_text

    if stored_text == "":

        return jsonify({

            "quiz":

            "Please upload notes first."

        })

    result = generate_quiz(
        stored_text
    )

    return jsonify({

        "quiz":

        result

    })


@app.route("/history")
def history():

    chats = get_history()

    formatted = []

    for q, a in chats:

        formatted.append({

            "question": q,

            "answer": a

        })

    return jsonify(
        formatted
    )


if __name__ == "__main__":

    initialize_db()

    os.makedirs(
        UPLOAD_FOLDER,
        exist_ok=True
    )

    app.run(
        host="0.0.0.0",
        port=int(
            os.environ.get(
                "PORT",
                5000
            )
        )
    )