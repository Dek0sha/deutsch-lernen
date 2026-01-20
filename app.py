from flask import Flask, render_template, request
import random

app = Flask(__name__)

# -------------------
# Читання файлу зі словами
# -------------------
def load_words():
    words = []
    with open("words.txt", "r", encoding="utf-8") as file:
        for line in file:
            if "-" in line:
                de, ua = line.strip().split(" - ")
                words.append({"de": de.strip(), "ua": ua.strip()})
    return words

# -------------------
# Головна сторінка
# -------------------
@app.route("/", methods=["GET", "POST"])
def index():
    words = load_words()
    lang = request.args.get("lang", "de")  # мова сайту за замовчуванням

    feedback = ""
    user_input = ""

    if request.method == "POST":
        user_input = request.form.get("answer", "")
        word_de = request.form.get("word_de", "")

        # знаходимо слово
        word = next((w for w in words if w["de"] == word_de), None)

        if word is None:
            feedback = "❌ Щось пішло не так… слово не знайдено."
        else:
            correct = word["ua"] if lang == "de" else word["de"]
            if user_input.strip().lower() == correct.lower():
                feedback = "✅ Правильно!"
            else:
                feedback = f"❌ Неправильно. Правильна відповідь: {correct}"
    else:
        # GET — нове випадкове слово
        word = random.choice(words)
        feedback = ""
        user_input = ""

    return render_template("index.html",
                           word=word,
                           feedback=feedback,
                           user_input=user_input,
                           lang=lang)

# -------------------
# Запуск сервера
# -------------------
if __name__ == "__main__":
    app.run(debug=True)
