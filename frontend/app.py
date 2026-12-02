# plant_doc/frontend/app.py
import streamlit as st
import requests
from PIL import Image

# ================= PAGE CONFIG =================
st.set_page_config(
    page_title="PlantDoc – Plant Disease Detection (EHSA-ELSTM)",
    layout="centered"
)

# ================= SESSION STATE INIT =================
defaults = {
    "image": None,
    "image_bytes": None,
    "camera_mode": False,
    "camera_key": 0,
    "input_source": None,
    "prediction": None,
    "confidence": None,
}

for k, v in defaults.items():
    if k not in st.session_state:
        st.session_state[k] = v

# ================= HEADER =================
st.markdown(
    """
    <div style="text-align:center; padding: 14px 0;">
        <h1 style="color:#2e7d32;">PlantDoc</h1>
        <h4 style="color:white;">Plant Disease Detection System</h4>
        <p style="color:white; font-size:17px;">
            Leaf image based disease detection using an EHSA-ELSTM model.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

# ================= IMAGE INPUT =================
st.markdown("## Upload Plant Leaf Image")

col_upload, col_cam = st.columns([6, 1.4])

# -------- FILE UPLOAD --------
with col_upload:
    uploaded_file = st.file_uploader(
        "Drag and drop an image here or click to browse",
        type=["jpg", "jpeg", "png"],
        label_visibility="collapsed"
    )

    if uploaded_file:
        st.session_state.image = Image.open(uploaded_file)
        st.session_state.image_bytes = uploaded_file.getvalue()
        st.session_state.input_source = "upload"
        st.session_state.camera_mode = False
        st.session_state.prediction = None
        st.session_state.confidence = None

# -------- CAMERA BUTTON --------
with col_cam:
    if st.button("📷", help="Capture image using device camera"):
        # Clear previous image before opening camera
        st.session_state.image = None
        st.session_state.image_bytes = None
        st.session_state.prediction = None
        st.session_state.confidence = None
        st.session_state.camera_mode = True
        st.session_state.input_source = "camera"
        st.session_state.camera_key += 1

# -------- CAMERA INPUT --------
if st.session_state.camera_mode:
    st.info("Camera access will be requested after your confirmation.")

    cam = st.camera_input(
        "Camera capture",
        key=f"camera_{st.session_state.camera_key}"
    )

    if cam:
        st.session_state.image = Image.open(cam)
        st.session_state.image_bytes = cam.getvalue()
        st.session_state.camera_mode = False
        st.success("Photo captured successfully")

# ================= PREVIEW =================
if st.session_state.image:
    st.image(
        st.session_state.image,
        caption=f"Selected Leaf Image ({st.session_state.input_source})",
        width=420
    )

# ================= DETECTION =================
if st.session_state.image and st.session_state.prediction is None:
    if st.button("Detect Disease", use_container_width=True):
        with st.spinner("Analyzing image using trained model..."):
            try:
                response = requests.post(
                    "http://127.0.0.1:8000/predict",
                    files={"image": st.session_state.image_bytes}
                )
            except Exception:
                response = None

        if response and response.status_code == 200:
            result = response.json()
            st.session_state.prediction = result["prediction"]
            st.session_state.confidence = result["confidence"]
        else:
            st.error("Unable to connect to the backend service.")

# ================= RESULT =================
if st.session_state.prediction:
    st.success("Analysis completed")
    st.markdown(
        f"""
        ### Detection Result
        **Identified Condition:** {st.session_state.prediction}  
        **Model Confidence:** {st.session_state.confidence}
        """
    )

    if st.button("New Image"):
        for k in defaults:
            st.session_state[k] = defaults[k]
        st.rerun()

# ================= FOOTER =================
st.caption(
    " -by Prabhat Mishra"
)
