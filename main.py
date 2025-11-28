from flask import Flask, jsonify
import yfinance as yf
import pandas as pd
from requests_cache import CachedSession
from datetime import timedelta
import os

app = Flask(__name__)

# Cache (Render’da çok hızlı çalışır)
session = CachedSession('cache', expire_after=timedelta(hours=12))
session.headers.update({'User-Agent': 'Mozilla/5.0'})

@app.route('/')
def ana_sayfa():
    return '''
    <h1>Borsa Bot Çalışıyor! Penguenler özgür!</h1>
    <button onclick="fetch('/test').then(r=>r.text()).then(alert)">Test Et</button><br><br>
    <button onclick="fetch('/isiyat').then(r=>r.json()).then(d=>alert('ISYAT son fiyat: '+d.fiyat))">
    ISYAT.IS Çek</button>
    '''

@app.route('/test')
def test():
    return "Bot canlı! Render’da çalışıyor. ISYAT.IS testi için butona tıkla."

@app.route('/isiyat')
def isiyat():
    df = yf.download("ISYAT.IS", period="5d", interval="1h", session=session, progress=False)
    if df.empty:
        return jsonify({"hata": "veri yok"})
    son_fiyat = round(df['Close'].iloc[-1], 2)
    return jsonify({"hisse": "ISYAT.IS", "fiyat": son_fiyat, "zaman": str(df.index[-1])})

# Render port zorunluluğu
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
