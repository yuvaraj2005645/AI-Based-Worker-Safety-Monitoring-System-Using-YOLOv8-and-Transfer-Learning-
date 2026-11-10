# AI-Based Worker Safety Monitoring System using YOLOv8

## 1. Project Overview

The AI-Based Worker Safety Monitoring System is a deep learning-based application designed to monitor workplace safety by detecting Personal Protective Equipment (PPE) worn by workers.

The system uses a fine-tuned YOLOv8 object detection model trained on a PPE dataset containing six safety classes. It identifies PPE-related objects and monitors whether workers follow workplace safety requirements.

The application is developed using Python, OpenCV, and Streamlit. It supports real-time detection through images, video files, and webcam feeds. It also performs automated PPE compliance monitoring and generates a safety score based on detection results.

## 2. Objectives

- Detect Personal Protective Equipment (PPE) using deep learning.
- Monitor worker safety in real time.
- Identify PPE compliance and non-compliance.
- Support image, video, and webcam-based monitoring.
- Generate safety scores to evaluate workplace safety.

## 3. Technologies Used

- **Programming Language:** Python
- **Deep Learning Model:** YOLOv8
- **Computer Vision:** OpenCV
- **Web Application:** Streamlit
- **Approach:** Transfer Learning and Fine-Tuning
- **Dataset:** PPE Detection Dataset

## 4. PPE Detection Classes

The YOLOv8 model is trained to recognize six safety-related classes from the PPE dataset.

1. Class 1 – Hardhat
2. Class 2 – Safety Vest
3. Class 3 – Mask
4. Class 4 – No Hardhat
5. Class 5 – No Safety Vest
6. Class 6 – No Mask

The model detects these classes and uses the detection results to evaluate PPE compliance.

## 5. How the System Works

**Step 1: Dataset Collection**

A PPE dataset containing six safety classes is used to train the object detection model.

**Step 2: Data Preprocessing**

The dataset is prepared and organized into training and validation data for model development.

**Step 3: Model Training**

A pre-trained YOLOv8 model is fine-tuned using Transfer Learning on the PPE dataset. The model learns to identify different safety-related objects.

**Step 4: PPE Detection**

The trained model processes input images, video frames, or webcam feeds to detect PPE objects and their locations.

**Step 5: Safety Compliance Monitoring**

The detected PPE classes are analyzed to evaluate whether the required safety equipment is present.

**Step 6: Safety Score Generation**

The system generates a safety score based on the detected PPE compliance results, helping evaluate worker safety.

**Step 7: Streamlit Application**

The Streamlit interface allows users to upload images, process video files, and use webcam feeds to monitor PPE compliance.

## 6. Application Features

- **Image Detection:** Upload an image and detect PPE-related objects.
- **Video Detection:** Process video files and monitor PPE compliance across video frames.
- **Webcam Detection:** Perform live PPE detection using a webcam.
- **Automated Compliance Monitoring:** Evaluate PPE detection results against safety requirements.
- **Safety Score Generation:** Generate a score to represent the observed safety compliance.

## 7. How to Run the Project

**Step 1:** Clone the repository.

```bash
git clone <your-repository-link>
```

**Step 2:** Navigate to the project folder.

```bash
cd worker-safety-monitoring
```

**Step 3:** Install the required libraries.

```bash
pip install -r requirements.txt
```

**Step 4:** Run the Streamlit application.

```bash
streamlit run app.py
```

**Step 5:** Open the application in your browser and select an input source: image, video, or webcam.

## 8. Expected Output

- Detection of PPE-related objects.
- Visual identification of detected objects using bounding boxes and class labels.
- PPE compliance monitoring results.
- Automated safety score generation.
- Real-time monitoring through webcam input.

## 9. Future Enhancements

- Improve PPE detection accuracy.
- Add workplace safety reports and analytics.
- Maintain historical safety compliance records.
- Extend detection to additional safety equipment.

## 10. Conclusion

The AI-Based Worker Safety Monitoring System demonstrates how deep learning and computer vision can be used to improve workplace safety monitoring. By integrating YOLOv8, OpenCV, and Streamlit, the application provides image, video, and webcam-based PPE detection with automated compliance monitoring and safety score generation.

Project Output Screenshoot
<img width="678" height="537" alt="Screenshot 2026-05-30 182109" src="https://github.com/user-attachments/assets/c11adfd5-f791-4f68-82c7-6ad4c5ec825f" />
<img width="782" height="628" alt="Screenshot 2026-05-30 182404" src="https://github.com/user-attachments/assets/7bcf400d-361c-4d80-adda-067d2d24936f" />
<img width="455" height="473" alt="Screenshot 2026-09-16 190909" src="https://github.com/user-attachments/assets/6f97dd08-006d-4e33-87cb-2c50b2b9a5cb" />
<img width="448" height="483" alt="Screenshot 2026-09-16 191536" src="https://github.com/user-attachments/assets/7cf5ea5b-5ded-4e39-8a9f-0f6ed3e9b312" />




