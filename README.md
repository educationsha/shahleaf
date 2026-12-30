# Cloud-Deployed Plant Disease Detection with YOLOv5 and Microsoft Azure

**A web-based AI system for plant-leaf disease detection using YOLOv5, Flask, Docker, and Microsoft Azure cloud services.**

This repository demonstrates an end-to-end **computer vision + cloud deployment** workflow: image acquisition, deep-learning inference, bounding-box visualization, result logging, containerization, and Azure deployment.

## Research / Engineering Focus

The project demonstrates how a custom-trained object-detection model can be integrated into a deployable web application rather than remaining only as a notebook-based experiment.

### Core pipeline

```text
Plant Leaf Image
       │
       ▼
Web Upload / Camera Input
       │
       ▼
yolov5 Inference
       │
       ▼
Disease Detection + Bounding Boxes
       │
       ├── Confidence
       ├── Class
       └── Bounding-box Thumbnail
       │
       ▼
CSV Result Logging
       │
       ▼
HTML Results Dashboard
       │
       ▼
Docker Container
       │
       ▼
Microsoft Azure
```

## Supported Disease Classes

The current model supports **38 plant-health/disease classes**, including examples such as:

- Tomato — Late blight
- Tomato — Early blight
- Tomato — Septoria leaf spot
- Tomato — Bacterial spot
- Tomato — Yellow Leaf Curl Virus
- Potato — Early/Late blight
- Apple — Apple scab / Black rot / Cedar apple rust
- Grape — Black rot / Esca / Leaf blight
- Corn — Northern Leaf Blight / Common Rust / Cercospora leaf spot
- Strawberry — Leaf scorch
- Peach — Bacterial spot
- Pepper — Bacterial spot
- Multiple healthy-plant classes

The exact class list is maintained in the model/dataset configuration used by the project.

## Technology Stack

### AI / Computer Vision

- **YOLOv5** — object detection
- **OpenCV** — image processing
- **PyTorch** — model inference

### Application

- **Python**
- **Flask**
- HTML/CSS templates
- CSV-based result logging
- Bounding-box thumbnail generation

### Cloud / DevOps

- **Microsoft Azure Container Registry (ACR)**
- **Azure Container Apps**
- **Azure Functions**
- **Azure Web Apps**
- **Docker**

## Project Structure

```text
plant-leaf-disease-detector/
├── app.py
├── requirements.txt
├── Dockerfile
├── results.csv
├── model/
│   └── leaf_model.pt
├── uploads/
├── thumbnails/
└── templates/
    ├── index.html
    └── results.html
```

> Model weights, uploaded images, generated thumbnails, and result logs may contain large or generated files. Check the repository contents and `.gitignore` configuration before committing new production data.

## Local Execution

### 1. Clone the repository

```bash
git clone https://github.com/educationsha/shahleaf.git
cd shahleaf
```

### 2. Install dependencies

```bash
python -m venv .venv

# Linux/macOS
source .venv/bin/activate

# Windows
# .venv\Scripts\activate

pip install -r requirements.txt
```

### 3. Run the Flask application

```bash
python app.py
```

Then open the local application at the address printed by Flask.

## Docker Deployment

Build the container:

```bash
docker build -t plant-leaf-disease-detector .
```

Run locally:

```bash
docker run --rm -p 5000:5000 plant-leaf-disease-detector
```

The same containerization pattern can be adapted for deployment through Azure Container Registry and Azure Container Apps.

## Azure Deployment Architecture

```text
Developer
   │
   ▼
GitHub Repository
   │
   ▼
Docker Build
   │
   ▼
Azure Container Registry
   │
   ▼
Azure Container Apps
   │
   ▼
Flask + YOLOv5 Inference API
   │
   ▼
Web Client / Image Upload
```

Azure Functions and Azure Web Apps were also explored as part of the project deployment environment.

## Detection Output

For each processed image, the application can produce:

- Predicted disease/health class
- Confidence score
- Bounding-box coordinates
- Cropped detection thumbnail
- Image filename
- Processing timestamp
- CSV result record

## Engineering Considerations

This project is an **applied AI prototype and deployment demonstration**, not a clinical/agricultural certification system. Model performance depends on the training dataset, image quality, environmental conditions, and class distribution.

For production deployment, recommended improvements include:

- REST API separation from the Flask presentation layer
- Structured database storage instead of CSV logging
- Authentication and authorization
- Input validation and file-size limits
- Model versioning
- Monitoring and observability
- Automated CI/CD
- Container vulnerability scanning
- HTTPS/TLS configuration
- Confidence calibration
- Field-condition validation
- Independent evaluation on geographically diverse datasets

## Reproducibility Checklist

- [ ] Dataset provenance documented
- [ ] Exact YOLOv5 version documented
- [ ] Training configuration documented
- [ ] Model weights/version identified
- [ ] Python dependency versions pinned
- [ ] Docker image reproducibility verified
- [ ] Azure deployment configuration documented
- [ ] Test dataset and evaluation metrics published
- [ ] API security configuration documented

## Project Context

The project was developed as part of an AI/cloud engineering learning and development context associated with **SITER Academy Norway** and **Vel Tech Rangarajan Dr. Sagunthala R&D Institute of Science and Technology, Chennai**.

## Author
**Dr. Shahul Hameed C**  
AI & Autonomous System Software Lead, **EducationSha Tech Solutions**, Chennai, India  
Ph.D. in Computer Science & Engineering
  
AI & Autonomous System Software Lead, **EducationSha Tech Solutions**, Chennai, India  
Ph.D. in Computer Science & Engineering
  
AI Researcher & Engineer | Computer Vision | UAV Intelligence | Edge AI | Autonomous Systems

GitHub: https://github.com/educationsha

## License and Model/Data Rights

No explicit open-source license is currently declared for this repository. Verify the licensing and redistribution rights of the training dataset, model weights, and third-party software before commercial or external reuse.
