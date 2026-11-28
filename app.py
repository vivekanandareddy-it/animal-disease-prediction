import streamlit as st
import pandas as pd
import joblib

# =====================================================
# PAGE CONFIG
# =====================================================
st.set_page_config(
    page_title="VetSense | Animal Disease Prediction",
    page_icon="🐾",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# =====================================================
# LOAD MODEL & ENCODER (cached)
# =====================================================
@st.cache_resource
def load_artifacts():
    model = joblib.load("animal_disease_prediction.pkl")
    encoder = joblib.load("ordinal_encoder.pkl")
    return model, encoder

model, encoder = load_artifacts()

# =====================================================
# GLOBAL CSS  (website-style look)
# =====================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700;800&display=swap');

:root{
    --ink:#10302B;
    --teal:#0F766E;
    --teal-dark:#0B5750;
    --mint:#E6F4F1;
    --sand:#F7F5F0;
    --coral:#F0714D;
    --muted:#5E716D;
    --line:#DCE6E3;
    --edge:#B8C9C5;
}

html, body, [class*="css"], .stApp{ font-family:'Poppins',sans-serif; color:var(--ink); }
.stApp{ background:var(--sand); }

/* hide default streamlit chrome */
#MainMenu, footer, header[data-testid="stHeader"]{ visibility:hidden; height:0; }
[data-testid="stSidebar"]{ display:none; }
.block-container{ padding-top:1rem; padding-bottom:0; max-width:1200px; }

/* ---------- NAVBAR (radio styled as top menu) ---------- */
.brand{ font-size:26px; font-weight:800; color:var(--teal); padding-top:6px; }
.brand span{ color:var(--coral); }
div[role="radiogroup"]{ gap:8px; justify-content:flex-end; }
div[role="radiogroup"] > label{
    background:#fff; padding:9px 20px; border-radius:999px;
    border:1.5px solid var(--edge); cursor:pointer; transition:.2s;
}
div[role="radiogroup"] > label:hover{ background:var(--mint); border-color:var(--teal); }
div[role="radiogroup"] > label > div:first-child{ display:none; }
div[role="radiogroup"] > label p{
    font-weight:600; font-size:15px; margin:0; color:var(--ink) !important;
}
div[role="radiogroup"] > label:has(input:checked){
    background:var(--teal); border-color:var(--teal);
}
div[role="radiogroup"] > label:has(input:checked) p{ color:#fff !important; font-weight:700; }

/* ---------- HERO ---------- */
.hero{
    background:linear-gradient(135deg,var(--teal-dark),var(--teal) 60%,#14948A);
    border-radius:28px; padding:70px 60px; color:#fff; margin-top:14px;
}
.hero h1{ font-size:52px; font-weight:800; line-height:1.15; margin:0 0 16px 0; color:#fff; }
.hero p{ font-size:18px; max-width:560px; opacity:.92; line-height:1.7; color:#fff; }
.hero-badge{
    display:inline-block; background:rgba(255,255,255,.16); padding:6px 16px;
    border-radius:999px; font-size:13px; margin-bottom:18px; color:#fff;
}

/* ---------- SECTIONS & CARDS ---------- */
.section-title{ font-size:34px; font-weight:700; text-align:center; margin:60px 0 6px; color:var(--ink); }
.section-sub{ text-align:center; color:var(--muted); margin-bottom:34px; }
.card{
    background:#fff; border:1px solid var(--line); border-radius:20px;
    padding:28px; height:100%; transition:.25s;
}
.card:hover{ transform:translateY(-4px); box-shadow:0 14px 30px rgba(15,118,110,.12); }
.card .icon{
    width:52px; height:52px; border-radius:14px; background:var(--mint);
    display:flex; align-items:center; justify-content:center; font-size:26px; margin-bottom:14px;
}
.card h4{ margin:0 0 8px; font-size:18px; font-weight:600; color:var(--ink); }
.card p{ color:var(--muted); font-size:14.5px; line-height:1.65; margin:0; }

.stat{ background:#fff; border:1px solid var(--line); border-radius:20px; padding:26px; text-align:center; }
.stat b{ display:block; font-size:34px; color:var(--teal); font-weight:800; }
.stat span{ color:var(--muted); font-size:14px; }

/* ---------- PAGE HEADER ---------- */
.page-head{ padding:46px 0 10px; }
.page-head h2{ font-size:38px; font-weight:800; margin:0; color:var(--ink); }
.page-head p{ color:var(--muted); font-size:16px; margin-top:6px; }

/* ---------- PREDICT FORM PANEL ---------- */
div[data-testid="stVerticalBlockBorderWrapper"]:has(.panel-marker){
    background:#fff; border:1px solid var(--line); border-radius:22px; padding:12px 18px;
}

/* ---------- DROPDOWNS (closed state) ---------- */
.stSelectbox label p{ font-weight:600; font-size:14.5px; color:var(--ink) !important; }
div[data-baseweb="select"] > div{
    background:#fff !important; border:1.5px solid var(--edge) !important;
    border-radius:12px; min-height:48px;
}
div[data-baseweb="select"] > div:hover{ border-color:var(--teal) !important; }
div[data-baseweb="select"] > div:focus-within{
    border-color:var(--teal) !important; box-shadow:0 0 0 3px rgba(15,118,110,.18);
}
div[data-baseweb="select"] *{ color:var(--ink) !important; font-size:15px; }
div[data-baseweb="select"] svg{ fill:var(--teal) !important; }

/* ---------- DROPDOWNS (open list) ---------- */
div[data-baseweb="popover"] ul,
div[data-baseweb="popover"] [data-baseweb="menu"]{
    background:#fff !important; border:1px solid var(--edge); border-radius:12px;
}
div[data-baseweb="popover"] li{
    background:#fff !important; color:var(--ink) !important;
    font-size:15px; padding:10px 14px;
}
div[data-baseweb="popover"] li *{ color:inherit !important; }
div[data-baseweb="popover"] li:hover{ background:var(--mint) !important; }
div[data-baseweb="popover"] li[aria-selected="true"]{
    background:var(--teal) !important; color:#fff !important; font-weight:600;
}

/* ---------- BUTTONS ---------- */
.stButton > button, .stFormSubmitButton > button{
    background:var(--teal); color:#fff; border:none; border-radius:14px;
    padding:14px 22px; font-weight:600; font-size:16px; width:100%; transition:.2s;
}
.stButton > button:hover{ background:var(--coral); color:#fff; }

/* ---------- RESULT ---------- */
.result{
    background:linear-gradient(135deg,#fff,var(--mint)); border:2px solid var(--teal);
    border-radius:22px; padding:32px; text-align:center; margin-top:18px;
}
.result small{ color:var(--muted); font-size:14px; }
.result h2{ font-size:36px; font-weight:800; color:var(--teal-dark); margin:6px 0 0; }
.warn{
    background:#FFF4EE; border-left:5px solid var(--coral); padding:14px 18px;
    border-radius:12px; font-size:14px; color:#7A3B26; margin-top:16px;
}

/* ---------- STEPS ---------- */
.step{ display:flex; gap:18px; background:#fff; border:1px solid var(--line);
       border-radius:18px; padding:22px; margin-bottom:14px; }
.step .n{ min-width:44px; height:44px; border-radius:50%; background:var(--teal);
          color:#fff; display:flex; align-items:center; justify-content:center; font-weight:700; }
.step h4{ margin:0 0 4px; font-size:17px; color:var(--ink); }
.step p{ margin:0; color:var(--muted); font-size:14.5px; }

/* ---------- OTHER TEXT ---------- */
.stApp h4{ color:var(--ink); }
[data-testid="stExpander"]{ background:#fff; border:1px solid var(--line); border-radius:14px; }
[data-testid="stExpander"] summary p{ color:var(--ink) !important; font-weight:600; }
[data-testid="stExpander"] [data-testid="stMarkdownContainer"] p{ color:var(--muted); }

/* ---------- FOOTER ---------- */
.footer{
    background:var(--ink); color:#cfe0dc; border-radius:28px 28px 0 0;
    padding:40px; margin-top:70px; text-align:center; font-size:14px;
}
.footer b{ color:#fff; font-size:20px; }
</style>
""", unsafe_allow_html=True)

# =====================================================
# STATE & NAVBAR
# =====================================================
PAGES = ["Home", "Predict", "How it works", "About"]

if "nav_radio" not in st.session_state:
    st.session_state.nav_radio = "Home"
if "history" not in st.session_state:
    st.session_state.history = []

nav_l, nav_r = st.columns([1, 2.2])
with nav_l:
    st.markdown("<div class='brand'>🐾 Vet<span>Sense</span></div>", unsafe_allow_html=True)
with nav_r:
    st.radio(
        "Navigation", PAGES,
        horizontal=True, label_visibility="collapsed", key="nav_radio",
    )

page = st.session_state.nav_radio


def go_to(name):
    st.session_state.nav_radio = name


# =====================================================
# HELPERS
# =====================================================
def footer():
    st.markdown("""
    <div class='footer'>
        <b>🐾 VetSense</b><br><br>
        AI-assisted animal disease screening · Built with Streamlit & Scikit-Learn<br>
        <small>For educational use. Always consult a licensed veterinarian.</small>
    </div>
    """, unsafe_allow_html=True)


def feature_card(icon, title, text):
    return f"""<div class='card'><div class='icon'>{icon}</div>
               <h4>{title}</h4><p>{text}</p></div>"""


# =====================================================
# PAGE 1 — HOME
# =====================================================
def home():
    st.markdown("""
    <div class='hero'>
        <div class='hero-badge'>✨ Machine-learning powered</div>
        <h1>Spot animal diseases<br>from symptoms, fast.</h1>
        <p>Choose the animal, enter up to three symptoms, and get an instant
        prediction from a trained model. Built for farmers, students and vet clinics.</p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")
    st.button("🔍 Start a prediction", key="cta_home",
              on_click=go_to, args=("Predict",))

    # stats
    n_animals = len(encoder.categories_[0])
    n_sym = len(encoder.categories_[1])
    s1, s2, s3, s4 = st.columns(4)
    for col, num, label in [
        (s1, n_animals, "Animals supported"),
        (s2, n_sym, "Symptoms recognised"),
        (s3, "3", "Symptoms per check"),
        (s4, "< 1s", "Prediction time"),
    ]:
        col.markdown(f"<div class='stat'><b>{num}</b><span>{label}</span></div>",
                     unsafe_allow_html=True)

    st.markdown("<div class='section-title'>Why VetSense?</div>"
                "<div class='section-sub'>Simple, quick and easy to use</div>",
                unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    c1.markdown(feature_card("⚡", "Instant results",
                "Get a likely disease in seconds with no sign-up or paperwork."),
                unsafe_allow_html=True)
    c2.markdown(feature_card("🧠", "Trained on real data",
                "A scikit-learn model learned from animal-symptom-disease records."),
                unsafe_allow_html=True)
    c3.markdown(feature_card("🐄", "Many species",
                "Works across livestock, pets and more through one simple form."),
                unsafe_allow_html=True)
    footer()


# =====================================================
# PAGE 2 — PREDICT
# =====================================================
def predict():
    st.markdown("<div class='page-head'><h2>🩺 Disease Prediction</h2>"
                "<p>Select the animal and the three most visible symptoms.</p></div>",
                unsafe_allow_html=True)

    left, right = st.columns([1.4, 1], gap="large")

    with left:
        with st.container(border=True):
            st.markdown("<span class='panel-marker'></span>", unsafe_allow_html=True)
            c1, c2 = st.columns(2)
            animal = c1.selectbox("🐶 Animal", sorted(encoder.categories_[0]))
            s1 = c2.selectbox("Symptom 1", sorted(encoder.categories_[1]))
            s2 = c1.selectbox("Symptom 2", sorted(encoder.categories_[2]))
            s3 = c2.selectbox("Symptom 3", sorted(encoder.categories_[3]))
            st.write("")
            go = st.button("🔍 Predict disease", use_container_width=True)

        if go:
            try:
                df = pd.DataFrame({
                    "AnimalName": [animal],
                    "symptoms1": [s1],
                    "symptoms2": [s2],
                    "symptoms3": [s3],
                })
                pred = model.predict(encoder.transform(df))[0]

                st.markdown(f"""
                <div class='result'>
                    <small> Critical Health Condition</small>
                    <h2>{pred}</h2>
                </div>
                <div class='warn'>⚠️ This is a screening aid, not a diagnosis.
                Please consult a veterinarian for treatment.</div>
                """, unsafe_allow_html=True)

                st.session_state.history.insert(0, {
                    "Animal": animal, "Symptom 1": s1,
                    "Symptom 2": s2, "Symptom 3": s3, "Prediction": pred,
                })
                st.balloons()
            except Exception as e:
                st.error(f"Prediction failed: {e}. Check that the selected values exist in the trained encoder.")

    with right:
        st.markdown("#### 🕘 Recent predictions")
        if st.session_state.history:
            st.dataframe(pd.DataFrame(st.session_state.history[:8]),
                         use_container_width=True, hide_index=True)
            if st.button("Clear history"):
                st.session_state.history = []
                st.rerun()
        else:
            st.info("No predictions yet. Fill the form and press Predict.")
    footer()


# =====================================================
# PAGE 3 — HOW IT WORKS
# =====================================================
def how_it_works():
    st.markdown("<div class='page-head'><h2>⚙️ How it works</h2>"
                "<p>From symptoms to a prediction in four steps.</p></div>",
                unsafe_allow_html=True)

    steps = [
        ("Pick the animal", "Choose the species from the list the model was trained on."),
        ("Add three symptoms", "Select the symptoms you can observe, in any order of importance."),
        ("Encode the input", "An OrdinalEncoder converts your text choices into numbers."),
        ("Predict", "The trained classifier returns the most probable disease."),
    ]
    for i, (t, d) in enumerate(steps, 1):
        st.markdown(f"<div class='step'><div class='n'>{i}</div>"
                    f"<div><h4>{t}</h4><p>{d}</p></div></div>", unsafe_allow_html=True)

    st.markdown("<div class='section-title'>Frequently asked</div>", unsafe_allow_html=True)
    with st.expander("Is this a medical diagnosis?"):
        st.write("No. It is a data-driven suggestion. A veterinarian must confirm any diagnosis.")
    with st.expander("Why only three symptoms?"):
        st.write("The model was trained with exactly three symptom columns per record.")
    with st.expander("Are my inputs stored?"):
        st.write("Only in your current browser session for the history table. Nothing is saved on a server.")
    footer()


# =====================================================
# PAGE 4 — ABOUT
# =====================================================
def about():
    st.markdown("<div class='page-head'><h2>ℹ️ About the project</h2>"
                "<p>What VetSense is and what it is built with.</p></div>",
                unsafe_allow_html=True)

    c1, c2 = st.columns(2, gap="large")
    c1.markdown(feature_card("🎯", "Our goal",
                "Make early disease screening accessible for animal owners, students and clinics "
                "by turning symptom data into a quick, understandable prediction."),
                unsafe_allow_html=True)
    c2.markdown(feature_card("🛠️", "Tech stack",
                "Python · Streamlit · Scikit-Learn · Pandas · Joblib. "
                "The model and encoder are loaded once and cached for speed."),
                unsafe_allow_html=True)

    st.markdown("<div class='section-title'>Model inputs</div>", unsafe_allow_html=True)
    info = pd.DataFrame({
        "Feature": ["AnimalName", "symptoms1", "symptoms2", "symptoms3"],
        "Unique values": [len(c) for c in encoder.categories_],
    })
    st.dataframe(info, use_container_width=True, hide_index=True)
    footer()


# =====================================================
# ROUTER
# =====================================================
{
    "Home": home,
    "Predict": predict,
    "How it works": how_it_works,
    "About": about,
}[page]()
