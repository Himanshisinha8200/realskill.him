
import streamlit as st
from engine import ask

st.set_page_config(
    page_title="Smart AI Learning System",
    page_icon="📚",
    layout="centered"
)

st.title("📚 Smart AI Learning System")
st.subheader("Your Personal AI Tutor")
st.write("Learn any topic in your preferred language!")

st.divider()

topic = st.text_input(
    "📖 Enter your topic",
    placeholder="Example: Python, CSS, Artificial Intelligence"
)

level = st.selectbox(
    "🎯 Select Learning Level",
    ["Beginner", "Intermediate", "Advanced"]
)

language = st.selectbox(
    "🌐 Select Language",
    ["English", "Hindi", "Hinglish"]
)

temperature = st.slider(
    "🌡️ AI Creativity",
    min_value=0.0,
    max_value=1.0,
    value=0.3,
    step=0.1
)

if st.button("🚀 Start Learning", use_container_width=True):

    if not topic.strip():
        st.warning("Please enter a topic first.")

    else:
        role = """
        You are an intelligent AI learning assistant.
        Teach clearly according to the selected level and language.
        """

        prompt = f"""
        Teach the topic: {topic}

        Learning Level: {level}
        Output Language: {language}
        Creativity Temperature: {temperature}

        Include these sections:

        1. Introduction
        2. Simple Explanation
        3. Important Concepts
        4. Real-World Examples
        5. Practical Applications
        6. Five MCQs with four options each
        7. Correct Answers with explanations
        8. Short Summary

        Use simple language and clear headings.
        Follow the selected learning level and language strictly.
        """

        with st.spinner("🤖 AI is preparing your lesson..."):
            try:
                response = ask(
                    role,
                    prompt,
                    temperature=temperature
                )

                st.success("Lesson generated successfully!")

                st.subheader("📘 Your Lesson")
                st.markdown(response)

            except Exception as e:
                st.error(f"Error: {e}")
