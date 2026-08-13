from flask import Flask, render_template, request
from transformers import pipeline

app = Flask(__name__)

# Load the pre-trained summarization model
summarizer = pipeline(
    "summarization",
    model="sshleifer/distilbart-cnn-12-6"
)


@app.route("/", methods=["GET", "POST"])
def index():

    summary = ""
    error = ""
    text = ""

    if request.method == "POST":

        text = request.form.get("text", "").strip()

        # Error handling
        if not text:
            error = "Please enter some text to summarize."

        elif len(text.split()) < 30:
            error = "Please enter at least 30 words."

        else:
            try:
                result = summarizer(
                    text,
                    max_length=130,
                    min_length=30,
                    do_sample=False
                )

                summary = result[0]["summary_text"]

            except Exception as e:
                error = "Something went wrong while generating the summary."
                print("Error:", e)

    return render_template(
        "index.html",
        summary=summary,
        error=error,
        text=text
    )


if __name__ == "__main__":
    app.run(debug=True)