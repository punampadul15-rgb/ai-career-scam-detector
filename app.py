import streamlit as st
import pandas as pd
from scam_detector import detect_scam
from career_advisor import suggest_career

st.set_page_config(page_title="AI Career & Scam Detection", layout="wide")

st.title("🚀 AI Career & Scam Detection System")
st.markdown("### 🔍 Detect Job Scams & 🎯 Get Career Guidance")

# ===== TABS =====
tab1, tab2 = st.tabs(["🛑 Scam Detection", "🎯 Career Advisor"])

# ================= SCAM DETECTION =================
with tab1:
    st.subheader("🔍 Job Scam Detector")

    col1, col2 = st.columns(2)

    with col1:
        msg = st.text_area("Paste Job Message")

        if st.button("Analyze Message"):
            result, score, words = detect_scam(msg)

            if "Scam" in result:
                st.error(result)
            else:
                st.success(result)

            st.write(f"🔢 Scam Score: {score}")

            progress = score / 12
            st.progress(progress)

            if score <= 1:
                st.success("🟢 Low Risk")
            elif score <= 3:
                st.warning("🟡 Medium Risk")
            else:
                st.error("🔴 High Risk")

            if score > 3:
                st.warning("⚠️ Strong scam signals detected. Avoid this opportunity.")

            st.write(f"⚠️ Keywords Found: {words}")

    with col2:
        st.info("""
        💡 **Tips to Identify Job Scams:**
        - Never pay registration fees
        - Avoid "no interview" jobs
        - Check company authenticity
        - Beware of urgent hiring messages
        """)

# ================= CAREER SUGGESTION =================
with tab2:
    st.subheader("🎯 Career Advisor")

    col1, col2 = st.columns(2)

    with col1:
        math = st.number_input("Math Score", 0, 100)
        reading = st.number_input("Reading Score", 0, 100)
        writing = st.number_input("Writing Score", 0, 100)

        if st.button("Get Career Suggestion"):
            career = suggest_career(math, reading, writing)
            st.success(f"🎯 Suggested Career: {career}")

            # Explanation
            if career == "Data Science / Engineering":
                st.write("💡 Strong analytical skills detected.")
            elif career == "Content Writer / Lawyer":
                st.write("💡 Strong reading ability.")
            elif career == "Journalism / Blogger":
                st.write("💡 Strong writing skills.")
            else:
                st.write("💡 Balanced profile.")

    with col2:
        st.subheader("📊 Performance Analysis")

        df = pd.DataFrame({
            "Math": [math],
            "Reading": [reading],
            "Writing": [writing]
        })

        st.bar_chart(df)

        avg = (math + reading + writing) / 3
        st.info(f"📈 Average Score: {avg:.2f}")