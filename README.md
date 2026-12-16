# Comparative Analysis of YOLO-based Object Detection Models for Drone Surveillance in Disaster Response

![Python](https://img.shields.io/badge/Python-3.x-blue)
![PyTorch](https://img.shields.io/badge/PyTorch-Deep%20Learning-red)
![YOLO](https://img.shields.io/badge/YOLO-v5%20%7C%20v8-green)
![OpenCV](https://img.shields.io/badge/OpenCV-Computer%20Vision-orange)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## Overview

This project presents a comparative analysis of **YOLO-based object detection models** for drone surveillance in disaster response scenarios.

The objective is to identify the most suitable YOLO model for real-time aerial surveillance by comparing different model variants based on detection accuracy, inference performance, and localization capability.

The models are trained and evaluated on the **C2A (Human Detection in Disaster Scenarios)** dataset containing aerial images captured in various disaster environments.

---

## Objectives

- Implement YOLO-based object detection for UAV surveillance.
- Train multiple YOLO variants.
- Compare model performance.
- Evaluate using Precision, Recall, mAP@0.5, and mAP@0.5:0.95.
- Identify the best model for disaster response applications.

---

## Models Compared

- YOLOv5s
- YOLOv5m
- YOLOv8s

---

## Dataset

**Dataset:** C2A (Human Detection in Disaster Scenarios)

### Features

- Drone/UAV images
- Human detection
- Bounding box annotations
- Fire
- Flood
- Traffic accidents
- Collapsed buildings

Dataset Source:

https://www.kaggle.com/datasets/rgbnihal/c2a-dataset

---

## Technologies Used

- Python
- PyTorch
- Ultralytics YOLOv5
- Ultralytics YOLOv8
- OpenCV
- NumPy
- Pandas
- Matplotlib
- Google Colab
- Kaggle API

---

## Project Workflow

```text
Dataset Collection
        │
        ▼
Data Preprocessing
        │
        ▼
Dataset Configuration
        │
        ▼
Model Training
(YOLOv5s / YOLOv5m / YOLOv8s)
        │
        ▼
Model Evaluation
        │
        ▼
Performance Comparison
        │
        ▼
Object Detection Results
```

---

## Repository Structure

```text
yolo-model-comparison/

├── code-1.ipynb
├── code-2.ipynb
├── code-3.ipynb
├── test detections/
├── README.md
├── requirements.txt
└── LICENSE
```

---

## Evaluation Metrics

The models are evaluated using:

- Precision
- Recall
- mAP@0.5
- mAP@0.5:0.95
- Validation Box Loss
- Validation Class Loss
- Confusion Matrix

---

## Comparative Results

| Model | Precision | Recall | mAP@0.5 | mAP@0.5:0.95 |
|--------|-----------|--------|----------|--------------|
| YOLOv5s | ✔ | ✔ | ✔ | ✔ |
| YOLOv5m | ⭐ Best Overall | ⭐ | ⭐ | ⭐ |
| YOLOv8s | ✔ | ✔ | ✔ | ✔ |

### Observation

YOLOv5m achieved the best balance between precision, recall, and detection performance, making it the most suitable model for drone-based disaster surveillance.

---

# Sample Detection Results

## Disaster Scene

<p align="center">
<img src="test%20detections/image.png" width="750">
</p>

---

## Flood Detection

<p align="center">
<img src="test%20detections/flood.jpg" width="750">
</p>

---

## Drone Surveillance

<p align="center">
<img src="test%20detections/3.jpg" width="750">
</p>

---

## Detection Example

<p align="center">
<img src="test%20detections/1.jpg" width="750">
</p>

---

## Traffic Incident Detection 1

<p align="center">
<img src="test%20detections/traffic_incident_image0278_2.png" width="750">
</p>

---

## Traffic Incident Detection 2

<p align="center">
<img src="test%20detections/traffic_incident_image0282_4.png" width="750">
</p>

---

## Traffic Incident Detection 3

<p align="center">
<img src="test%20detections/traffic_incident_image0283_3.png" width="750">
</p>

---

## Traffic Incident Detection 4

<p align="center">
<img src="test%20detections/traffic_incident_image0293_2.png" width="750">
</p>

---

## Traffic Incident Detection 5

<p align="center">
<img src="test%20detections/traffic_incident_image0384_1.png" width="750">
</p>

---

## Installation

Clone the repository

```bash
git clone https://github.com/mada-salman/yolo-model-comparison.git
```

Move to the project directory

```bash
cd yolo-model-comparison
```

Install the required packages

```bash
pip install -r requirements.txt
```

---

## Run Training

```bash
python train.py
```

---

## Run Detection

```bash
python detect.py
```

---

## Applications

- Disaster Response
- Search and Rescue
- Drone Surveillance
- Human Detection
- Emergency Monitoring
- Smart City Surveillance

---

## Future Improvements

- Deploy on real UAV hardware.
- Real-time inference using NVIDIA Jetson.
- Support thermal image detection.
- Integrate object tracking.
- Improve small object detection.
- Optimize models for edge devices.

---

## Author

**P CHANDRA SEKHAR REDDY**

B.Tech Computer Science and Engineering (AI & ML)

Vellore Institute of Technology, Chennai

GitHub: https://github.com/chanduchandu420

---

## License

This project is released under the **MIT License**.
