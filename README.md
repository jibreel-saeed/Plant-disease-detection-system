# Plant Disease Detection System Using Deep Learning

## Project Overview

The Plant Disease Detection System is a deep learning-based web application designed to identify plant diseases from leaf images.

The system uses a MobileNetV2 convolutional neural network (CNN) with transfer learning to classify uploaded leaf images into 15 disease and healthy-plant categories.
## Application Screenshots

### Homepage
![Application Homepage](./home%20page.png)

### Prediction Result
![Plant Disease Prediction](https://raw.githubusercontent.com/jibreel-saeed/Plant-disease-detection-system/main/tomato%20healthy.png)
## Live Application

**Try the application:** https://jibreel-saeed.github.io/Plant-disease-detection-system/

## Key Features

- Upload plant leaf images.
- Automatically classify uploaded images.
- Identify 15 plant disease and healthy categories.
- Display prediction results.
- Web-based user interface.

## Technologies Used

- Python
- TensorFlow and Keras
- MobileNetV2
- Flask
- HTML
- CSS
- JavaScript
- Google Colab
- Git and GitHub
- Render
- GitHub Pages

## Model Information

| Parameter | Value |
|---|---|
| Model | MobileNetV2 |
| Image Size | 224 × 224 |
| Number of Classes | 15 |
| Dataset Images | 16,516 |
| Validation Accuracy | 96.46% |

## Dataset

The project uses the PlantVillage dataset for training and validation.

- Training images: 13,213
- Validation images: 3,303

## Project Structure

```text
Plant-Disease-Detection/
│
├── Backend/
│   ├── app.py
│   ├── models/
│   ├── class_names.json
│   └── requirements.txt
│
├── index.html
├── style.css
├── script.js
├── README.md
└── start.bat
```

## Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/jibreelsaeed/plant-disease-detection-system.git
```

2. Navigate into the project folder.

3. Install the required dependencies:

```bash
pip install -r Backend/requirements.txt
```

4. Run the Flask application using the appropriate project startup configuration.

## Deployment

- Frontend: GitHub Pages
- Backend: Render

## Author

**Jibreel Saeed Adam**

Computer Science Project

## Disclaimer

This system is an academic project and should be used as an assistive tool. Predictions should be verified before making agricultural treatment decisions.
