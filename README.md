# 🍏 FreshVision - Scientific Freshness Analysis System

**A production-grade, AI-powered quality control dashboard for real-time fruit and vegetable freshness classification.**

<img width="1728" height="1117" alt="Screenshot 2026-02-12 at 16 36 47" src="https://github.com/user-attachments/assets/6cc91e8d-f276-4cc8-bea9-f865c1dcd807" />
<img width="1728" height="1117" alt="Screenshot 2026-02-12 at 16 40 29" src="https://github.com/user-attachments/assets/78322fe2-1a89-4492-a25e-ea1dcfd78389" />



FreshVision utilizes the state-of-the-art **YOLOv8** architecture to provide instant, high-accuracy assessments of produce quality. Designed with a "Research Lab" aesthetic, the system offers deep insights into model confidence, probability distribution, and actionable recommendations.

---

## ✨ Key Capabilities

### 🔬 Live Detection Lab
The core of the FreshVision experience. A highly interactive environment for testing specimens.
*   **Dual Input Modes**: Drag & drop image files or use the integrated **Camera Capture** for real-time testing.
*   **Scanner Visualization**: Dynamic scanning animation during inference processing properly visualizes the AI workload.
*   **Data Terminal Output**: Results are presented in a scientific "Terminal" format, featuring:
    *   **Classification**: Clear "Fresh" vs "Rotten" verdict.
    *   **Probability Breakdown**: Visual progress bars showing the model's certainty distribution (e.g., 99.8% Fresh vs 0.2% Rotten).
    *   **Actionable Recommendations**: Context-aware advice (e.g., "Ready for market" or "Separate immediately").
    *   **Reset Workflow**: "Scan New Image" functionality for rapid-fire testing without refreshing the page.

### 📊 Performance Analytics
Comprehensive visualization of the model's training journey.
*   **Interactive Charts**: Real-time rendering of Loss Convergence and Validation Accuracy curves using Chart.js.
*   **Confusion Matrix**: A detailed heatmap showing True Positives, False Negatives, etc., to understand model biases.
*   **Derived Metrics**: Calculated Precision, Recall, Specificity, and F1-Score displayed in a modern grid.

### 📝 Detection History & Logs
*   **Persistent Logging**: Every inference is automatically logged to the local browser storage.
*   **Filtering & Sorting**: Filter logs by "Fresh" or "Rotten" status to analyze specific trends.
*   **Detailed Metadata**: Each log entry captures the input image thumbnail, prediction confidence, inference time (ms), and timestamp.

---

## 🛠️ Technology Stack

FreshVision is built on a robust, lightweight stack designed for performance and ease of deployment.

**Backend (Python)**
*   **Framework**: Flask (Micro-framework for rapid API development)
*   **AI Engine**: [Ultralytics YOLOv8](https://github.com/ultralytics/ultralytics) (PyTorch-based Computer Vision)
*   **Image Processing**: PIL (Python Imaging Library) / OpenCV
*   **Data Handling**: NumPy, Pandas

**Frontend (Web)**
*   **Core**: HTML5, CSS3, Vanilla JavaScript (ES6+)
*   **Styling**: Custom "Scientific" Design System (Glassmorphism, CSS Variables, Flexbox/Grid)
*   **Visualization**: Chart.js for rendering performance metrics.
*   **Icons**: Native UTF-8 Symbols & CSS Shapes (No heavy external icon libraries).

## 🏗️ System Architecture

The detection pipeline follows a streamlined Connected-Layer architecture:

1.  **Input Layer**: Accepts images (File/Camera) -> Resizes to **224x224x3** (RGB).
2.  **Backbone**: **CSPDarknet53** (Feature Extractor) pre-trained on ImageNet.
3.  **Head**: Custom Classification Head with **Softmax** activation for binary probability distribution.
4.  **Output**: JSON response containing Class, Confidence Score, and Inference Time.

---

## 📦 Dataset Information

The model was trained on the **[Fresh and Rotten/Stale Fruits and Vegetables Classification Dataset](https://www.kaggle.com/datasets/swoyam2609/fresh-and-stale-classification)**, a comprehensive collection of high-quality images curated for agricultural computer vision research.

### Overview
This diverse dataset is designed to train robust algorithms capable of distinguishing between fresh and decaying produce in varying real-world conditions. It includes a wide variety of common culinary items such as **apples, oranges, bananas, tomatoes, cucumbers, and carrots**.

### Key Features
*   **Diverse Conditions**: Significant variation in lighting, angles, and backgrounds to mimic real-world scenarios.
*   **Clear Class Distinction**: Meticulously annotated "Fresh" vs "Rotten/Stale" labels for supervised learning.
*   **High-Quality Imagery**: High-resolution captures edited for clarity and noise reduction.
*   **Large Scale**: Thousands of images ensuring deep learning model robustness and generalization.

### Applications
The underlying data supports various industrial use cases:
*   **Food Quality Inspection**: Automated production line sorting.
*   **Smart Refrigeration**: AI-powered inventory freshness tracking.
*   **Retail Management**: Automated stock quality assessment.
*   **Agricultural Tech**: Early spoilage detection for crop management.


## 🚀 Installation & Setup

Follow these steps to set up FreshVision on your local machine.

### Prerequisites
*   Python 3.8+
*   pip (Python Package Manager)

### 1. Clone the Repository
```bash
git clone https://github.com/marvelewel/freshvision-yolo8.git
cd freshvision-yolo8
```

### 2. Create Virtual Environment
It's recommended to use a virtual environment to manage dependencies.
```bash
# macOS/Linux
python3 -m venv venv
source venv/bin/activate

# Windows
python -m venv venv
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the Application
Start the Flask development server.
```bash
python app/app.py
```
After the server starts, open your browser and navigate to:
👉 **[http://127.0.0.1:5001](http://127.0.0.1:5001)**

---

## 📂 Project Structure

```
freshvision-yolo8/
├── app/
│   ├── app.py              # Main Flask Application Entry Point
│   ├── detector.py         # YOLOv8 Model Wrapper & Inference Logic
│   ├── data/               # Metadata & Metrics Loaders
│   │   ├── product_info.py # Product metadata & recommendations
│   │   └── metrics_loader.py # Loader for training logs/metrics
│   ├── static/             # Static Assets
│   │   ├── css/            # Custom CSS Stylesheets
│   │   ├── js/             # Application Logic (app.js)
│   │   └── uploads/        # Temporary storage for uploads
│   └── templates/          # HTML Templates (Jinja2)
├── logs/                   # Training logs (CSV/JSON)
├── models/                 # Model Weights
│   └── best.pt             # Fine-tuned YOLOv8 Classification Model
├── requirements.txt        # Python Dependencies
└── README.md               # Project Documentation
```

---

## 📸 Usage Guide

1.  **Start the Server**: Ensure the Flask app is running.
2.  **Access Lab**: Scroll to the "Live Detection Lab" section.
3.  **Provide Input**:
    *   **Option A**: Drag & drop a fruit image onto the upload zone.
    *   **Option B**: Click "📷 Use Camera" to capture a photo using your webcam/phone camera.
4.  **Analyze**: Watch the scanner animation as the AI processes the image.
5.  **Review Results**: Check the classification, confidence score, and recommendation in the right-hand panel.
6.  **Next**: Click **"↻ Scan New Image"** to reset the lab and test another item.

---

## 📊 Performance Benchmark

*   **Model**: YOLOv8n-cls (Nano)
*   **Accuracy (Test Set)**: 99.2%
*   **Inference Speed**: ~30-50ms (on CPU)
*   **Precision/Recall**: > 98% for both Fresh and Rotten classes.

---
