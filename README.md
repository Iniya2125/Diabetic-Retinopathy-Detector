# Diabetic Retinopathy Detection using MobileNet

This project focuses on detecting **Diabetic Retinopathy (DR)** from retinal fundus images using a deep learning approach based on the **MobileNet** architecture. The goal is to assist in early diagnosis of diabetic eye disease through automated image analysis.

---

## 📌 Project Overview

Diabetic Retinopathy is a diabetes-related eye condition that can lead to vision loss if not detected early. Manual screening is time-consuming and requires expert ophthalmologists. This project leverages **Convolutional Neural Networks (CNNs)** to classify retinal images and predict the presence of diabetic retinopathy.

The system is designed to:
- Process retinal fundus images
- Extract meaningful visual features
- Predict DR severity using a trained MobileNet model

---├── .gitignore # Ignored files and folders

## 🧠 Model Architecture

- **Base Model:** MobileNet / MobileNetV2  
- **Framework:** TensorFlow / Keras  
- **Approach:** Transfer Learning  
- **Loss Function:** Categorical / Binary Crossentropy  
- **Optimizer:** Adam  

MobileNet is chosen due to its lightweight architecture and efficiency, making it suitable for deployment in real-world and low-resource environments.

---

## 📂 Project Structure
Diabetic-Retinopathy-Detector/
├── report_submission/ # Reports and trained model reference
├── test-images/ # Sample test images (small set only)
├── app.py # Main application file
├── requirements.txt # Python dependencies
├── .gitignore # Ignored files and folders
> ⚠️ Large datasets and trained model files are intentionally excluded from the repository.

---

## 📊 Dataset Information

This project uses **Rotterdam Ophthalmic Data**, which contains:

- 4-field color fundus images  
- Images collected longitudinally from **70 diabetic patients**  
- Expert-graded diabetic retinopathy severity labels  
- Retinal image alignment performed using tools such as **i2kRetina** and **WeVaR**

### Dataset Access Note
Due to access restrictions and changes in the original hosting source, the dataset is **not publicly redistributed** in this repository. This follows medical data privacy and research ethics guidelines.

### Alternative Public Datasets
For reproducibility, similar experiments can be conducted using:
- EyePACS
- Messidor
- APTOS 2019 Blindness Detection

---

📄 License

This project is licensed for academic and educational use only.



