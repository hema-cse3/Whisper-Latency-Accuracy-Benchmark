from flask import Flask, render_template, request
import whisper
import time
import os
from jiwer import wer


app = Flask(__name__)


# Whisper models
models = {

    "Tiny": "tiny",

    "Base": "base",

    "Small": "small"

}


UPLOAD_FOLDER = "uploads"

app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER


if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)



@app.route("/")
def home():

    return render_template("index.html")



@app.route("/upload", methods=["POST"])
def upload():


    audio = request.files["audio"]


    file_path = os.path.join(
        UPLOAD_FOLDER,
        audio.filename
    )


    audio.save(file_path)



    correct_text = request.form["correct"]



    results = []



    for name, model_name in models.items():


        # Load model
        model = whisper.load_model(model_name)



        start = time.time()



        # Speech to text
        output = model.transcribe(file_path)



        end = time.time()



        # Whisper generated text
        generated_text = output["text"]



        # Accuracy calculation
        error = wer(
            correct_text,
            generated_text
        )



        results.append({

            "model": name,

            "text": generated_text,

            "time": round(end-start,2),

            "wer": round(error,2)

        })



    return render_template(

        "index.html",

        results=results

    )




if __name__ == "__main__":


    app.run(debug=False)