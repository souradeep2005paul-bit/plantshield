import os
from datetime import datetime

from flask import Flask, render_template, request, url_for, send_from_directory
from werkzeug.utils import secure_filename

from analysis import extract_visual_symptoms, get_plant_info
from config import UPLOAD_FOLDER
from db import get_db


def register(app: Flask) -> None:
    @app.route("/")
    def index():
        return render_template("index.html")

    @app.route("/uploads/<fn>")
    def uploaded(fn):
        return send_from_directory(UPLOAD_FOLDER, fn)

    @app.route("/analyze", methods=["POST"])
    def analyze():
        file = request.files.get("photo")
        plant = request.form.get("plant_type")
        image_url = None
        detected = []
        probable = None
        treatments = []
        confidence = 0

        if file and file.filename != "":
            fname = datetime.now().strftime("%Y%m%d%H%M%S_") + secure_filename(file.filename or "")
            path = os.path.join(UPLOAD_FOLDER, fname)
            file.save(path)
            image_url = url_for("uploaded", fn=fname)
            detected = extract_visual_symptoms(path)

            conn = get_db()
            issues = conn.execute("SELECT * FROM issues").fetchall()
            results = []
            for row in issues:
                symp = [
                    r["text"]
                    for r in conn.execute(
                        "SELECT text FROM symptoms WHERE issue_id=?",
                        (row["id"],),
                    )
                ]
                score = sum(1 for s in symp if s in detected) / max(len(symp), 1)
                results.append((row["id"], row["name"], row["description"], score))

            results.sort(key=lambda x: x[3], reverse=True)
            probable = results[0] if results and results[0][3] > 0 else None
            if probable:
                treatments = [
                    r["step"]
                    for r in conn.execute(
                        "SELECT step FROM treatments WHERE issue_id=?",
                        (probable[0],),
                    )
                ]
                confidence = int(probable[3] * 100)
            conn.close()

        plant_info = get_plant_info(plant)
        return render_template(
            "result.html",
            image_url=image_url,
            probable=probable,
            treatments=treatments,
            confidence=confidence,
            plant_info=plant_info,
        )
