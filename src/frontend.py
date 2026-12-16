import requests
import streamlit as st

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

/* Main application */
.stApp {
    background:
        radial-gradient(ellipse at 10% 0%, #291347 0%, transparent 40%),
        radial-gradient(ellipse at 90% 20%, #172044 0%, transparent 35%),
        #090612;
    color: #F5EEFF;
}

/* Typography */
html, body, [class*="st-"] {
    font-family: 'DM Sans', sans-serif;
}

h1, h2, h3 {
    font-family: 'Space Grotesk', sans-serif !important;
    font-weight: 700 !important;
    letter-spacing: -1px;
}

/* Main title */
h1 {
    background: linear-gradient(90deg, #C084FC, #F472B6, #67E8F9);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

/* Input fields */
.stNumberInput input,
.stTextInput input,
.stSelectbox div[data-baseweb="select"] {
    background-color: #191127 !important;
    border: 1px solid #49345F !important;
    border-radius: 10px !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(90deg, #9333EA, #DB2777);
    color: white;
    border: none;
    border-radius: 12px;
    padding: 0.65rem 1.2rem;
    font-family: 'Space Grotesk', sans-serif;
    font-weight: 700;
    transition: 0.3s ease;
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 5px 25px #A855F766;
    border: none;
}

/* Containers */
div[data-testid="stVerticalBlockBorderWrapper"] {
    border: 1px solid #49345F;
    border-radius: 16px;
    background: #120D20;
}
</style>
""", unsafe_allow_html=True)

API_URL = "http://localhost:8000/predict"

st.title("Insurance Premium Predictor")

st.markdown(
    "### Calculate your insurance premium category"
)
st.caption("Enter your personal and financial details below.")
st.divider()
# input fields 
with st.container(border=   True):
    st.subheader("Personal details")
    age = st.number_input("Age", min_value=1, max_value=119,value=30)
    weight = st.number_input("Weight(kg)", min_value=1.0,value=65.0)
    height = st.number_input("Height(m)", min_value=0.5, max_value=3.0,value=1.2)
    income_lpa = st.number_input("Annual_Income(LPA)", min_value=0.1,value=10.0)
    smoker = st.selectbox("Are you a smoker?", options=[True,False])
    city = st.text_input("City", value="Mumbai")
    occupation = st.selectbox(
        "Occupation",
        ['retired','freelancer','student','government_job','business_owner', 'unemployed', 'private_job'])

if st.button("Predict Premium Category"):
    input_data ={
        "age": age,
        "weight": weight,
        "height": height,
        "income_lpa": income_lpa,
        "smoker": smoker,
        "city": city,
        "occupation": occupation
    }
    try:
        response = requests.post(API_URL, json=input_data)

        if response.status_code == 200:
            result = response.json()
            
            st.subheader("Your Prediction")

            st.metric(
                label="Insurance Premium Category",
                value=result["predicted_category"]
            )

            st.success("Prediction generated successfully!")
                        
        else:
            st.error(f"API error: {response.status_code} - {response.text}")

    
    except requests.exceptions.ConnectionError:
        st.error("Could not connect to the FastAPI server. Make sure it's running on port 8000")