import streamlit as st

st.set_page_config(page_title="AI Mentoring Page")
st.title("👋 Welcome to AI Chatbot Mentor")

st.subheader("Your personalized AI learning assistant")

st.subheader("Please select a learning module to begin your mentoring session.")

option = st.selectbox(    
        "Choose your course!",
    ["Select Course","Python","SQL","Power BI","Exploratory Data Analysis (EDA)","Machine Learning (ML)","Deep Learning (DL)","Generative AI (Gen AI)","Agentic AI"]
    )
st.session_state.exp = st.text_input("Years of Experience:")
submit = st.button("Submit")

if submit:
    if option == "Select Course" or st.session_state.exp == "":
        st.warning("Please select a valid course.")
    else:
        if option == "Python":
            st.switch_page("pages/python.py")

        elif option == "Exploratory Data Analysis (EDA)":
            st.switch_page("pages/EDA.py")

        elif option == "Power BI":
            st.switch_page("pages/PowerBI.py")

        elif option == "SQL":
            st.switch_page("pages/SQL.py")

        elif option == "Machine Learning (ML)":
            st.switch_page("pages/ML.py")

        elif option == "Deep Learning (DL)":
            st.switch_page("pages/DL.py")

        elif option == "Generative AI (Gen AI)":
            st.switch_page("pages/GenAI.py")

        elif option == "Agentic AI":
            st.switch_page("pages/AgenticAI.py")
            
        else:
            st.error("Selected course page not found.")
            