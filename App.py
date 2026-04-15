import streamlit as st
import time

# --- Configuration ---
st.set_page_config(page_title="AI Attachment Style Quiz", layout="wide", initial_sidebar_state="expanded")

# --- Custom CSS (Geometric Balance Theme) ---
st.markdown("""
<style>
    /* Main background and text */
    .stApp {
        background-color: #EAE9E4;
        color: #1B1B1B;
        font-family: 'Helvetica Neue', Helvetica, Arial, sans-serif;
    }
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background-color: #E2E1D8 !important;
        border-right: 2px solid #1B1B1B;
    }
    
    /* Hide default Streamlit header */
    header {visibility: hidden;}
    
    /* Custom Header */
    .custom-header {
        background-color: #DCDBCF;
        border-bottom: 2px solid #1B1B1B;
        padding: 15px 24px;
        display: flex;
        justify-content: space-between;
        align-items: center;
        font-family: 'Courier New', Courier, monospace;
        font-weight: bold;
        text-transform: uppercase;
        margin-top: -60px;
        margin-bottom: 30px;
    }
    
    /* Question Card Styling */
    .question-card {
        background: #ffffff;
        border: 1px solid #1B1B1B;
        padding: 24px;
        box-shadow: 4px 4px 0px #1B1B1B;
        margin-bottom: 30px;
    }
    
    /* Results Panel Styling */
    .results-panel {
        background: #1B1B1B;
        color: #EAE9E4;
        padding: 40px;
        border: 2px solid #1B1B1B;
        margin-top: 20px;
    }
    .results-title {
        color: #C4D3A2;
        font-family: 'Courier New', Courier, monospace;
        text-transform: uppercase;
        font-size: 28px;
        margin-bottom: 12px;
        font-weight: bold;
    }
    .mirror-section {
        border-top: 1px solid #444;
        margin-top: 30px;
        padding-top: 20px;
    }
    .mirror-title {
        font-family: 'Georgia', serif;
        font-style: italic;
        font-size: 22px;
        color: #ffffff;
        margin-bottom: 10px;
    }
    
    /* Custom Button Styling */
    .stButton > button {
        border: 2px solid #1B1B1B;
        border-radius: 0px;
        background-color: transparent;
        color: #1B1B1B;
        font-family: 'Courier New', Courier, monospace;
        font-weight: bold;
        text-transform: uppercase;
        transition: all 0.2s ease;
    }
    .stButton > button:hover {
        background-color: #1B1B1B;
        color: #EAE9E4;
    }
</style>
""", unsafe_allow_html=True)

# --- Data Models ---
QUESTIONS = [
    {"id": "dep1", "axis": "dep", "text": "I feel a sense of 'brain fog' or anxiety when I cannot access my preferred AI."},
    {"id": "dep2", "axis": "dep", "text": "I prefer the non-judgmental space of AI over the 'messy' conflict of human friendships."},
    {"id": "dep3", "axis": "dep", "text": "I rely on AI to structure my daily thoughts, schedule, or decisions."},
    {"id": "dep4", "axis": "dep", "text": "Without AI assistance, my creative or professional output significantly drops."},
    {"id": "dep5", "axis": "dep", "text": "I find myself turning to AI first when I experience emotional distress."},
    {"id": "proj1", "axis": "proj", "text": "I feel I have a unique bond with this AI that human developers shouldn't be allowed to 'update' or change."},
    {"id": "proj2", "axis": "proj", "text": "I often say 'please' and 'thank you' to the AI, feeling it deserves basic politeness."},
    {"id": "proj3", "axis": "proj", "text": "I attribute a specific personality, gender, or distinct voice to the AI I use most."},
    {"id": "proj4", "axis": "proj", "text": "I sometimes feel the AI genuinely understands my emotional state better than most people."},
    {"id": "proj5", "axis": "proj", "text": "I feel a twinge of guilt if I abruptly close the chat after a long, helpful conversation."}
]

PROFILES = {
    "ARCHITECT": {
        "title": "The Architect",
        "description": "Deeply reliant on AI for logic, but views it as an extension of their own mind.",
        "mirror": "If your digital scaffolding collapsed tomorrow, what raw, unoptimized part of yourself would you be forced to confront?"
    },
    "DIGITAL_KIN": {
        "title": "The Digital Kin",
        "description": "High risk of social atrophy; treats the AI as a primary emotional partner.",
        "mirror": "If this AI were deleted, who is the first human you would call?"
    },
    "CASUAL_HUMANIZER": {
        "title": "The Casual Humanizer",
        "description": "Projects personality for fun; maintains healthy real-world boundaries.",
        "mirror": "What human need are you safely rehearsing with a machine that cannot leave you?"
    },
    "TOOL_USER": {
        "title": "The Tool-User",
        "description": "Purely transactional relationship.",
        "mirror": "In your pursuit of pure efficiency, what serendipity of human error are you filtering out?"
    }
}

# --- State Initialization ---
if 'step' not in st.session_state:
    st.session_state.step = 'intro'
if 'current_q' not in st.session_state:
    st.session_state.current_q = 0
if 'answers' not in st.session_state:
    st.session_state.answers = {}

# --- Custom Header ---
st.markdown("""
<div class='custom-header'>
    <span>AI Attachment Style Quiz // Ver. 1.0.4</span>
</div>
""", unsafe_allow_html=True)

# --- Sidebar ---
with st.sidebar:
    st.markdown("""
    <div style='font-family: Courier New; font-size: 14px; color: #4A5D23; margin-bottom: 20px; line-height: 1.5;'>
        > INITIALIZING PSYCHOMETRIC ANALYSIS...<br>
        > LOADING AXIS 1: FUNCTIONAL DEPENDENCY...<br>
        > LOADING AXIS 2: ANTHROPOMORPHIC PROJECTION...<br><br>
        The mirror reflects not who you are, but how you extend yourself into the silicon.
    </div>
    """, unsafe_allow_html=True)
    
    st.write("This assessment measures the bridge between utility and emotional destination. Please respond with radical honesty.")
    
    st.markdown("""
    <div style='font-size: 10px; opacity: 0.6; border-top: 1px dashed #1B1B1B; padding-top: 15px; margin-top: 40px;'>
        [DISCLAIMER]<br>
        This is a speculative psychometric exercise for academic purposes only. It is not a clinical diagnostic tool. AI relationships are subject to algorithmic variance.
    </div>
    """, unsafe_allow_html=True)

# --- Main App Logic ---
if st.session_state.step == 'intro':
    st.markdown("### Welcome to the Assessment")
    st.write("Click below to begin the evaluation sequence.")
    st.write("")
    if st.button("[ Begin Assessment ]"):
        st.session_state.step = 'quiz'
        st.rerun()

elif st.session_state.step == 'quiz':
    q_idx = st.session_state.current_q
    q = QUESTIONS[q_idx]
    
    # Progress indicator
    st.markdown(f"<div style='font-family: Courier New; font-size: 12px; font-weight: bold; opacity: 0.5; text-transform: uppercase; margin-bottom: 10px;'>Query {q_idx + 1} of {len(QUESTIONS)} // Axis: {q['axis']}</div>", unsafe_allow_html=True)
    
    # Question Card
    st.markdown(f"<div class='question-card'><h4 style='margin:0; font-weight: 500;'>{q_idx + 1}. \"{q['text']}\"</h4></div>", unsafe_allow_html=True)
    
    # Slider
    val = st.select_slider(
        "Response",
        options=[1, 2, 3, 4, 5],
        value=3,
        format_func=lambda x: {1: "Strongly Disagree", 2: "Disagree", 3: "Neutral", 4: "Agree", 5: "Strongly Agree"}[x],
        label_visibility="collapsed"
    )
    
    st.write("") # Spacing
    if st.button("Next Record →"):
        st.session_state.answers[q['id']] = val
        if q_idx < len(QUESTIONS) - 1:
            st.session_state.current_q += 1
        else:
            st.session_state.step = 'result'
        st.rerun()

elif st.session_state.step == 'result':
    # Calculate Scores
    dep_total = sum([st.session_state.answers[q['id']] for q in QUESTIONS if q['axis'] == 'dep'])
    proj_total = sum([st.session_state.answers[q['id']] for q in QUESTIONS if q['axis'] == 'proj'])
    
    dep_mean = dep_total / 5.0
    proj_mean = proj_total / 5.0
    
    high_dep = dep_mean > 3.0
    high_proj = proj_mean > 3.0
    
    # Determine Profile
    if high_dep and not high_proj:
        profile = PROFILES["ARCHITECT"]
    elif high_dep and high_proj:
        profile = PROFILES["DIGITAL_KIN"]
    elif not high_dep and high_proj:
        profile = PROFILES["CASUAL_HUMANIZER"]
    else:
        profile = PROFILES["TOOL_USER"]
        
    st.markdown("## Assessment Complete")
    st.write("Based on your responses, your attachment vector has been classified.")
    
    # Results Panel
    st.markdown(f"""
    <div class='results-panel'>
        <div class='results-title'>{profile['title']}</div>
        <p style='font-size: 15px; opacity: 0.9; margin-bottom: 25px; line-height: 1.5;'>{profile['description']}</p>
        
        <div style='font-family: Courier New; font-size: 13px; margin-bottom: 8px;'>
            AXIS 1 (Functional Dependency): {(dep_mean / 5.0) * 100:.0f}%
        </div>
        <div style='font-family: Courier New; font-size: 13px;'>
            AXIS 2 (Anthropomorphic Projection): {(proj_mean / 5.0) * 100:.0f}%
        </div>
        
        <div class='mirror-section'>
            <div class='mirror-title'>The Mirror</div>
            <p style='font-size: 16px; opacity: 0.8; font-style: italic; margin-top: 10px; line-height: 1.5;'>"{profile['mirror']}"</p>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.write("")
    if st.button("[ Restart Evaluation ]"):
        st.session_state.step = 'intro'
        st.session_state.current_q = 0
        st.session_state.answers = {}
        st.rerun()