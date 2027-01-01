# 🚦 SmartRaahi

## AI-Based Helmet Detection & Traffic Risk Prediction System

**SmartRaahi** is an AI-powered Smart Road & Traffic Management System that integrates **Machine Learning and Computer Vision** to enable accident-risk prediction, traffic forecasting, vehicle maintenance prediction, and automated helmet-violation detection.

The system aims to support **smart-city traffic management, road-safety monitoring, and proactive decision-making** through intelligent prediction and automated detection.

---

## 📌 Problem Statement

Urban road transportation faces several challenges, including traffic congestion, road accidents, traffic-rule violations, and unexpected vehicle breakdowns. These issues affect road safety, travel efficiency, and vehicle reliability.

Why is SmartRaahi Needed?
- 🚗 **Traffic Congestion** : Increasing traffic leads to delays, wasted fuel, and inefficient road usage.
- 💥 **Road Safety** : Identifying potentially risky traffic conditions in advance is challenging, making accident prevention difficult.
- 🔧 **Vehicle Maintenance** : Delayed servicing and undetected vehicle issues can result in unexpected breakdowns.
- ⛑️ **Helmet Violations** : Riding without a helmet increases the risk of serious injuries, while manual monitoring is time-consuming and inefficient.

---

## 💡 Solution

SmartRaahi brings prediction and automated detection together in a single intelligent platform.
- **Unified Platform** : Integrates traffic forecasting, accident severity prediction, vehicle maintenance prediction, and helmet violation detection.
- **AI-Powered Prediction & Detection** : Uses Random Forest for structured-data predictions and YOLOv8s for image and video-based detection.
- **Automated Evidence Capture** : Detects vehicles and crops their number plates from traffic footage for identification.
- **Dual Dashboards** : Provides separate interfaces for administrators and users with role-specific functionalities.

---

## ✨ Features

**1. Login and Dashboards**
- Username and password login with session handling
- Separate dashboards for Admin and User
- Logout

**2. Traffic Flow Prediction**
- Predicts vehicle count for a chosen junction, date and time
- Shows 6 hourly forecasts labelled Low, Moderate or High
- Suggests the best time to travel
- Displays a bar chart

**3. Traffic Analytics (Admin dashboard)**
- Latest recorded traffic for each junction
- Historical traffic graph
- 24-hour traffic forecast
- High-traffic alerts

**4. Accident Risk Prediction**
- Takes driver, vehicle and weather details
- Classifies severity risk as Low, Medium or High
- Shows the probability of each level

**5. Vehicle Maintenance Prediction**
- Takes vehicle model, mileage, age, fuel type, last service date and symptoms
- Predicts whether maintenance is required
- Shows a confidence percentage

**6. Helmet Detection in Images (Admin dashboard)**
- Detects riders, helmets, missing helmets and number plates
- Marks them with bounding boxes
- Crops a detected number plate

**7. Helmet Detection in Videos (Admin dashboard)**
- Checks the video frame by frame
- Flags riders without helmets
- Saves number plate images from violating frames
- Creates an annotated output video

**8. Stop-Line Violation Detection (Admin dashboard)**
- Detects riders crossing a fixed line in a video
- Crops number plates from violating frames
- Creates an annotated output video

**9. Junction Heatmap (Admin dashboard)**
- Takes a junction image
- Generates a heatmap based on edge density in the image

**10. Number Plate Reading**
- Plate Recognizer online API, with EasyOCR as backup
- Corrects some letter and digit mix-ups using the Indian plate format
- Rejects low-confidence readings

**11. Violations and Fine Management (Admin)**
- A registered plate with a no-helmet violation gets a ₹500 fine automatically
- One fine per plate per day
- Shows totals, search, owner details, plate photo and Mark Paid
- Owner and vehicle records are sample data in MySQL, added through SQL

---

## 🧰 Tech stack

| Part | Technology |
|--------|--------|
| Frontend | HTML, CSS, JavaScript, Chart.js |
| Backend | Python, Flask, Flask-CORS |
| Machine Learning | scikit-learn (Random Forest), pandas, NumPy |
| Computer Vision | Ultralytics YOLOv8, OpenCV |
| Model Storage | pickle, joblib, YOLO .pt |

---

## 🏗️ Architecture


```text
                  User (browser)
                       |
              HTML / CSS / JavaScript
                       |
                  Flask (app.py)
                       |
                 Login + session
              _________|_________
             |                   |
           Admin                User
             |                   |
   Traffic, Accident,     Traffic, Accident,
   Vahicle Maintenance,   Vehicle Maintenance
   Traffic Analytics,            |
   Helmet Detection in           |
   image and video               |
             |___________________|
                       |
          Random Forest / YOLOv8s
                       |
        Result: text, chart, image or plates
```


## 📊 Models and Results


| Module | Model used | Output produced |
|---|---|---|
| Traffic Prediction | Random Forest Regressor | 6 hourly vehicle counts, traffic level and best travel time |
| Accident Risk Prediction | Random Forest Classifier | Low / Medium / High risk with probabilities |
| Vehicle Maintenance | Random Forest Classifier | Maintenance required or good condition, with confidence |
| Helmet and Number Plate Detection | YOLOv8s | Helmet violation detection and cropped number plates from images and videos |


---

## 📊 Datasets

**1. Road Traffic Accidents Dataset**  -  Used for accident-risk analysis.

https://www.kaggle.com/datasets/saurabhshahane/road-traffic-accidents

**2. Smart Traffic Management Dataset**  -  Contains **48,120 observations** of hourly vehicle counts across four junctions.

Fields: `DateTime`, `Junction`, `Vehicles`, `ID`

https://www.kaggle.com/datasets/fedesoriano/traffic-prediction-dataset

**3. Vehicle Maintenance Dataset**  -  Contains vehicle age, mileage, condition, and service-history information.

https://www.kaggle.com/datasets/chavindudulaj/vehicle-maintenance-data

**4. Helmet Detection Dataset**  -  Custom annotated dataset containing:

- Rider
- Helmet
- No Helmet
- Number Plate

Annotated using **RoboFlow** and exported in YOLO format.

---

## 🎥 Screenshots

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
<img width="1913" height="920" alt="image" src="https://github.com/user-attachments/assets/d537d697-e4ac-4104-9d9d-1e834b2d48c4" />


---

## 🚀 Installation and steps to run

**1. Clone Repository**

```bash
git clone https://github.com/<your-username>/SmartRaahi.git
cd SmartRaahi
```

**2. Install Dependencies**

```bash
pip install -r requirements.txt
```

**3. Dataset Setup**

The datasets are expected in the `data/` folder. If they are missing, download them and place them there with these names:

- `RTA Dataset.csv`
- `traffic.csv`
- `vehicle_maintenance_data.csv`


**4. Create the database**

Run in MySQL:

```sql
CREATE DATABASE IF NOT EXISTS traffic_management CHARACTER SET utf8mb4;
USE traffic_management;

CREATE TABLE vehicle_owners (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    phone VARCHAR(15) NOT NULL UNIQUE,
    email VARCHAR(100),
    address VARCHAR(255),
    aadhar_number VARCHAR(20),
    license_number VARCHAR(30)
);

CREATE TABLE vehicles (
    id INT AUTO_INCREMENT PRIMARY KEY,
    plate_number VARCHAR(20) NOT NULL UNIQUE,
    owner_id INT NOT NULL,
    vehicle_type VARCHAR(30) NOT NULL,
    vehicle_brand VARCHAR(50),
    vehicle_model VARCHAR(50),
    color VARCHAR(30),
    registration_date DATE,
    chassis_number VARCHAR(50),
    engine_number VARCHAR(50),
    FOREIGN KEY (owner_id) REFERENCES vehicle_owners(id)
);

CREATE TABLE violations (
    id INT AUTO_INCREMENT PRIMARY KEY,
    plate_number VARCHAR(20) NOT NULL,
    owner_id INT,
    violation_type VARCHAR(50) NOT NULL,
    fine_amount DECIMAL(10,2) NOT NULL DEFAULT 500.00,
    location VARCHAR(100),
    image_path VARCHAR(255),
    plate_image_path VARCHAR(255),
    detected_text VARCHAR(30),
    confidence FLOAT,
    status ENUM('pending','paid','cancelled') NOT NULL DEFAULT 'pending',
    violation_date DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    paid_date DATETIME,
    FOREIGN KEY (owner_id) REFERENCES vehicle_owners(id)
);
```

Add sample data (use your own test plate):

```sql
INSERT INTO vehicle_owners (name, phone) VALUES ('Sample Owner', '9000000001');
INSERT INTO vehicles (plate_number, owner_id, vehicle_type)
VALUES ('MH12AB1234', LAST_INSERT_ID(), 'Bike');
```

**5. Configure**
- Set your MySQL username and password in `DB_CONFIG` in `db_utils.py`.
- Optional: number plate reading uses [Plate Recognizer](https://platerecognizer.com).
  1. Create a free account at https://app.platerecognizer.com/accounts/signup/
  2. Copy your API token from the Snapshot Cloud settings.
  3. Set it :
  
```bash
setx PLATE_TOKEN "your_token"   # macOS/Linux: export PLATE_TOKEN="your_token"
```
Reopen the terminal or IDE.

**6. Run the Models**

Run these scripts once from the project root:

```bash
python models/train_accident_model.py
python models/train_traffic_model.py
python models/train_maintenanace_model.py
```

- These create the `.pkl` and `.joblib` model files used by the app.
- The YOLOv8 helmet model is already trained: `models/helmet_detection.pt`.
- After training once, the saved models load directly without retraining.

**7. Run the Application**

```bash
python app.py
```
---

## 🔑 Demo logins

| Role  | Username | Password |
|-------|----------|----------|
| Admin | admin    | admin123 |
| User  | user     | user123  |

---

## 🔮 Future Enhancements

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

