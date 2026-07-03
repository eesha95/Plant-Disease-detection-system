# 🌿 LeafGuard AI

An AI-powered Plant Disease Detection System that identifies diseases in plant leaves using Deep Learning and Computer Vision. The application allows users to upload a leaf image and receive the predicted disease, confidence score, and recommended precautions.

---

## 🚀 Features

- 🌱 Upload plant leaf images
- 🤖 AI-powered disease prediction
- 📊 Confidence score for predictions
- 💊 Disease prevention and treatment suggestions
- 🌐 Simple and responsive web interface
- 📷 Supports multiple plant species

---

## 🛠 Tech Stack

- Python
- Flask
- TensorFlow / Keras
- OpenCV
- NumPy
- Pillow
- HTML
- CSS

---

## Supported Plants

- 🍎 Apple
- 🍅 Tomato
- 🥔 Potato
- 🍇 Grape
- 🫑 Pepper

---

## Diseases Detected

- Apple Scab
- Apple Black Rot
- Cedar Apple Rust
- Tomato Early Blight
- Tomato Late Blight
- Tomato Mosaic Virus
- Potato Early Blight
- Potato Late Blight
- Grape Black Rot
- Grape Leaf Blight
- Pepper Bacterial Spot
- Pepper Anthracnose

---

## Project Structure

```
LeafGuard-AI/
│
├── static/
│   └── uploads/
│
├── templates/
│   ├── index.html
│   └── result.html
│
├── app.py
├── requirements.txt
├── trained_plant_disease_model.keras
└── README.md
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/yourusername/LeafGuard-AI.git
```

Move into the project

```bash
cd LeafGuard-AI
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python app.py
```

Open your browser

```
http://127.0.0.1:5000
```

---

## How It Works

1. Upload a plant leaf image.
2. The image is preprocessed.
3. The trained deep learning model predicts the disease.
4. The application displays:
   - Disease Name
   - Confidence Score
   - Recommended Precautions

---

## Future Improvements

- Support for 30+ plant species
- Real-time webcam detection
- Mobile application
- Disease severity estimation
- Fertilizer recommendations
- Weather-based disease prediction

---

## Author

**Eesha Upasya Mishra**

If you found this project helpful, consider giving it a ⭐ on GitHub!
