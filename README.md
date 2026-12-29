# 🚦 SmartRaahi

## AI-Based Helmet Detection & Traffic Risk Prediction System

**SmartRaahi** is an AI-based Smart Road & Traffic Management System that combines **Machine Learning and Computer Vision** for accident-risk prediction, traffic forecasting, vehicle maintenance prediction, and automated helmet-violation detection.

The system is designed for **smart-city traffic management, road-safety monitoring, and preventive decision-making**.

---

## 📌 Problem Statement

Urban road transportation faces several challenges, including traffic congestion, road accidents, traffic-rule violations, and unexpected vehicle breakdowns. These issues affect road safety, travel efficiency, and vehicle reliability.

Why is SmartRaahi Needed?
- 🚗 Traffic Congestion: Increasing traffic leads to delays, wasted fuel, and inefficient road usage.
- 💥 Road Safety: Identifying potentially risky traffic conditions in advance is challenging, making accident prevention difficult.
- 🔧 Vehicle Maintenance: Delayed servicing and undetected vehicle issues can result in unexpected breakdowns.
- ⛑️ Helmet Violations: Riding without a helmet increases the risk of serious injuries, while manual monitoring is time-consuming and inefficient.

---

## 💡 Solution

SmartRaahi brings prediction and automated detection together in a single intelligent platform.
- Unified Platform: Integrates traffic forecasting, accident severity prediction, vehicle maintenance prediction, and helmet violation detection.
- AI-Powered Prediction & Detection: Uses Random Forest for structured-data predictions and YOLOv8s for image and video-based detection.
- Automated Evidence Capture: Detects vehicles and crops their number plates from traffic footage for identification.
- Dual Dashboards: Provides separate interfaces for administrators and users with role-specific functionalities.

---

**🧰 Tech stack**

Part	Technology
Frontend	HTML, CSS, JavaScript, Chart.js
Backend	Python, Flask, Flask-CORS
Machine learning	scikit-learn (Random Forest), pandas, NumPy
Computer vision	Ultralytics YOLOv8, OpenCV
Model storage	pickle, joblib, YOLO .pt

---

# ✨ Features

### ⚠️ Accident Risk Prediction

- **Random Forest Regression**
- Uses traffic, weather, road type, location, time, and historical accident data
- Generates accident-risk scores
- Helps identify high-risk locations and time periods
- **R² Score:** ~0.90

### 🚥 Traffic Flow Prediction

- Predicts traffic levels across **4 junctions**
- Dataset contains **48,120 observations**
- Uses temporal, lag, rolling-average, and junction features
- **Random Forest Regression**
- Supports 6-hour and 24-hour forecasting
- Provides short-term traffic forecasts and junction status

### 🚗 Vehicle Maintenance Prediction

- Predicts whether a vehicle requires maintenance
- Uses mileage, age, engine/part condition, oil quality, battery voltage, service history, and breakdown history
- **Random Forest Classification**
- **Accuracy:** ~95%
- **Precision:** 0.93
- **Recall:** 0.91
- **F1-Score:** 0.92

### 🪖 Helmet & Number Plate Detection

- **YOLOv8s (Ultralytics)** object detection
- Supports both images and videos
- Detects:
  - Rider
  - Helmet
  - No Helmet
  - Number Plate
- Automatically crops number plates of helmet violators
- Generates annotated output videos
- Supports duplicate plate checking using perceptual hashing/similarity methods

**Helmet Dataset:**

- 124 traffic images
- 104 training images
- 20 validation images
- Annotated using **RoboFlow**
- YOLO image size: 640
- Batch size: 8
- Epochs: 50

### 💾 Model Saving & Loading

- Random Forest models are saved as `.pkl` files using Python `pickle`
- Saved models can be loaded for prediction without retraining
- Supports integration with application/frontend/backend components

---

# 🧠 Algorithms & Techniques

### Machine Learning

- Random Forest Regression
- Random Forest Classification
- Linear Regression
- Gradient Boosting
- Support Vector Regression
- Logistic Regression
- K-Nearest Neighbors
- Decision Trees

### Computer Vision

- YOLOv8 Object Detection
- Image preprocessing
- Video frame processing
- Bounding-box detection
- Number-plate cropping
- Perceptual hashing / similarity checking

### Feature Engineering

- Temporal features: hour, day, weekday, month
- Lag features: `lag_1`, `lag_2`, `lag_3`
- Rolling averages: `roll_mean_3`, `roll_mean_6`
- Encoded junction IDs
- Vehicle degradation indicators
- Service-history and breakdown analysis

---

# 📊 Results

| Module | Model | Result |
|---|---|---|
| Accident Prediction | Random Forest Regression | R² ≈ 0.90 |
| Traffic Prediction | Random Forest Regression | Accurate short-term forecasting |
| Vehicle Maintenance | Random Forest Classification | ~95% Accuracy, F1 = 0.92 |
| Helmet Detection | YOLOv8s | Reliable helmet/no-helmet detection |
| Number Plate Detection | YOLOv8 | Automatic plate localization & cropping |

---

# 📊 Datasets

### Road Traffic Accidents Dataset

Used for accident-risk analysis.

https://www.kaggle.com/datasets/saurabhshahane/road-traffic-accidents

### Smart Traffic Management Dataset

Contains **48,120 observations** of hourly vehicle counts across four junctions.

Fields: `DateTime`, `Junction`, `Vehicles`, `ID`

https://www.kaggle.com/datasets/fedesoriano/traffic-prediction-dataset

### Vehicle Maintenance Dataset

Contains vehicle age, mileage, condition, and service-history information.

https://www.kaggle.com/datasets/chavindudulaj/vehicle-maintenance-data

### Helmet Detection Dataset

Custom annotated dataset containing:

- Rider
- Helmet
- No Helmet
- Number Plate

Annotated using **RoboFlow** and exported in YOLO format.

---

# 🏗️ Architecture

```text
                         SmartRaahi
                             │
          ┌──────────────────┼──────────────────┐
          │                  │                  │
          ▼                  ▼                  ▼
   Accident Risk       Traffic Prediction   Maintenance
    Prediction             4 Junctions       Prediction
          │                  │                  │
          └──────────────────┼──────────────────┘
                             │
                             ▼
                    Predictive Analytics
                             │
                             +
                             │
                             ▼
                    YOLOv8 Detection
                             │
                 ┌───────────┴───────────┐
                 ▼                       ▼
           Helmet Detection        Number Plate
             Image/Video             Cropping
```

---

# 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| **Python** | ML & Computer Vision |
| **Scikit-learn** | Machine Learning models |
| **YOLOv8 / Ultralytics** | Object detection |
| **OpenCV** | Image & video processing |
| **Pandas** | Data processing |
| **NumPy** | Numerical operations |
| **RoboFlow** | Dataset annotation |
| **Pickle** | Model saving/loading |
| **Jupyter Notebook** | Model development & experimentation |

---

# 🚀 Setup

### 1. Clone Repository

```bash
git clone https://github.com/<your-username>/SmartRaahi.git
cd SmartRaahi
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Dataset Setup

Download the required datasets and place them in their respective project directories.

### 4. Run the Models

Run the respective notebooks/scripts for:

- Accident prediction
- Traffic prediction
- Vehicle maintenance prediction
- YOLOv8 helmet detection

Saved `.pkl` models can be loaded directly for prediction without retraining.

---

# 🎥 Output Screenshots

The Screenshots covers:

- Accident-risk prediction
- Four-junction traffic forecasting
- Vehicle maintenance prediction
- Helmet/no-helmet detection
- Number-plate cropping
- Video-based detection


<img width="1907" height="913" alt="image1" src="https://github.com/user-attachments/assets/5486f802-5abc-4c8e-8312-7a06971cabe7" />
<img width="1897" height="910" alt="image2" src="https://github.com/user-attachments/assets/c3662c2e-f4ab-4a38-a2e4-ac0b10ecb0ad" />
<img width="1895" height="911" alt="image11" src="https://github.com/user-attachments/assets/fc67fe04-4a1a-4174-8a8b-86bc3b4e37cd" />
<img width="1883" height="906" alt="image8" src="https://github.com/user-attachments/assets/92fe17ef-183c-4cf6-84fb-1c35768a0853" />
<img width="1900" height="909" alt="image9" src="https://github.com/user-attachments/assets/92a149b5-a71f-4bc2-9efa-27ac05a9bc6b" />
<img width="1892" height="912" alt="image5" src="https://github.com/user-attachments/assets/6696083e-fcec-4739-a2ab-3e6ead049cf9" />
<img width="1900" height="911" alt="image17" src="https://github.com/user-attachments/assets/e5c27813-131d-4cb7-857a-bc84296ae094" />
<img width="1899" height="910" alt="image15" src="https://github.com/user-attachments/assets/9ab8f3df-63aa-48dc-aac1-683d62a2218b" />
<img width="1899" height="914" alt="image12" src="https://github.com/user-attachments/assets/62994e39-f3f9-4c00-8715-3516d29a8e7f" />
<img width="1888" height="902" alt="image3" src="https://github.com/user-attachments/assets/54d77996-770a-42a6-9bde-1d725791f940" />
<img width="1893" height="915" alt="image7" src="https://github.com/user-attachments/assets/7fa511f2-bf37-438e-8d88-828b1858010a" />
<img width="1888" height="912" alt="image13" src="https://github.com/user-attachments/assets/2976703c-9e9b-480d-9e0a-f37e18d5e59c" />
<img width="1898" height="913" alt="image10" src="https://github.com/user-attachments/assets/5aed090d-3c4c-47fe-aa44-7af411b7872f" />
<img width="1877" height="923" alt="image4" src="https://github.com/user-attachments/assets/6a391334-6f80-4103-8c59-8e4b6b32ab1f" />
<img width="1903" height="956" alt="image2" src="https://github.com/user-attachments/assets/d8370746-350b-441a-bdd3-dab105bf9006" />
<img width="1875" height="913" alt="image6" src="https://github.com/user-attachments/assets/82f5a75f-ea68-4388-8080-86e060b69474" />

---

# ⭐ Key Highlights

- Combines **Machine Learning + Computer Vision**
- Accident prediction with **R² ≈ 0.90**
- Traffic forecasting across **4 junctions**
- Vehicle maintenance prediction with **~95% accuracy**
- YOLOv8 helmet/no-helmet detection
- Image and video-based violation detection
- Automatic number-plate cropping
- Reusable `.pkl` ML models
- Feature engineering with temporal, lag, rolling, and vehicle-condition features
- Designed for smart-city traffic and road-safety applications

---

# 🔮 Future Enhancements

- Seat-belt, signal-jumping, triple-riding, and over-speeding detection
- OCR-based automatic license-plate recognition
- Automated challan generation
- Reinforcement Learning for adaptive traffic signals
- City-wide deployment using traffic cameras and edge devices
- IoT-based vehicle sensor integration
- LSTM/GRU for advanced temporal prediction
- Graph Neural Networks for multi-junction traffic modeling
- Real-time alerts for authorities and drivers
- Integration with emergency response and smart-city systems

---

# 🎯 Project Impact

SmartRaahi demonstrates the practical application of **Machine Learning, Computer Vision, Feature Engineering, Object Detection, Video Processing, and Model Deployment** to real-world transportation problems.

```text
Accident Prediction
        +
Traffic Forecasting
        +
Vehicle Maintenance
        +
Helmet Detection
        +
Number Plate Cropping
        ↓
Smart Traffic & Road Safety Management
```
