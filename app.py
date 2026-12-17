import os

import streamlit as st
from dotenv import load_dotenv
from google import genai

load_dotenv()

st.set_page_config(
    page_title="AI Task Planner",
    page_icon="✅",
    layout="wide",
)

st.title("AI Task Planner")
st.write("Input your goal. AI will create a step-by-step plan for you.")

api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    st.error("Google API key missing. Please set the GOOGLE_API_KEY environment variable.")
    st.stop()

client = genai.Client(api_key=api_key)

goal = st.text_area(
    "what do you want to achieve?",
    placeholder="Example: Learn Python programming in 30 days",
)

available_time = st.number_input(
    "Available time per day (in hours)",
    min_value=0.5,
    max_value=24.0,
    value=2.0,
    step=0.5,
)

deadline = st.text_input(
    "Deadline",
    placeholder="Example: 15 days",
)

difficulty = st.selectbox(
    "your current level",
    ["Beginner", "Intermediate", "Advanced"],
)

if st.button("Create My Plan", type="primary"):
    if not goal.strip():
        st.warning("Please enter a goal to proceed.")
        st.stop()

    prompt = f"""
You are an expert task planning assistant.

Create a practical, realistic task plan for the following user:

Goal: {goal}
Available time per day: {available_time} hours
Deadline: {deadline or "Not specified"}
User level: {difficulty}

Return the plan in this format:

1. Goal Summary
2. Final Outcome
3. Day-wise Plan
4. Daily Tasks
5. Milestones
6. Tips and Risks

Rules:
- Keep the plan simple and beginner-friendly.
- Divide the work into small actionable tasks.
- Include estimated time for every task.
- Do not add tasks that are not necessary.
- Clearly mention the expected result after each phase.
"""

    with st.spinner("Generating your task plan..."):
        try:
            response = client.models.generate_content(
                model="gemini-3.5-flash-lite",
                contents=prompt,
            )

            st.success("Task plan generated successfully!")
            st.markdown(response.text)

        except Exception as error:
            st.error(f"Error generating task plan: {error}")