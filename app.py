
import streamlit as st
from ultralytics import YOLO
from PIL import Image
from pathlib import Path
import pandas as pd
import torch

# Page configuration
st.set_page_config(
    page_title="AI Drone Surveillance",
    page_icon="🚁",
    layout="wide"
)

# Title
st.title("🚁 AI Drone Surveillance System")
st.subheader("Object Detection for Disaster Response")

st.write(
    "Upload an aerial image to detect objects "
    "using a trained YOLO model."
)

# Load trained model
@st.cache_resource
def load_model():
    model_path = (
        Path(__file__).parent
        / "PROJECT IMPLEMENTATION"
        / "best.pt"
    )
    return YOLO(str(model_path))

model = load_model()

# Sidebar
st.sidebar.header("Detection Settings")

confidence = st.sidebar.slider(
    "Confidence Threshold",
    min_value=0.1,
    max_value=1.0,
    value=0.5,
    step=0.05
)

devices = ["cpu"]

if torch.backends.mps.is_available():
    devices.append("mps")

device = st.sidebar.selectbox(
    "Processing Device",
    devices
)

st.sidebar.info(
    "CPU: Standard processing\n\n"
    "MPS: Apple Silicon GPU acceleration"
)

# Upload image
uploaded_file = st.file_uploader(
    "Upload an aerial image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:

    image = Image.open(uploaded_file).convert("RGB")

    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Original Image")
        st.image(image, use_container_width=True)

    if st.button("Detect Objects", type="primary"):

        with st.spinner("Detecting objects..."):

            results = model.predict(
                source=image,
                conf=confidence,
                device=device,
                verbose=False
            )

            result = results[0]
            detected_image = result.plot()

        with col2:
            st.subheader("Detection Results")
            st.image(
                detected_image,
                channels="BGR",
                use_container_width=True
            )

        # Detection statistics
        boxes = result.boxes
        count = len(boxes)

        scores = boxes.conf.cpu().tolist()

        average = (
            sum(scores) / count if count else 0
        )

        st.divider()
        st.subheader("Detection Statistics")

        m1, m2, m3 = st.columns(3)

        m1.metric("Detected Objects", count)
        m2.metric("Average Confidence", f"{average:.1%}")
        m3.metric("Device", device.upper())

        # Detailed results
        data = []

        for i, box in enumerate(boxes):
            class_id = int(box.cls.item())

            data.append({
                "Object": i + 1,
                "Class": result.names[class_id],
                "Confidence": f"{box.conf.item():.2%}"
            })

        if data:
            st.subheader("Detailed Predictions")
            st.dataframe(
                pd.DataFrame(data),
                use_container_width=True
            )
        else:
            st.warning("No objects detected.")

        st.success("Detection completed successfully!")

st.divider()
st.caption(
    "AI & ML | Computer Vision | Disaster Response"
)
