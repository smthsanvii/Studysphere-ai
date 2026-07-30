import streamlit as st
import google.generativeai as genai
import pandas as pd
import datetime

st.set_page_config(page_title="StudySphere AI", page_icon="⚡", layout="centered")

# 1. SETUP API KEY SAFELY
api_key = st.secrets["GEMINI_API_KEY"] # we’ll add this in Step 3
genai.configure(api_key=api_key)
model = genai.GenerativeModel('gemini-1.5-flash')

st.title("⚡ StudySphere AI")
st.caption("AI Study Coach that saves your battery + your grades")

# 2. INPUTS
with st.form("study_form"):
    goal = st.text_input("What's your exam/subject?", "O-Levels Science")
    hours = st.slider("How many hours can you study today?", 1, 8, 2)
    device = st.selectbox("Main device", ["Phone", "Laptop", "Tablet"])
    submitted = st.form_submit_button("Generate My Schedule")

# 3. AI + ENERGY LOGIC
if submitted:
    with st.spinner("Your AI Coach is thinking..."):
        prompt = f"""You are StudySphere AI. Student goal: {goal}. Available hours: {hours}. Device: {device}.
        Create a 3-step study plan. Also give 1 tip to save battery/energy while studying.
        Format: 1. 2. 3. then Energy Tip:"""
        response = model.generate_content(prompt)

    st.subheader("Your AI Schedule")
    st.write(response.text)

    # Energy metric
    kwh = round(hours * 0.05, 3) # rough estimate
    st.metric("Estimated kWh Used", kwh, f"-{round(kwh*0.2, 3)} vs Laptop")

    # 4. SAVE DATA FOR RESEARCH
    data = {"date": datetime.date.today(), "goal": goal, "hours": hours, "device": device}
    df = pd.DataFrame([data])
    df.to_csv("usage_log.csv", mode='a', header=False, index=False)
    st.success("Progress logged!")
