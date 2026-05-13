import streamlit as st
from PIL import Image
import os
import pandas as pd
import matplotlib.pyplot as plt

from utils.predict import predict_insect
from utils.excel_reader import get_insect_details


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Smart Insect Detection System",
    page_icon="🌱",
    layout="wide"
)

# ---------------- MODERN UI ----------------

st.markdown(
    """
    <style>

    .stApp {
        background: linear-gradient(to right, #e8f5e9, #f1fff3);
    }

    .block-container {
        padding-top: 2rem;
        padding-bottom: 2rem;
    }

    .main-title {
        font-size: 48px;
        font-weight: 800;

        background: linear-gradient(
            90deg,
            #1b5e20,
            #2e7d32,
            #43a047
        );

        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;

        text-align: center;

        margin-bottom: 10px;

        letter-spacing: 1px;
    }

    .sub-title {
        font-size: 20px;

        color: #455a64;

        text-align: center;

        margin-bottom: 40px;

        font-weight: 500;
    }

    .result-card {

        background: rgba(255, 255, 255, 0.30);

        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);

        border-radius: 20px;

        border: 1px solid rgba(255, 255, 255, 0.18);

        padding: 25px;

        box-shadow: 0 8px 32px rgba(31, 38, 135, 0.15);

        transition: 0.3s;
    }

    .stButton {
        display: flex;
        justify-content: center;
        margin-top: 15px;
    }

    .stButton > button {

        width: 220px;

        background: linear-gradient(
            90deg,
            #1b5e20,
            #43a047
        );

        color: white;

        font-size: 18px;

        font-weight: bold;

        border-radius: 12px;

        padding: 12px;

        border: none;

        transition: 0.3s ease-in-out;
    }

    .stButton > button:hover {

        transform: scale(1.03);

        background: linear-gradient(
            90deg,
            #2e7d32,
            #66bb6a
        );
    }
    /* ---------- SMALLER RIGHT SIDE CONTENT ---------- */

h3 {
    font-size: 22px !important;
}

h4 {
    font-size: 18px !important;
    margin-bottom: 4px !important;
}

p {
    font-size: 14px !important;
    line-height: 1.5 !important;
}

.stSuccess {
    font-size: 14px !important;
}

.stAlert {
    font-size: 14px !important;
}

.element-container .stMarkdown {
    font-size: 14px !important;
}

[data-testid="stProgressBar"] {
    transform: scaleY(0.8);
}

.result-card {
    padding: 18px !important;
}
    </style>
    """,
    unsafe_allow_html=True
)

# ---------------- TITLE ----------------

st.markdown(
    """
    <div class='main-title'>
        🌱 Smart Insect Detection & Crop Protection System
    </div>

    <div class='sub-title'>
        AI-powered agricultural pest identification with preventive recommendations 🌿
    </div>
    """,
    unsafe_allow_html=True
)

# ---------------- SIDEBAR ----------------

st.sidebar.markdown(
    """
    <h2 style='color:#1b5e20;'>
        🌿 AI Dashboard
    </h2>
    """,
    unsafe_allow_html=True
)

st.sidebar.success("✅ Active Model: YOLOv11-L")

st.sidebar.markdown("---")

st.sidebar.markdown("### 📌 System Features")

st.sidebar.write("✔ AI-powered insect classification")
st.sidebar.write("✔ Preventive recommendations")
st.sidebar.write("✔ Confidence analysis")
st.sidebar.write("✔ Agricultural pest monitoring")
st.sidebar.write("✔ Smart crop protection")

st.sidebar.markdown("---")

st.sidebar.markdown("### 📊 Model Performance")

st.sidebar.metric("Accuracy", "97%")
st.sidebar.metric("Precision", "96%")
st.sidebar.metric("Recall", "95%")
st.sidebar.metric("F1 Score", "95%")

# ---------------- UPLOAD SECTION ----------------

uploaded_file = st.file_uploader(
    "📤 Upload Insect Image",
    type=["jpg", "png", "jpeg"]
)

# ---------------- MAIN LOGIC ----------------

if uploaded_file is not None:

    image = Image.open(uploaded_file)

    col1, col2 = st.columns([0.9, 1.6])

    # ---------------- IMAGE COLUMN ----------------

    with col1:

        st.markdown("<div class='result-card'>", unsafe_allow_html=True)

        st.image(
            image,
            caption="Uploaded Image",
            width=240
        )

        st.markdown("<br>", unsafe_allow_html=True)

        detect_btn = st.button("🔍 Detect Insect")

        st.markdown("</div>", unsafe_allow_html=True)

    # ---------------- SAVE IMAGE ----------------

    image_path = "temp_image.jpg"
    image.save(image_path)

    # ---------------- DETECTION ----------------

    if detect_btn:

        insect_name, confidence, top_predictions = predict_insect(image_path)

        with col2:

            if insect_name == "Unknown":

                st.error("❌ Insect not found / Low confidence")

            else:

                details = get_insect_details(insect_name)

                st.markdown(
                    "<div class='result-card'>",
                    unsafe_allow_html=True
                )

                st.success(f"🪲 Detected Insect: {insect_name}")

                st.markdown(
                    f"""
                    <h3 style='color:#1b5e20;'>
                        📊 Confidence Score: {confidence:.2%}
                    </h3>
                    """,
                    unsafe_allow_html=True
                )

                st.progress(float(confidence))

                # ---------------- CONFIDENCE STATUS ----------------

                if confidence >= 0.90:

                    st.markdown(
                        """
                        <div style="
                            padding:10px;
                            border-radius:10px;
                            background:#c8e6c9;
                            color:#1b5e20;
                            font-weight:bold;
                            text-align:center;
                        ">
                            🟢 HIGH CONFIDENCE DETECTION
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                elif confidence >= 0.75:

                    st.markdown(
                        """
                        <div style="
                            padding:10px;
                            border-radius:10px;
                            background:#fff9c4;
                            color:#f57f17;
                            font-weight:bold;
                            text-align:center;
                        ">
                            🟡 MEDIUM CONFIDENCE DETECTION
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                else:

                    st.markdown(
                        """
                        <div style="
                            padding:10px;
                            border-radius:10px;
                            background:#ffcdd2;
                            color:#b71c1c;
                            font-weight:bold;
                            text-align:center;
                        ">
                            🔴 LOW CONFIDENCE DETECTION
                        </div>
                        """,
                        unsafe_allow_html=True
                    )

                # ---------------- TOP PREDICTIONS ----------------

                st.markdown("## 🧠 Top AI Predictions")

                for idx, (pred_name, pred_score) in enumerate(top_predictions, start=1):

                    st.write(
                        f"### {idx}. {pred_name} — {pred_score:.2%}"
                    )

                    st.progress(float(pred_score))

                # ---------------- DETAILS ----------------

                if details is None:

                    st.error("No insect details found in dataset")

                else:

                    st.markdown("## 📋 Insect Details")

                    st.markdown(
                        f"""
                        <div class='result-card'>

                        <h4>🧬 Scientific Name</h4>
                        <p>{details['scientific name']}</p>

                        <h4>🐞 Common Name</h4>
                        <p>{details['common name']}</p>

                        <h4>🌾 Host Crops</h4>
                        <p>{details['host crops']}</p>

                        <h4>⚠ Symptoms</h4>
                        <p>{details['symptoms']}</p>

                        <h4>🔍 Damage Identification</h4>
                        <p>{details['damage identification (detailed)']}</p>

                        <h4>🛡 Preventive Measures</h4>
                        <p>{details['preventive measures (detailed)']}</p>

                        <h4>🧪 Recommended Pesticides</h4>
                        <p>{details['recommended pesticides']}</p>

                        </div>
                        """,
                        unsafe_allow_html=True
                    )

        # ---------------- MODEL PERFORMANCE ----------------

        # ---------------- MODEL PERFORMANCE ----------------

    # ---------------- MODEL PERFORMANCE ----------------

    with col1:

        st.markdown("<br>", unsafe_allow_html=True)

        st.markdown(
            "<h5 style='text-align:center;'>📈 Model Performance</h5>",
            unsafe_allow_html=True
        )

        metrics = {
            "P": 0.96,
            "R": 0.95,
            "F1": 0.95,
            "Acc": 0.97
        }

        metrics_df = pd.DataFrame({
            "Metric": list(metrics.keys()),
            "Score": list(metrics.values())
        })

        fig, ax = plt.subplots(figsize=(2.8, 1.8))

        bars = ax.bar(
            metrics_df["Metric"],
            metrics_df["Score"]
        )

        for bar in bars:

            height = bar.get_height()

            ax.text(
                bar.get_x() + bar.get_width()/2,
                height + 0.002,
                f"{height:.2f}",
                ha='center',
                fontsize=5,
                fontweight='bold'
            )

        ax.set_ylim(0.88, 1.0)

        ax.tick_params(axis='x', labelsize=5)
        ax.tick_params(axis='y', labelsize=5)

        ax.grid(
            axis='y',
            linestyle='--',
            alpha=0.2
        )

        st.pyplot(
            fig,
            use_container_width=False
        )
        st.markdown("""
        <div style="
            background: rgba(255,255,255,0.08);
            padding:10px;
            border-radius:10px;
            font-size:11px;
            line-height:1.6;
            margin-top:5px;
        ">

        <b>Metric Description</b><br>

        <b>P</b> = Precision → Correct positive predictions among predicted positives<br>

        <b>R</b> = Recall → Correct positive predictions among actual positives<br>

        <b>F1</b> = F1-Score → Harmonic mean of Precision and Recall<br>

        <b>Acc</b> = Accuracy → Overall correctness of the model<br><br>

        <b>Formulas:</b><br>

        Precision = TP / (TP + FP)<br>
        Recall = TP / (TP + FN)<br>
        F1-Score = 2 × (Precision × Recall) / (Precision + Recall)<br>
        Accuracy = (TP + TN) / (TP + TN + FP + FN)<br><br>

        <b>Where:</b><br>
        TP = True Positive<br>
        TN = True Negative<br>
        FP = False Positive<br>
        FN = False Negative<br><br>

        <b>Y-axis:</b> Represents performance score values ranging from 0 to 1.

        </div>
        """, unsafe_allow_html=True)
        # ---------------- CLEANUP ----------------

    if os.path.exists(image_path):
            os.remove(image_path)

# ---------------- FOOTER ----------------

st.markdown("---")

st.markdown(
    """
    <div style="
        text-align:center;
        padding:20px;
        color:#455a64;
        font-size:16px;
    ">

    🌱 Smart Insect Detection & Crop Protection System <br><br>

    Powered by YOLOv11-L • Streamlit • AI for Sustainable Agriculture

    </div>
    """,
    unsafe_allow_html=True
)