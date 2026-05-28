import requests
import streamlit as st
import datetime

# 1. Configuration

url = "your-clinic-api-endpoint"  # Replace with your actual API endpoint

# Set Page Config
st.set_page_config(page_title="Dental Appointment form", layout="centered")

# Custom CSS for Transparent Glass Effect
st.markdown("""
    <style>
    /* Background setup */
    .stApp {
        background: linear-gradient(rgba(0, 0, 0, 0.4), rgba(0, 0, 0, 0.4)), 
                    url('https://images.unsplash.com/photo-1629909613654-28e377c37b09?q=80&w=2070&auto=format&fit=crop');
        background-size: cover;
    }

    /* Transparent Glass Form */
    [data-testid="stForm"] {
        background: rgba(255, 255, 255, 0.15);
        backdrop-filter: blur(10px);
        -webkit-backdrop-filter: blur(10px);
        border-radius: 20px;
        border: 1px solid rgba(255, 255, 255, 0.2);
        padding: 30px;
        color: white;
    }

    /* Change text colors for readability on dark backgrounds */
    h1, h2, h3, p, label {
        color: white !important;
        font-family: 'Helvetica Neue', sans-serif;
    }
    
    /* Input field styling */
    .stTextInput input, .stDateInput input, .stSelectbox select, .stTimeInput input, {
        background-color: rgba(255, 255, 255, 0.9) !important;
        border-radius: 10px !important;
    }

    /* Button Styling */
    .stButton > button {
        width: 100%;
        background-color: #00d2ff !important;
        color: white !important;
        border: none;
        border-radius: 10px;
        padding: 10px;
        font-weight: bold;
        transition: 0.3s;
    }
    .stButton > button:hover {
        background-color: #0099cc !important;
        box-shadow: 0 4px 15px rgba(0, 210, 255, 0.4);
    }
            
            
    </style>
    """, unsafe_allow_html=True)

st.title("Dental Appointment")
st.write("Manage your smile with ease. Choose an action below.")

# 2. The Form
with st.form("appointment_form"):
    col1, col2 = st.columns(2)
    
    with col1:
        name = st.text_input("Patient Name", placeholder="Enter Patient Name")
        date = st.date_input("Select Date", min_value=datetime.date.today())
    
    with col2:
        email = st.text_input("Patient Email", placeholder="Enter Patient email")
        time_val = st.time_input("Select Time", datetime.time(9, 0), step=3600)
    
    action = st.selectbox("How can we help you?", 
                         ["Book Appointment", "Reschedule Appointment", "Cancel Appointment"])
    
    submitted = st.form_submit_button("Submit Request")

# 3. Handling the Submission
if submitted:
    formatted_time = time_val.strftime("%I:%M %p") 
    
    payload = {
        "name": name,
        "email": email,
        "date": str(date),
        "time": formatted_time,
        "action": action
    }
    
    with st.spinner('Sending request to clinic...'):
        try:
            response = requests.post(url, json=payload)
            
            if response.status_code == 200:
                st.success(f"**Success:** {response.text}")
            elif response.status_code == 400:
                st.warning(f"**Notice:** {response.text}") # Triggers "Already Booked" logic
            else:
                st.error(f"Clinic Error ({response.status_code}): {response.text}")
                
        except Exception as e:     
            st.error(f"Connection Error: {e}")