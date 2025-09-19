from flask import Flask, render_template, jsonify
import requests


app = Flask(__name__)


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/api/air")
def air_quality():
    # Usando OpenAQ como ejemplo (ciudad: Guatemala City)
    url = "https://api.openaq.org/v2/latest?city=Guatemala%20City"
    data = requests.get(url).json()

    # Extraer valor de PM2.5 (puede variar según el dataset)
    pm25 = data["results"][0]["measurements"][0]["value"]

    # Determinar estado del semáforo
    estado = "verde"
    if pm25 > 35:
        estado = "rojo"
    elif pm25 > 12:
        estado = "amarillo"

    return jsonify({"pm25": pm25, "estado": estado})


if __name__ == "__main__":
    app.run(debug=True)
