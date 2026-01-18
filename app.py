import streamlit as st

# -------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------
st.set_page_config(
    page_title="FarmQuest – Agri & Food Tech",
    page_icon="🌾",
    layout="centered"
)

# -------------------------------------------------
# SIDEBAR SETTINGS
# -------------------------------------------------
st.sidebar.title("⚙️ Settings")

language = st.sidebar.selectbox(
    "🌐 Language / மொழி",
    ["English", "தமிழ்"]
)

mode = st.sidebar.radio(
    "🌓 Display Mode",
    ["Day Mode", "Night Mode"]
)

# -------------------------------------------------
# THEME (DAY / NIGHT)
# -------------------------------------------------
if mode == "Day Mode":
    st.markdown("""
        <style>
        .stApp {
            background-image: url("https://images.unsplash.com/photo-1501004318641-b39e6451bec6");
            background-size: cover;
            background-attachment: fixed;
        }
        </style>
    """, unsafe_allow_html=True)
else:
    st.markdown("""
        <style>
        .stApp {
            background-color: #0e1117;
            color: white;
        }
        </style>
    """, unsafe_allow_html=True)

# -------------------------------------------------
# LANGUAGE CONTENT
# -------------------------------------------------
if language == "English":
    TITLE = "🌱 FarmQuest – Agriculture & Food Technology Guide"
    SUBTITLE = "Crop • Water • Soil • Climate • Rural Development"

    PROBLEM = """
    • Farmers lack scientific crop information  
    • Wrong crop selection causes loss  
    • Improper irrigation wastes water  
    • Beginners fear farming due to lack of guidance  
    """

    SOLUTION = """
    • One platform for agriculture & food technology  
    • Crop-wise water, soil & climate info  
    • Beginner-friendly farming guide  
    • Supports rural development & sustainability  
    """

else:
    TITLE = "🌱 FarmQuest – வேளாண்மை மற்றும் உணவு தொழில்நுட்ப வழிகாட்டி"
    SUBTITLE = "பயிர் • நீர் • மண் • காலநிலை • ஊரக வளர்ச்சி"

    PROBLEM = """
    • விவசாயிகளுக்கு அறிவியல் தகவல் குறைவு  
    • தவறான பயிர் தேர்வு காரணமாக இழப்பு  
    • நீர் வீணாகும்  
    • தொடக்க நிலை விவசாயிகளுக்கு பயம்  
    """

    SOLUTION = """
    • ஒருங்கிணைந்த வேளாண்மை தளம்  
    • பயிர் வாரியான தகவல்கள்  
    • தொடக்க நிலை விவசாயிகளுக்கு வழிகாட்டி  
    • ஊரக வளர்ச்சி மற்றும் நிலைத்தன்மை  
    """

# -------------------------------------------------
# MAIN TITLE
# -------------------------------------------------
st.title(TITLE)
st.subheader(SUBTITLE)
st.markdown("---")

# -------------------------------------------------
# WELCOME SECTION
# -------------------------------------------------
st.markdown("""
## 🌾 Welcome to Farming!

Farming is not just a profession – it is the **backbone of our nation** 🇮🇳  
Even if you are a **beginner**, don’t worry.  
FarmQuest will guide you **step-by-step** 🌱
""")

# -------------------------------------------------
# PROBLEM & SOLUTION
# -------------------------------------------------
st.header("❗ Problem Statement")
st.write(PROBLEM)

st.markdown("---")
st.header("💡 Proposed Solution")
st.write(SOLUTION)

# -------------------------------------------------
# TABS
# -------------------------------------------------
tab1, tab2 = st.tabs(["🌾 Crop Information", "📘 Beginner Farming Guide"])

# -------------------------------------------------
# CROP DATA
# -------------------------------------------------
crop_data = {
    "Paddy": {
        "water": "1200 – 1500 mm",
        "soil": "Clay loam (pH 5.5 – 7.5)",
        "climate": "20 – 35 °C",
        "food": "Rice milling, Parboiled rice"
    },
    "Maize": {
        "water": "500 – 800 mm",
        "soil": "Loamy soil",
        "climate": "18 – 27 °C",
        "food": "Corn flakes, Starch"
    },
    "Banana": {
        "water": "1800 – 2000 mm",
        "soil": "Rich loamy soil",
        "climate": "15 – 35 °C",
        "food": "Banana chips, Banana powder"
    }
}

# -------------------------------------------------
# TAB 1 – CROP INFO
# -------------------------------------------------
with tab1:
    st.subheader("🌾 Crop Selection")
    crop = st.selectbox("Select Crop", crop_data.keys())

    st.success(f"💧 Water Requirement: {crop_data[crop]['water']}")
    st.info(f"🌱 Soil Requirement: {crop_data[crop]['soil']}")
    st.warning(f"☀️ Climate Requirement: {crop_data[crop]['climate']}")

    st.markdown("### 🏭 Food Technology Application")
    st.write(crop_data[crop]["food"])

# -------------------------------------------------
# TAB 2 – BEGINNER GUIDE
# -------------------------------------------------
with tab2:
    st.subheader("📘 Beginner Farming Guide")

    st.markdown("""
    ### 🌱 Step 1: Know Your Land
    • Identify soil type  
    • Check water availability  
    • Observe sunlight  

    ### 🌾 Step 2: Choose Right Crop
    • Prefer seasonal crops  
    • Start with small area  
    • Learn from local farmers  

    ### 💧 Step 3: Water Management
    • Avoid over-watering  
    • Use drip irrigation  
    • Water morning or evening  

    ### 🌿 Step 4: Natural Farming
    • Use compost & cow dung  
    • Neem oil for pest control  
    • Reduce chemical fertilizers  

    ### 🧺 Step 5: Harvest & Storage
    • Harvest at right time  
    • Store in dry place  
    • Learn food processing  

    🌟 **Every farmer was once a beginner!**
    """)

    st.markdown("""
    ### ✅ Do’s
    • Soil testing  
    • Crop rotation  
    • Use organic manure  

    ### ❌ Don’ts
    • Don’t waste water  
    • Don’t overuse chemicals  
    • Don’t give up early  
    """)

# -------------------------------------------------
# GOVERNMENT SUPPORT
# -------------------------------------------------
st.markdown("---")
st.header("🤝 Government & Rural Development Support")

st.markdown("""
• PM Kisan Scheme  
• Crop Insurance (PMFBY)  
• Drip irrigation subsidy  
• Organic farming schemes  
• Free farmer training programs  
""")

# -------------------------------------------------
# IMPACT & BENEFITS
# -------------------------------------------------
st.markdown("---")
st.header("📈 Impact & Benefits")

st.markdown("""
✔ Reduces crop failure  
✔ Improves water management  
✔ Encourages scientific farming  
✔ Supports beginners  
✔ Promotes rural development  
""")

# -------------------------------------------------
# FOOTER
# -------------------------------------------------
st.markdown("---")
st.caption("🌾 FarmQuest | Python • Streamlit | Hackathon Project")