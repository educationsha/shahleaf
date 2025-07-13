# Shahul Hameed C SITER Academy Norway Internship  
## Microsoft Azure Cloud Developer – Plant Leaf Disease Detection System  

### Institutional Support  
**Department of CSE – Cyber Security**  
**School of Computing (SoC)**  
**Vel Tech Rangarajan Dr. Sagunthala R&D Institute of Science and Technology**  
**Chennai, Tamil Nadu, India**

---

## Project Overview

This project is part of the **SITER Academy Norway Internship** and demonstrates a **cloud-deployed AI application** for detecting plant leaf diseases using **Microsoft Azure services** such as Azure Container Registry (ACR), Azure Container Apps, Azure Functions, and Azure Web Apps.

The AI model classifies uploaded plant leaf images and visually highlights diseased regions using bounding boxes. The detection results are appended to a `.csv` file along with bounding box thumbnails, which are then rendered into a browser-friendly HTML results page.

---

## Features

- Upload plant leaf images via browser or camera.
- Run predictions using a YOLOv5-based custom-trained AI model.
- Detect plant disease with bounding boxes.
- Generate and display thumbnails for each detected disease.
- Save all results (filename, class, confidence, time, thumbnail) to a CSV log.
- View real-time results in a web-based dashboard (HTML).
- Fully Dockerized and deployable on Microsoft Azure.

---

## Supported Plant Disease Classes

The model supports detection and classification for **38 different plant disease conditions**:
['Tomato___Late_blight', 'Tomato___healthy', 'Grape___healthy', 'Orange___Haunglongbing_(Citrus_greening)', 'Soybean___healthy', 'Squash___Powdery_mildew', 'Potato___healthy', 'Corn_(maize)__Northern_Leaf_Blight', 'Tomato___Early_blight', 'Tomato___Septoria_leaf_spot', 'Corn(maize)__Cercospora_leaf_spot Gray_leaf_spot', 'Strawberry___Leaf_scorch', 'Peach___healthy', 'Apple___Apple_scab', 'Tomato___Tomato_Yellow_Leaf_Curl_Virus', 'Tomato___Bacterial_spot', 'Apple___Black_rot', 'Blueberry___healthy', 'Cherry(including_sour)__Powdery_mildew', 'Peach___Bacterial_spot', 'Apple___Cedar_apple_rust', 'Tomato___Target_Spot', 'Pepper,bell___healthy', 'Grape___Leaf_blight(Isariopsis_Leaf_Spot)', 'Potato___Late_blight', 'Tomato___Tomato_mosaic_virus', 'Strawberry___healthy', 'Apple___healthy', 'Grape___Black_rot', 'Potato___Early_blight', 'Cherry(including_sour)__healthy', 'Corn(maize)_Common_rust', 'Grape___Esca(Black_Measles)', 'Raspberry___healthy', 'Tomato___Leaf_Mold', 'Tomato___Spider_mites Two-spotted_spider_mite', 'Pepper,bell___Bacterial_spot', 'Corn(maize)___healthy']

>  **Total classes supported**: 38

---

## Project Structure plant-leaf-disease-detector/ ├── app.py       
# Flask-based Web App ├── requirements.txt   
# Python dependencies ├── Dockerfile        
# Docker container definition ├── results.csv     
# Appended results (auto-generated) ├── model/ │   └── leaf_model.pt       
# Pretrained YOLOv5 model ├── uploads/                
# Uploaded leaf images ├── thumbnails/             
# Bounding box thumbnails ├── templates/ │   ├── index.html         
# Upload UI │   └── results.html       
# Result dashboard
---

## Technologies Used

- **Microsoft Azure**: Container Registry, Container Apps, Functions
- **YOLOv5**: For real-time object detection
- **Flask**: Lightweight web server
- **OpenCV**: Image preprocessing
- **Base64 Thumbnails**: For efficient browser rendering
- **CSV Logging**: For tracking detection history

---

## How It Works

1. User uploads a plant leaf image via the web UI.
2. The Flask backend invokes the AI model and generates predictions.
3. Bounding boxes are cropped and saved as thumbnails.
4. Predictions are logged to a CSV file.
5. `/results` route renders all logged results in HTML.

---

## Docker Deployment

```bash
docker build -t leaf-disease-detector .
docker run -p 5000:5000 leaf-disease-detector
Shahul Hameed, C.
SITER Academy | AI Cloud Developer | Microsoft Azure | Vel Tech University, Chennai
