import streamlit as st
import joblib
import pandas as pd

# Enhanced styling with better readability
def add_custom_css():
    st.markdown(
        """
        <style>
        .stApp {
            background: linear-gradient(135deg, #0f0f23 0%, #1a1a2e 50%, #16213e 100%);
            background-attachment: fixed;
        }
        
        /* Main container styling */
        .main-container {
            background: rgba(255, 255, 255, 0.05);
            backdrop-filter: blur(10px);
            border-radius: 20px;
            padding: 2rem;
            margin: 1rem;
            border: 1px solid rgba(255, 255, 255, 0.1);
            box-shadow: 0 8px 32px rgba(0, 0, 0, 0.3);
        }
        
        /* Form styling */
        .stSelectbox > div > div {
            background-color: rgba(255, 255, 255, 0.1);
            border: 1px solid rgba(0, 255, 255, 0.3);
            border-radius: 10px;
            color: #ffffff;
        }
        
        .stNumberInput > div > div > input {
            background-color: rgba(255, 255, 255, 0.1);
            border: 1px solid rgba(0, 255, 255, 0.3);
            border-radius: 10px;
            color: #ffffff;
        }
        
        /* Button styling */
        .stButton > button {
            background: linear-gradient(45deg, #00bfff, #0099cc);
            color: white;
            border: none;
            border-radius: 25px;
            padding: 0.75rem 2rem;
            font-size: 1.1rem;
            font-weight: bold;
            box-shadow: 0 4px 15px rgba(0, 191, 255, 0.3);
            transition: all 0.3s ease;
        }
        
        .stButton > button:hover {
            background: linear-gradient(45deg, #0099cc, #00bfff);
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(0, 191, 255, 0.4);
        }
        
        /* Header styling */
        .main-header {
            text-align: center;
            color: #00bfff;
            font-size: 3rem;
            font-weight: bold;
            margin-bottom: 1rem;
            text-shadow: 0 0 20px rgba(0, 191, 255, 0.5);
        }
        
        .sub-header {
            text-align: center;
            color: #ffffff;
            font-size: 1.2rem;
            margin-bottom: 2rem;
            opacity: 0.9;
        }
        
        /* Result styling */
        .result-container {
            background: linear-gradient(45deg, #ff6b6b, #ee5a52);
            border-radius: 15px;
            padding: 1.5rem;
            text-align: center;
            margin: 2rem 0;
            box-shadow: 0 8px 25px rgba(255, 107, 107, 0.3);
        }
        
        .result-text {
            color: white;
            font-size: 2rem;
            font-weight: bold;
            margin: 0;
        }
        
        /* Card styling for form sections */
        .form-card {
            background: rgba(255, 255, 255, 0.03);
            border-radius: 15px;
            padding: 1.5rem;
            margin: 1rem 0;
            border: 1px solid rgba(0, 255, 255, 0.2);
        }
        
        .section-title {
            color: #00bfff;
            font-size: 1.3rem;
            font-weight: bold;
            margin-bottom: 1rem;
            text-align: center;
        }
        
        /* Label styling */
        .stSelectbox label, .stNumberInput label {
            color: #ffffff !important;
            font-weight: 500;
        }
        
        /* Sidebar styling */
        .css-1d391kg {
            background-color: rgba(0, 0, 0, 0.8);
        }
        
        /* Info boxes */
        .info-box {
            background: rgba(0, 191, 255, 0.1);
            border-left: 4px solid #00bfff;
            border-radius: 5px;
            padding: 1rem;
            margin: 1rem 0;
            color: #ffffff;
        }
        </style>
        """,
        unsafe_allow_html=True
    )

add_custom_css()

# Load your trained pipeline
try:
    pipeline = joblib.load("final_tuned_rf_pipeline.pkl")
except FileNotFoundError:
    st.error("Model file not found. Please ensure 'final_turned_rf_pipeline.pkl' is in the correct directory.")
    st.stop()

# Header section
st.markdown('<div class="main-container">', unsafe_allow_html=True)
st.markdown('<h1 class="main-header">🛡️ Cyber Attack Loss Predictor</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Predict financial losses from cyber security incidents using advanced machine learning</p>', unsafe_allow_html=True)

# Information section
with st.expander("ℹ️ About This Tool", expanded=False):
    st.markdown("""
    <div class="info-box">
    This application uses machine learning to predict potential financial losses from cyber attacks based on various incident parameters. 
    The model considers factors such as attack type, target industry, affected users, and resolution time to provide accurate loss estimates.
    </div>
    """, unsafe_allow_html=True)

# Main form section
st.markdown('<div class="form-card">', unsafe_allow_html=True)
st.markdown('<h2 class="section-title">📊 Incident Details</h2>', unsafe_allow_html=True)

# Form layout with better organization
col1, col2 = st.columns(2)

with col1:
    st.markdown("### 🌐 **Location & Time**")
    country = st.selectbox("🌍 Country", ['China', 'India', 'UK', 'Germany', 'France', 'Australia', 'Russia','Brazil', 'Japan', 'USA'], 
                           help="Select the country where the incident occurred")
    year = st.number_input("📅 Year", min_value=2015, max_value=2030, value=2024,
                            help="Year of the cyber attack incident")
    
    st.markdown("### 🎯 **Attack Details**")
    attack_type = st.selectbox("🕵️ Attack Type", ['Phishing', 'Ransomware', 'Man-in-the-Middle', 'DDoS','SQL Injection', 'Malware'], 
                               help="Type of cyber attack")
    target_industry = st.selectbox("🏢 Target Industry", ['Education', 'Retail', 'IT', 'Telecommunications', 'Government','Banking', 'Healthcare'],
                                    help="Industry sector that was targeted")
    attack_source = st.selectbox("⚔️ Attack Source", ['Hacker Group', 'Nation-state', 'Insider', 'Unknown'], 
                                 help="Source or origin of the attack")

with col2:
    st.markdown("### 🔐 **Security Information**")
    vuln_type = st.selectbox("🔓 Security Vulnerability", ['Unpatched Software', 'Weak Passwords', 'Social Engineering','Zero-day'], 
                             help="Type of security vulnerability exploited")
    defense_mechanism = st.selectbox("🛡️ Defense Mechanism", ['VPN', 'Firewall', 'AI-based Detection', 'Antivirus', 'Encryption'],
                                   help="Primary defense mechanism in place")
    
    st.markdown("### 📈 **Impact Metrics**")
    num_users = st.number_input("👥 Affected Users", min_value=400, value=1000, step=100,
                               help="Number of users affected by the incident")
    incident_hours = st.number_input("⏱️ Resolution Time (Hours)", min_value=1, value=24, step=1,
                                   help="Time taken to resolve the incident")

st.markdown('</div>', unsafe_allow_html=True)

# Prediction section
st.markdown('<div class="form-card">', unsafe_allow_html=True)
st.markdown('<h2 class="section-title">🎯 Generate Prediction</h2>', unsafe_allow_html=True)

# Centered button
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    predict_button = st.button("🚀 Predict Financial Loss", use_container_width=True)

if predict_button:
    # Progress bar for better UX
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    status_text.text('Processing incident data...')
    progress_bar.progress(25)
    
    # Predefined mappings
    AttackType_Avg_Loss = {
        'DDoS': 52.191, 
        'Malware': 48.65850515463917, 
        'Man-in-the-Middle': 51.13030555555555, 
        'Phishing': 51.12032863849765, 
        'Ransomware': 49.36570048309179, 
        'SQL Injection': 49.99704081632653
         }
    
    Industry_Avg_Loss = {
        'Banking': 50.694548022598866,
        'Education': 47.436328358208954, 
        'Government': 53.48080745341615, 
        'Healthcare': 49.53269340974212, 
        'IT': 51.23689743589743, 
        'Retail': 49.727357357357356, 
        'Telecommunications': 50.89514195583596
    }
    
    status_text.text('Building feature matrix...')
    progress_bar.progress(50)
    
    # Build input DataFrame
    input_df = pd.DataFrame({
        'Country': [country],
        'Year': [year],
        'Attack Type': [attack_type],
        'Target Industry': [target_industry],
        'Attack Source': [attack_source],
        'Security Vulnerability Type': [vuln_type],
        'Defense Mechanism Used': [defense_mechanism],
        'Number of Affected Users': [num_users],
        'Incident Resolution Time (in Hours)': [incident_hours]
    })
    
    status_text.text('Engineering features...')
    progress_bar.progress(75)
    
    # Feature engineering
    input_df['Loss_per_User'] = 0  # Placeholder
    input_df['Resolution_Efficiency'] = 1 / input_df['Incident Resolution Time (in Hours)']
    input_df['high_risk_Attack'] = input_df['Attack Type'].apply(lambda x: 1 if x in ['Ransomware', 'Phishing'] else 0)
    input_df['Is_Recent'] = input_df['Year'].apply(lambda x: 1 if x >= 2020 else 0)
    input_df['Users_x_ResolutionTime'] = input_df['Number of Affected Users'] * input_df['Incident Resolution Time (in Hours)']
    input_df['HighRisk_x_ResolutionTime'] = input_df['high_risk_Attack'] * input_df['Incident Resolution Time (in Hours)']
    input_df['Users_per_Hour'] = input_df['Number of Affected Users'] / input_df['Incident Resolution Time (in Hours)']
    input_df['Risk_Score'] = (
        input_df['high_risk_Attack'] * 2 +
        input_df['Is_Recent'] +
        (input_df['Number of Affected Users'] > 500000).astype(int)
    )
    
    input_df['AttackType_Avg_Loss'] = input_df['Attack Type'].map(AttackType_Avg_Loss)
    input_df['Industry_Avg_Loss'] = input_df['Target Industry'].map(Industry_Avg_Loss)
    
    status_text.text('Generating prediction...')
    progress_bar.progress(100)
    
    # Make prediction
    try:
        prediction = pipeline.predict(input_df)[0]
        
        # Clear progress indicators
        progress_bar.empty()
        status_text.empty()
        
        # Display result with enhanced styling
        st.markdown(f"""
        <div class="result-container">
            <p class="result-text">💰 Estimated Financial Loss</p>
            <h1 style="color: white; font-size: 3rem; margin: 0.5rem 0;">${prediction:.2f} Million</h1>
        </div>
        """, unsafe_allow_html=True)
        
        # Additional insights
        col1, col2, col3 = st.columns(3)
        
        with col1:
            risk_level = "High" if input_df['high_risk_Attack'].iloc[0] == 1 else "Medium"
            st.metric("Risk Level", risk_level, delta=None)
            
        with col2:
            users_per_hour = int(input_df['Users_per_Hour'].iloc[0])
            st.metric("Users Affected/Hour", f"{users_per_hour:,}")
            
        with col3:
            efficiency = round(input_df['Resolution_Efficiency'].iloc[0], 4)
            st.metric("Resolution Efficiency", f"{efficiency}")
            
    except Exception as e:
        progress_bar.empty()
        status_text.empty()
        st.error(f"Prediction failed: {str(e)}")

st.markdown('</div>', unsafe_allow_html=True)

# Footer
st.markdown("""
<div style="text-align: center; margin-top: 3rem; padding: 2rem; border-top: 1px solid rgba(255,255,255,0.1);">
    <p style="color: rgba(255,255,255,0.7);">
        Developed by <span style="color: #00bfff; font-weight: bold;">Nibil B George</span>
    </p>
</div>
""", unsafe_allow_html=True)

st.markdown('</div>', unsafe_allow_html=True)