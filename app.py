from flask import Flask, render_template, Response, jsonify
import cv2
from detector import FireDetector
import time

app = Flask(__name__)
detector = FireDetector()

@app.route('/')
def index():
    """Main dashboard page."""
    return render_template('index.html')

def gen_frames():
    """Video streaming generator function."""
    while True:
        frame, is_fire = detector.get_frame()
        if frame is None:
            break
        
        # Encode the frame into JPEG format
        ret, buffer = cv2.imencode('.jpg', frame)
        frame_bytes = buffer.tobytes()
        
        # Yield the current frame in the multipart stream
        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame_bytes + b'\r\n')

@app.route('/video_feed')
def video_feed():
    """Route for the video feed."""
    return Response(gen_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

@app.route('/status')
def status():
    """API for detection status and pixel counts."""
    return jsonify(detector.get_status())

if __name__ == '__main__':
    # Initialize detector and start Flask
    try:
        app.run(host='0.0.0.0', port=5000, debug=False)
    finally:
        detector.release()
