import streamlit as st
import cv2
import tempfile

from detector import detect_frame, model
from utils import calculate_stats

st.set_page_config(page_title="Worker Safety Monitoring System")

st.title("Worker Safety Monitoring System")

"""mode = st.sidebar.selectbox(
    "Select Mode",
    ["Image", "Video", "Webcam"]
)"""

st.sidebar.title("Menu")

mode = st.sidebar.selectbox(
    "Select Mode",
    ["Image", "Video", "Webcam"]
)

st.write("Current Mode:", mode)

# ---------------- IMAGE MODE ---------------- #

if mode == "Image":

    uploaded_image = st.file_uploader(
        "Upload Image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded_image is not None:

        file_bytes = uploaded_image.read()

        temp_file = tempfile.NamedTemporaryFile(
            delete=False,
            suffix=".jpg"
        )

        temp_file.write(file_bytes)

        image = cv2.imread(temp_file.name)

        annotated_frame, results = detect_frame(image)

        with_ppe, without_ppe, score = calculate_stats(
            results,
            model
        )

        st.image(
            annotated_frame,
            channels="BGR",
            caption="Detection Result"
        )

        col1, col2, col3 = st.columns(3)

        col1.metric("With PPE", with_ppe)
        col2.metric("Violations", without_ppe)
        col3.metric("Safety Score", f"{score:.1f}%")

# ---------------- VIDEO MODE ---------------- #

elif mode == "Video":

    uploaded_file = st.file_uploader(
        "Upload Video",
        type=["mp4", "avi", "mov"]
    )

    if uploaded_file is not None:

        temp_file = tempfile.NamedTemporaryFile(
            delete=False
        )

        temp_file.write(uploaded_file.read())

        video_path = temp_file.name

        cap = cv2.VideoCapture(video_path)

        frame_placeholder = st.empty()

        col1, col2, col3 = st.columns(3)

        ppe_metric = col1.empty()
        violation_metric = col2.empty()
        score_metric = col3.empty()

        while cap.isOpened():

            ret, frame = cap.read()

            if not ret:
                break

            annotated_frame, results = detect_frame(frame)

            with_ppe, without_ppe, score = calculate_stats(
                results,
                model
            )

            frame_placeholder.image(
                annotated_frame,
                channels="BGR"
            )

            ppe_metric.metric(
                "With PPE",
                with_ppe
            )

            violation_metric.metric(
                "Violations",
                without_ppe
            )

            score_metric.metric(
                "Safety Score",
                f"{score:.1f}%"
            )

        cap.release()

        st.success("Video Processing Completed")

# ---------------- WEBCAM MODE ---------------- #

elif mode == "Webcam":

    st.write("Real-Time PPE Detection")

    start = st.button("Start Webcam")

    if start:

        cap = cv2.VideoCapture(0)

        frame_placeholder = st.empty()

        stop_button = st.button("Stop Webcam")

        while cap.isOpened():

            ret, frame = cap.read()

            if not ret:
                st.error("Cannot access webcam")
                break

            annotated_frame, results = detect_frame(frame)

            with_ppe, without_ppe, score = calculate_stats(
                results,
                model
            )

            frame_placeholder.image(
                annotated_frame,
                channels="BGR"
            )

            if stop_button:
                break

        cap.release()