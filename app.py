
from flask import Flask, render_template, request, jsonify
from pathlib import Path

from trie import Trie
from heap_ranking import rank_suggestions
from user_history import UserHistory

app = Flask(__name__)

trie = Trie()
user_history = UserHistory()


# Load dataset
def load_dataset():
    dataset_path = Path(__file__).with_name(
        "words_dataset.txt"
    )

    with open(dataset_path, "r", encoding="utf-8") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            word, frequency = line.rsplit(",", 1)

            trie.insert(word.strip(), int(frequency.strip()))

    print("Dataset loaded successfully!")


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Search suggestions
@app.route("/suggest")
def suggest():
    prefix = request.args.get("prefix", "").strip()
    user_id = request.args.get("user_id", "guest")

    if not prefix:
        return jsonify([])

    matching_words = trie.search(prefix)

    recent_searches = user_history.get_history(user_id)

    ranked_words = []

    for word, frequency in matching_words:
        score = frequency

        if word in recent_searches:
            score += 500

        ranked_words.append((word, score))

    suggestions = rank_suggestions(ranked_words, 5)

    return jsonify([
        {
            "word": word,
            "score": score
        }
        for word, score in suggestions
    ])


# Record selected search
@app.route("/record", methods=["POST"])
def record_search():
    data = request.get_json()

    user_id = data.get("user_id", "guest")
    word = data.get("word", "").strip().lower()

    if not word:
        return jsonify({"message": "No word provided"}), 400

    user_history.add_search(user_id, word)

    return jsonify({
        "message": "Search recorded successfully"
    })


# Recent search history
@app.route("/history")
def get_history():
    user_id = request.args.get("user_id", "guest")

    return jsonify(user_history.get_history(user_id))


if __name__ == "__main__":
    load_dataset()

    app.run(debug=True)
