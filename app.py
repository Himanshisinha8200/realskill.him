
import streamlit as st
from engine import ask

# ==========================================
# LUMINA AI — DREAMY & COLOURFUL INTERFACE
# ==========================================

st.set_page_config(
    page_title="Lumina AI | Learn Beautifully",
    page_icon="🦋",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- CUSTOM CSS ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@500;600;700&display=swap');

:root {
    --pink: #F7C9DC;
    --purple: #DCD0FA;
    --peach: #FFE0CB;
    --mint: #CDEFE0;
    --blue: #D7E8FF;
    --ink: #43354F;
    --muted: #796B86;
}

.stApp {
    background:
        radial-gradient(ellipse at 0% 0%, #FFE5F0 0%, transparent 28%),
        radial-gradient(ellipse at 100% 15%, #E8DEFF 0%, transparent 30%),
        radial-gradient(ellipse at 0% 85%, #DDF6E9 0%, transparent 25%),
        #FFFAFD;
    color: var(--ink);
    font-family: 'DM Sans', sans-serif;
}

[data-testid="stHeader"] {
    background: transparent;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #F5E7FF, #FFEAF1 55%, #E4F7EE);
    border-right: 1px solid #E7D8EF;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #684B82;
    font-family: 'Playfair Display', serif;
}

.main .block-container {
    max-width: 1250px;
    padding-top: 1.7rem;
    padding-bottom: 3rem;
}

h1, h2, h3 {
    font-family: 'Playfair Display', serif !important;
    color: #694D84;
}

p, label, li {
    line-height: 1.65;
}

.hero {
    background: linear-gradient(
        115deg,
        #FFE0EB 0%,
        #E9DEFF 38%,
        #FFE9D9 70%,
        #DDF5E8 100%
    );
    border: 1px solid #E5CFEA;
    border-radius: 28px;
    padding: 35px 28px;
    text-align: center;
    box-shadow: 0 12px 35px rgba(125, 83, 142, 0.10);
}

.hero .eyebrow {
    color: #9A6598;
    font-size: 0.76rem;
    letter-spacing: 4px;
    font-weight: 700;
    text-transform: uppercase;
}

.hero h1 {
    font-size: clamp(2.5rem, 5vw, 4rem);
    color: #714F8C;
    margin: 10px 0;
    letter-spacing: -1px;
}

.hero p {
    color: #685674;
    font-size: 1rem;
    margin-bottom: 5px;
}

.hero .butterflies {
    font-size: 1.5rem;
    letter-spacing: 10px;
}

.section-title {
    font-family: 'Playfair Display', serif;
    font-size: 1.65rem;
    font-weight: 600;
    color: #694D84;
    margin: 18px 0 12px;
}

.feature {
    border-radius: 21px;
    padding: 19px;
    min-height: 155px;
    border: 1px solid #FFFFFF;
    box-shadow: 0 6px 20px rgba(80, 55, 100, 0.07);
}

.feature .emoji {
    font-size: 2rem;
}

.feature h3 {
    font-family: 'DM Sans', sans-serif !important;
    font-size: 1.05rem;
    margin: 9px 0 5px;
}

.feature p {
    color: #675A71;
    font-size: 0.86rem;
    margin: 0;
}

.pink { background: linear-gradient(140deg, #FFF0F6, #F9D5E6); }
.purple { background: linear-gradient(140deg, #F4EFFF, #E2D7FF); }
.peach { background: linear-gradient(140deg, #FFF4E9, #FFDFC9); }
.mint { background: linear-gradient(140deg, #EEFBF4, #D3F0E1); }
.blue { background: linear-gradient(140deg, #EEF6FF, #D7E8FF); }

div[data-baseweb="select"] > div,
div[data-baseweb="input"] > div,
div[data-baseweb="textarea"] > div {
    border-radius: 12px;
    border-color: #DCCCE8;
    background: #FFFFFF;
}

.stTextInput label,
.stSelectbox label,
.stSlider label {
    color: #694D84 !important;
    font-weight: 600 !important;
}

.stButton > button,
.stFormSubmitButton > button {
    background: linear-gradient(100deg, #C77AB5, #9476D4, #7DAFD4);
    color: white !important;
    border: 0;
    border-radius: 13px;
    min-height: 46px;
    font-weight: 700;
    box-shadow: 0 5px 15px rgba(137, 100, 180, 0.17);
    transition: 0.2s ease;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
    filter: brightness(1.05);
    transform: translateY(-2px);
    box-shadow: 0 8px 18px rgba(137, 100, 180, 0.22);
}

.stTabs [data-baseweb="tab-list"] {
    gap: 7px;
    background: #F3ECFA;
    padding: 7px;
    border-radius: 14px;
}

.stTabs [data-baseweb="tab"] {
    border-radius: 9px;
    color: #684B82;
}

.stTabs [aria-selected="true"] {
    background: #9476D4 !important;
    color: white !important;
}

div[data-testid="stExpander"] {
    border: 1px solid #E8D9F0;
    border-radius: 13px;
    background: #FFFFFFC9;
}

div[data-testid="stForm"] {
    background: rgba(255,255,255,0.72);
    border: 1px solid #E8D9F0;
    border-radius: 20px;
    padding: 22px;
}

hr {
    border-color: #E7D9EE;
}

.footer {
    text-align: center;
    padding: 20px 5px;
    color: #8A7898;
    font-size: 0.85rem;
}

@media (max-width: 700px) {
    .hero { padding: 24px 15px; }
    .hero .eyebrow { letter-spacing: 2px; }
}
</style>
""", unsafe_allow_html=True)


# ---------- SIDEBAR ----------
with st.sidebar:
    st.markdown("""
    <div style="text-align:center; padding:12px 0 20px;">
        <div style="font-size:3.2rem;">🦋</div>
        <h1 style="font-size:2.1rem; margin:0;">Lumina AI</h1>
        <p style="color:#806990; font-size:0.85rem;">
            YOUR LITTLE LEARNING WORLD
        </p>
        <div style="color:#BD8DC5;">✦ ─── ❀ ─── ✦</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 🎀 Personalise your learning")

    level = st.selectbox(
        "📚 Learning level",
        ["Beginner", "Intermediate", "Advanced"]
    )

    language = st.selectbox(
        "🌍 Preferred language",
        ["English", "Hindi", "Hinglish"]
    )

    temperature = st.slider(
        "✨ Creativity",
        min_value=0.0,
        max_value=1.0,
        value=0.3,
        step=0.1,
        help="Controls the creativity setting sent to your AI engine."
    )

    st.markdown("---")
    st.markdown("### 🌷 A note for you")
    st.markdown(
        "Little steps lead to lovely discoveries. "
        "Keep learning and let your curiosity bloom! ✨"
    )

    st.markdown("---")
    st.caption("Made with ♡ and a little magic")


# ---------- HERO ----------
st.markdown("""
<div class="hero">
    <div class="eyebrow">✧ your next little adventure begins here ✧</div>
    <div class="butterflies">🦋 ✨ 🌷</div>
    <h1>Lumina AI</h1>
    <p>A dreamy little space to learn, explore and grow.</p>
    <p>Beautiful explanations. Brilliant ideas. Endless possibilities.</p>
</div>
""", unsafe_allow_html=True)

st.write("")


# ---------- FEATURE CARDS ----------
st.markdown(
    '<div class="section-title">Your world of learning 🌈</div>',
    unsafe_allow_html=True
)

columns = st.columns(4)

features = [
    ("pink", "📖", "Easy learning", "Understand topics, one step at a time."),
    ("purple", "🦋", "Real examples", "See how concepts work in real life."),
    ("peach", "📝", "Fun practice", "Challenge yourself with MCQs."),
    ("mint", "🌍", "Your language", "Learn in the language you prefer.")
]

for col, item in zip(columns, features):
    colour, emoji, title, description = item

    with col:
        st.markdown(f"""
        <div class="feature {colour}">
            <div class="emoji">{emoji}</div>
            <h3>{title}</h3>
            <p>{description}</p>
        </div>
        """, unsafe_allow_html=True)

st.write("")


# ---------- LESSON GENERATOR ----------
st.markdown(
    '<div class="section-title">What shall we learn today? 🌸</div>',
    unsafe_allow_html=True
)

with st.form("lumina_lesson_form"):
    topic = st.text_input(
        "Enter your topic",
        placeholder="Try Python, Artificial Intelligence, DBMS..."
    )

    st.caption(
        f"📚 {level}  ·  🌍 {language}  ·  ✨ Creativity: {temperature}"
    )

    submitted = st.form_submit_button(
        "🦋 Create My Lesson",
        use_container_width=True
    )


# ---------- AI LESSON ----------
if submitted:
    if not topic.strip():
        st.warning("🌷 Please enter a topic to begin.")
    else:
        role = f"""
You are Lumina AI, a friendly and knowledgeable AI tutor.

Teach the learner about the requested topic.
Learning level: {level}
Output language: {language}
Creativity setting: {temperature}

Use clear headings, simple explanations, accurate information,
practical examples and a warm, encouraging tone.
Follow the requested language throughout.
"""

        prompt = f"""
Teach the topic: {topic.strip()}

Create a complete lesson with these sections:

1. Introduction
2. Simple explanation suitable for the {level} level
3. Important concepts and definitions
4. At least three relevant real-world examples
5. Practical applications
6. Five MCQs with four options each (A, B, C, D)
7. Answer key with correct answers and brief explanations
8. Quick revision summary

Write in {language}.
Use Markdown headings and bullet points.
Keep the lesson clear, accurate and useful for revision.
Do not reveal answers immediately after each MCQ.
"""

        with st.spinner("✨ Sprinkling a little learning magic..."):
            try:
                response = ask(
                    role,
                    prompt,
                    temperature=temperature
                )

                if response:
                    st.session_state["lumina_response"] = response
                    st.session_state["lumina_topic"] = topic.strip()
                else:
                    st.warning(
                        "The AI returned an empty response. Please try again."
                    )

            except TypeError:
                st.error(
                    "The ask() function may not accept the temperature "
                    "argument. Check the function definition in engine.py."
                )
            except Exception as e:
                st.error(f"Unable to generate the lesson: {e}")


# ---------- RESULTS ----------
if "lumina_response" in st.session_state:
    st.markdown("---")

    st.markdown(
        f'<div class="section-title">🌷 '
        f'{st.session_state["lumina_topic"]}</div>',
        unsafe_allow_html=True
    )

    st.success("Your learning adventure is ready! 💗")

    lesson_tab, tips_tab = st.tabs([
        "📖 Your lesson",
        "🦋 Study inspiration"
    ])

    with lesson_tab:
        st.markdown(st.session_state["lumina_response"])

        st.download_button(
            "📥 Download your lesson",
            data=st.session_state["lumina_response"],
            file_name="lumina_ai_lesson.txt",
            mime="text/plain",
            use_container_width=True
        )

    with tips_tab:
        st.markdown("""
        ### 🌈 Your little study ritual

        **📖 Read:** Understand the topic before memorising it.

        **💡 Explore:** Think of your own real-world examples.

        **📝 Practise:** Answer all five MCQs before checking the key.

        **🌷 Revise:** Review the summary and revisit difficult concepts.
        """)


# ---------- FOOTER ----------
st.markdown("---")
st.markdown("""
<div class="footer">
    🦋 ✧ 🌷 ✧ 🦋<br>
    <b>Lumina AI</b><br>
    Where curiosity blooms and learning feels magical.
</div>
""", unsafe_allow_html=True)
