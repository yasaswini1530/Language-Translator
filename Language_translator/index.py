from flask import Flask, request, jsonify, send_file
from deep_translator import GoogleTranslator
from gtts import gTTS
#from pyngrok import ngrok
import os

app = Flask(__name__)

# Home route that renders the webpage
@app.route('/')
def home():
    return '''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        
        <title>Translation App</title>
        <style>body {
            background-color:lavender;
            font-family:times new roman;
            color: #333333; /* Dark gray text */
            text-align: center;
            margin: 0;
            padding: 0;
        }

        h1 {
            color: #4B0082; /* Indigo color for the header */
            margin-top: 20px;
        }

        .container {
            background-color: #ffffff;
            border-radius: 8px;
            box-shadow: 0px 4px 8px rgba(0, 0, 0, 0.1);
            width: 40%;
            margin: 40px auto;
            padding: 20px;
        }

        textarea {
            width: 50%;
            height: 100px;
            padding: 10px;
            margin-top: 20px;
            font-size: 16px;
            border: 1px solid #cccccc;
            border-radius: 4px;
            resize: none;
        }

        select {
            padding: 10px;
            font-size: 16px;
            margin: 10px;
        }

        button {
            background-color: #4B0082; /* Indigo */
            color: white;
            padding: 10px 20px;
            font-size: 16px;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            margin-top: 20px;
        }

        button:hover {
            background-color: #551A8B; /* Darker indigo on hover */
        }

        .result {
            margin-top: 20px;
            font-size: 18px;
            font-style: italic;
            color: #4B0082;
        }
</style>
    </head>
    <body>
        <h1 >Translation App</h1>
        <textarea id="source_text" placeholder="Enter text to translate..." rows="6" cols="60"></textarea><br>

        <label for="source_language">Source Language:</label>
        <select id="source_language">
            <option value="en">English</option>
            <option value="es">Spanish</option>
            <option value="fr">French</option>
            <option value="de">German</option>
             <option value="hi">Hindi</option>
             <option value="ar">Arabic</option>
             <option value="ja">Japanese</option>
             <option value="pt">Portuguese</option>
             <option value="ru">Russian</option>
             <option value="it">Italian</option>
             <option value="nl">Dutch</option>
             <option value="el">Greek</option>
             <option value="bn">Bengali</option>
             <option value="tr">Turkish</option>
             <option value="te">Telugu</option>
             <option value="th">Thai</option>
             <option value="ko">Korean</option>
             <option value="sw">Swahili</option>
             <option value="sv">Swedish</option>
             <option value="cs">Czech</option>
             <option value="hu">Hungarian</option>
            <option value="mr">Marathi</option>
            <option value="pa">Punjabi</option>
            <option value="ca">Catalan</option>
            <option value="kn">Kannada</option>
            <option value="da">Danish</option>
            <option value="fa">Persian</option>
            <!-- Add more language options here -->
        </select><br>

        <label for="target_language">Target Language:</label>
        <select id="target_language">
            <option value="fr">French</option>
            <option value="es">Spanish</option>
            <option value="de">German</option>
             <option value="hi">Hindi</option>
             <option value="ar">Arabic</option>
             <option value="ja">Japanese</option>
             <option value="pt">Portuguese</option>
             <option value="ru">Russian</option>
             <option value="it">Italian</option>
              <option value="nl">Dutch</option>
              <option value="el">Greek</option>
             <option value="bn">Bengali</option>
             <option value="tr">Turkish</option>
             <option value="te">Telugu</option>
             <option value="th">Thai</option>
             <option value="ko">Korean</option>
             <option value="sw">Swahili</option>
             <option value="sv">Swedish</option>
             <option value="cs">Czech</option>
             <option value="hu">Hungarian</option>
            <option value="mr">Marathi</option>
            <option value="pa">Punjabi</option>
            <option value="ca">Catalan</option>
            <option value="kn">Kannada</option>
            <option value="da">Danish</option>
            <option value="fa">Persian</option>
            <!-- Add more language options here -->
        </select><br>

        <button onclick="translateText()">Translate</button>
        <button onclick="listenTranslation()">Listen Translation</button><br>

        <div>
            <h3>Translated Text</h3>
            <p id="translated_text"></p>
        </div>

        <audio id="audio_player" controls hidden></audio>

        <script>
            async function translateText() {
                const text = document.getElementById('source_text').value;
                const sourceLang = document.getElementById('source_language').value;
                const targetLang = document.getElementById('target_language').value;

                const response = await fetch('/translate', {
                    method: 'POST',
                    headers: {
                        'Content-Type': 'application/json'
                    },
                    body: JSON.stringify({ text, source_lang: sourceLang, target_lang: targetLang })
                });

                const result = await response.json();
                document.getElementById('translated_text').innerText = result.translated_text;
            }

            async function listenTranslation() {
                const text = document.getElementById('translated_text').innerText;
                if (text) {
                    const response = await fetch('/tts', {
                        method: 'POST',
                        headers: {
                            'Content-Type': 'application/json'
                        },
                        body: JSON.stringify({ text })
                    });

                    const result = await response.json();
                    const audioPlayer = document.getElementById('audio_player');
                    audioPlayer.src = result.audio_url;
                    audioPlayer.hidden = false;
                    audioPlayer.play();
                }
            }
        </script>
    </body>
    </html>
    '''

# Route for translating text
@app.route('/translate', methods=['POST'])
def translate():
    data = request.json
    text = data['text']
    src_lang = data['source_lang']
    tgt_lang = data['target_lang']

    try:
        # Perform the translation
        translation = GoogleTranslator(source=src_lang, target=tgt_lang).translate(text)
        return jsonify({'translated_text': translation})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Route for text-to-speech
@app.route('/tts', methods=['POST'])
def tts():
    data = request.json
    text = data['text']
    try:
        # Perform text-to-speech
        tts = gTTS(text=text, lang="en")
        audio_file = "translation.mp3"
        tts.save(audio_file)
        return jsonify({'audio_url': '/audio'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Serve the audio file
@app.route('/audio')
def audio():
    return send_file("translation.mp3", mimetype='audio/mpeg', as_attachment=False)

# Step 3: Start ngrok and Flask app
if __name__ == '__main__':
    # Open a tunnel to the local Flask server with ngrok
    #public_url = ngrok.connect(5000)
    #print(f" * ngrok tunnel: {public_url}")

    # Run the Flask app
    app.run(port=5000)