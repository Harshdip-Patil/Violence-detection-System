from flask import Flask, render_template, request, redirect, url_for
import os
import cv2
import numpy as np
from tensorflow.keras.models import load_model

# Initialize the Flask app
app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'static/uploads'

# Load the trained violence detection model
model = load_model('violence_detection_model.h5')

# Function to preprocess video
def preprocess_video(video_path, img_size=(128, 128)):
    cap = cv2.VideoCapture(video_path)
    frames = []
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break
        frame = cv2.resize(frame, img_size)
        frame = frame.astype('float32') / 255.0
        frames.append(frame)
    cap.release()
    return np.array(frames)

# Route for home page
@app.route('/')
def home():
    return render_template('index.html')

# Route for handling video upload and processing
@app.route('/upload', methods=['POST'])
def upload_video():
    if 'video' not in request.files:
        return redirect(request.url)
    
    video = request.files['video']
    if video.filename == '':
        return redirect(request.url)
    
    if video:
        video_path = os.path.join(app.config['UPLOAD_FOLDER'], video.filename)
        video.save(video_path)
        
        # Preprocess the video
        preprocessed_frames = preprocess_video(video_path)
        
        # Make predictions
        predictions = model.predict(preprocessed_frames)
        violence_threshold = 0.2
        violence_predictions = predictions > violence_threshold
        violent_frames = np.sum(violence_predictions)
        total_frames = len(violence_predictions)
        violence_percentage = (violent_frames / total_frames) * 100
        
        # Classification result
        result = "Violent" if violence_percentage > 50 else "Non-violent"

        if result == "Violent":
            color = "text-danger"
        else:
            color = "text-success"
        
        return render_template('index.html', result=result, percentage=violence_percentage , src=video_path, color=color)
    
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)
