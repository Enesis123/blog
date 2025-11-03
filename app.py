from flask import Flask, render_template, send_from_directory
import os

app = Flask(__name__)
VIDEO_DIR = os.environ.get('VIDEO_DIR', '/videos') # Default directory, can be changed

@app.route('/')
def index():
    videos = [f for f in os.listdir(VIDEO_DIR) if f.endswith(('.mp4', '.avi', '.mkv'))]
    return render_template('index.html', videos=videos)

@app.route('/video/<path:filename>')
def video(filename):
    return render_template('player.html', filename=filename)

@app.route('/video_data/<path:filename>')
def video_data(filename):
    return send_from_directory(VIDEO_DIR, filename)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001)
