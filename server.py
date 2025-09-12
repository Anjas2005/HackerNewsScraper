from flask import Flask
import threading
import Scraper  # import your script

app = Flask(__name__)

# Run scraper in background thread
threading.Thread(target=Scraper.main, daemon=True).start()

@app.route('/')
def home():
    return "✅ Scraper is running every 1 minute!" and "Click Here to run https://hackerblogfrontend.onrender.com/"
