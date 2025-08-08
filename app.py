import os
from flask import Flask, request, render_template
from dotenv import load_dotenv
import openai
import urllib.parse

# Load .env file
load_dotenv()

app = Flask(__name__)

# Ambil API Key dari .env
openai.api_key = os.getenv("OPENAI_API_KEY")
GOOGLE_MAPS_API_KEY = os.getenv("GOOGLE_MAPS_API_KEY")

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        # Ambil input dari form
        user_input = request.form["prompt"]

        # Kirim prompt ke LLM (misal OpenAI)
        response = openai.Completion.create(
            model="text-davinci-003",
            prompt=f"Berikan satu tempat atau lokasi dari: {user_input}",
            max_tokens=50,
        )

        # Ambil hasil teks dari response
        location_name = response["choices"][0]["text"].strip()

        # Encode teks untuk URL Google Maps
        query = urllib.parse.quote_plus(location_name)

        # Buat URL Maps embed & link navigasi
        embed_url = f"https://www.google.com/maps/embed/v1/search?key={GOOGLE_MAPS_API_KEY}&q={query}"
        maps_link = f"https://www.google.com/maps/search/?api=1&query={query}"

        return render_template("map.html", embed_url=embed_url, maps_link=maps_link, place=location_name)

    return render_template("map.html", embed_url=None)
