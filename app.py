import os
import cv2
import csv
import base64
import datetime
import numpy as np
from flask import Flask, request, render_template, redirect
from werkzeug.utils import secure_filename
import torch

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
THUMB_FOLDER = 'thumbnails'
RESULT_FILE = 'results.csv'
MODEL_PATH = 'model/leaf_model.pt'

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(THUMB_FOLDER, exist_ok=True)

# Load model (YOLOv5 or any PyTorch model)
model = torch.hub.load('ultralytics/yolov5', 'custom', path=MODEL_PATH)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_image():
    image = request.files['image']
    filename = secure_filename(image.filename)
    img_path = os.path.join(UPLOAD_FOLDER, filename)
    image.save(img_path)

    # Prediction
    results = model(img_path)
    predictions = results.pandas().xyxy[0]  # Bounding boxes in dataframe

    img = cv2.imread(img_path)
    timestamp = datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    with open(RESULT_FILE, 'a', newline='') as csvfile:
        writer = csv.writer(csvfile)
        for _, row in predictions.iterrows():
            x1, y1, x2, y2 = map(int, [row['xmin'], row['ymin'], row['xmax'], row['ymax']])
            label = row['name']
            conf = round(row['confidence'], 2)

            # Create thumbnail from bounding box
            cropped = img[y1:y2, x1:x2]
            thumb_file = f"{label}_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S%f')}.jpg"
            thumb_path = os.path.join(THUMB_FOLDER, thumb_file)
            cv2.imwrite(thumb_path, cropped)

            # Convert to base64 for HTML
            with open(thumb_path, 'rb') as f:
                thumb_b64 = base64.b64encode(f.read()).decode()

            writer.writerow([filename, label, conf, timestamp, thumb_b64])

    return redirect('/results')

@app.route('/results')
def view_results():
    rows = []
    if os.path.exists(RESULT_FILE):
        with open(RESULT_FILE, newline='') as csvfile:
            reader = csv.reader(csvfile)
            for row in reader:
                rows.append(row)
    return render_template('results.html', rows=rows)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
