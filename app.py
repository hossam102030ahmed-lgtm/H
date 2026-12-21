import os, subprocess, glob
from flask import Flask, request, send_file, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

@app.route('/')
def home():
    return "الخادم الخلفي يعمل بنجاح ✅"

@app.route('/ping')
def ping():
    return jsonify({"status": "awake"})

@app.route('/download', methods=['POST'])
def download():
    url = request.form.get('url')
    q = request.form.get('quality', 'best')
    for f in glob.glob("/tmp/vid*"): os.remove(f)
    fmt = "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best" if q == "best" else f"bestvideo[height<={q}][ext=mp4]+bestaudio[ext=m4a]/best[height<={q}][ext=mp4]/best"
    subprocess.run(["yt-dlp", "-f", fmt, "-o", "/tmp/vid.%(ext)s", url], check=True)
    files = glob.glob("/tmp/vid.*")
    if files:
        return send_file(files[0], as_attachment=True)
    return "فشل التحميل", 400

if __name__ == '__main__':
    port = int(os.environ.get("PORT", 10000))
    app.run(host='0.0.0.0', port=port)
