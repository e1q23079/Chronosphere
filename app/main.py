from flask import Flask, Response,render_template
import threading
from world_engine.Chronosphere import Chronosphere
import time
import json


app = Flask(__name__, static_folder='static')

frame = None
lock = threading.Lock()

chronosphere = Chronosphere(width=850, height=480)
with open('app/setting/config.json', 'r') as f:
    config = json.load(f)
chronosphere.set_date_time(**config)

# フレーム生成
def create_frame():
    global frame
    while True:
        new_frame = chronosphere.get_frame()
        with lock:
            frame = new_frame

thread = threading.Thread(target=create_frame, daemon=True)
thread.start()

# 画像ストリーミング用のジェネレーター関数
def stream_img():
    while True:
        with lock:
            new_frame = frame     
        if new_frame is None:
            time.sleep(0.1)
            continue
        yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + new_frame + b'\r\n')
        time.sleep(0.1)  

# トップページ
@app.route('/')
def index():
    return render_template('index.html')

# 画像ストリーミングエンドポイント
@app.route('/stream')
def stream():
    return Response(stream_img(), mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == '__main__':
    app.run(debug=True)
