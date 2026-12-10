from flask import Flask, request, jsonify, send_file
from gtts import gTTS
import io

app = Flask(__name__)

@app.route('/')
def home():
    return "Text to Speech API is running!"

@app.route('/speak', methods=['POST'])
def speak():
    data = request.json
    text = data.get('text', '')
    if not text:
        return jsonify({'error': 'No text provided'}), 400
    tts = gTTS(text=text, lang='en')
    mp3 = io.BytesIO()
    tts.write_to_fp(mp3)
    mp3.seek(0)
    return send_file(mp3, mimetype='audio/mpeg', as_attachment=False, download_name='speech.mp3')

if __name__ == '__main__':
    app.run(debug=True)
