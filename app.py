from flask import Flask, render_template, request, send_file
import pandas as pd
import os

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/process", methods=["POST"])
def process():
    file = request.files["file"]

    df = pd.read_csv(file)

    total_rows = len(df)

    clean_df = df.drop_duplicates()

    unique_rows = len(clean_df)

    duplicates_removed = total_rows - unique_rows

    quality_score = round((unique_rows / total_rows) * 100)

    clean_df.to_csv("clean_data.csv", index=False)

    return render_template(
    "index.html",
    total=total_rows,
    unique=unique_rows,
    removed=duplicates_removed,
    quality=quality_score,
    download=True
)

@app.route("/download")
def download():
    return send_file(
        "clean_data.csv",
        as_attachment=True
    )

if __name__ == "__main__":
    app.run(debug=True)