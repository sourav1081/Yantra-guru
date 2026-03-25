import streamlit as st
import google.generativeai as genai
import random

# --- PAGE SETUP & UI DESIGN ---
st.set_page_config(page_title="Yantra Guru - Private SaaS", page_icon="⚙️", layout="centered")

# Custom CSS for the Cinematic Dark Theme & Glassmorphism
st.markdown("""
    <style>
    .stApp {
        background-color: #0d0f12;
        background-image: radial-gradient(circle at 50% 0%, #1f1b13 0%, #0d0f12 70%);
        color: white;
    }
    div.stButton > button:first-child {
        background: linear-gradient(90deg, #d97706, #f59e0b);
        color: black;
        font-weight: bold;
        border: none;
        padding: 10px 24px;
        border-radius: 8px;
        width: 100%;
        font-size: 18px;
    }
    div.stButton > button:first-child:hover {
        transform: scale(1.02);
        box-shadow: 0 0 15px rgba(245, 158, 11, 0.5);
    }
    .glass-card {
        background: rgba(255, 255, 255, 0.05);
        padding: 20px;
        border-radius: 10px;
        border: 1px solid rgba(245, 158, 11, 0.3);
        margin-bottom: 20px;
    }
    </style>
""", unsafe_allow_html=True)

st.markdown("<h1 style='text-align: center; color: #f59e0b;'>⚙️ YANTRA GURU</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align: center; color: #a1a1aa;'>The Versatile Lens - AI Automated Workspace</p>", unsafe_allow_html=True)

# --- USER INPUTS ---
with st.container():
    st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
    
    # Enter your Google API Key here (Later we will hide this for your customers)
    api_key = st.text_input("🔑 Enter Google AI Studio API Key:", type="password")
    
    duration = st.selectbox("⏱️ Choose Video Length:",["15 Seconds (Shorts)", "30 Seconds (Shorts)", "60 Seconds (Shorts)", "2 Minutes (Long Form)"])
    
    st.markdown("</div>", unsafe_allow_html=True)

# --- THE AI BRAIN (PROMPT MATRIX) ---
elements =["Acoustic Levitation (Sound Waves)", "Heavy Magnetic Repulsion", "Geothermal Steam Pressure", "Light Refraction & Mirrors", "Toxic Botanical Gas", "Clockwork Gears & Counterweights"]
purposes =["Destroying Forts", "Assassination", "Mass Healing", "Flying/Gliding", "Sinking Enemy Ships", "Creating Illusions/Holograms"]

if st.button("📚 Consult The Guru (Generate New Idea)"):
    if not api_key:
        st.error("⚠️ Please enter your Google API Key to connect to the Vedas.")
    else:
        with st.spinner('Consulting Ancient Texts... Generating unique Cinematic Script...'):
            try:
                # Connect to Google Gemini 1.5 Pro
                genai.configure(api_key=api_key)
                model = genai.GenerativeModel('gemini-1.5-pro')
                
                # Pick random combinations so it NEVER repeats
                random_element = random.choice(elements)
                random_purpose = random.choice(purposes)
                
                system_prompt = f"""
                You are an elite YouTube Scriptwriter and Ancient Mechanical Engineer for the channel 'The Versatile Lens'.
                Generate a {duration} YouTube video script about a FICTIONAL but scientifically plausible Ancient Indian Machine.
                
                CRITICAL RULES:
                1. DO NOT mention basic fire arrows or Agni Prahar. 
                2. You MUST base this machine on this Power Source: {random_element}
                3. You MUST base this machine on this Purpose: {random_purpose}
                
                Output EXACTLY in this format (Use Markdown):
                ### ⚙️ Machine Name: [Sanskrit Name]
                **Use-Case:** [What it does]
                
                ### 🎬 Scene 1: The Shocking Hook (0-5s)
                **Visual:**[Describe an epic, shocking cinematic opening shot]
                **Guruji Hook (HINDI):**[Loud, shocking first line to stop scrolling]
                **Sound/Video FX:** [Cinematic effects like 'Bass drop, camera shake']
                
                ### 🎬 Scene 2: The Engineering (5s-End)
                **Visual:**[Describe how the gears/magnets/steam physically works]
                **Guruji Explanation (HINDI):**[Guruji explaining the science in an authoritative tone]
                
                ### 🖼️ AI Image Prompts (English)[Provide 3 highly detailed, hyper-realistic Midjourney/Leonardo prompts for this machine. Include: 'muscular ancient Indian Guruji with long white beard, cinematic lighting, 8k']
                """
                
                # Get response
                response = model.generate_content(system_prompt)
                
                # Display output
                st.success("✨ New Discovery Made!")
                st.markdown("<div class='glass-card'>", unsafe_allow_html=True)
                st.markdown(response.text)
                st.markdown("</div>", unsafe_allow_html=True)
                
            except Exception as e:
                st.error(f"Error connecting to AI: {e}")
