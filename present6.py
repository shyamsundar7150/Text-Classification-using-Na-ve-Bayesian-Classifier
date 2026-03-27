import streamlit as st
import pandas as pd
import base64

st.set_page_config(page_title="Text Classification using Naïve Bayesian Classifier", layout="wide")

# ---------- BACKGROUND IMAGE ----------
def set_bg(image_file):

    with open(image_file, "rb") as file:
        encoded = base64.b64encode(file.read()).decode()

    st.markdown(
        f"""
        <style>

        .stApp {{
            background-image: url("data:image/png;base64,{encoded}");
            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }}

        h1,h2,h3,h4,h5,h6,p,li {{
            color:white;
        }}

        .slide-box{{
        height:80vh;
        display:flex;
        justify-content:center;
        align-items:center;
        }}

        .slide-content{{
        text-align:left;
        font-size:28px;
        margin-top:-110px;
        }}

        .slide-title{{
        text-align:center;
        font-size:48px;
        font-weight:bold;
        margin-bottom:25px;
        }}

        </style>
        """,
        unsafe_allow_html=True
    )

set_bg("stream3.png")


# ---------- SIDEBAR ----------
st.sidebar.title("Presentation Slides")

st.sidebar.markdown(
"""
### Project Link
[Open Colab Project](https://colab.research.google.com/drive/1awq9Gd6Fr1qJZVimnUpyrChPRGBpN6J8)

📊 **PPT Presentation**  
[Open PPT Presentation](https://onedrive.live.com/personal/7cf96e7fa5ee36e6/_layouts/15/doc.aspx?resid=2cd523ee-ca9c-483d-b73f-bdd0db3f3480&cid=7cf96e7fa5ee36e6)

"""
)

slide = st.sidebar.radio(
    "Go to",
    [
        "Title",
        "Aim",
        "Purpose",
        "Decision Tree Concept",
        "Working Principle",
        "Applications",
        "Advantages"
    ]
)


# -------- TITLE SLIDE --------
if slide == "Title":

    st.markdown("""
    <div style="
    height:80vh;
    display:flex;
    flex-direction:column;
    justify-content:center;
    align-items:center;
    text-align:center;
    color:white;
    font-family:'Patrick Hand', cursive;
    ">

    <p style="font-size:45px;">	 
    Text Classification using Naïve Bayesian Classifier <br>

    <h2>Machine Learning Algorithm Lab</h2>
	
    <h3>MSc DS & AI</h3>​ 
    
    <h3>Shyam Sundar V</h3> 

    <h3>Reg No: 253692301025</h3> 

    </p>

    </div>
    """, unsafe_allow_html=True)


# -------- AIM --------
elif slide == "Aim":

    st.markdown("""
    <div class="slide-box">
    <div class="slide-content">

    <div class="slide-title">Aim</div>

    • To implement the Naive Bayesian classifier for document classification <br>
    • To categorize documents based on their textual content <br>
    • To evaluate the classifier using accuracy, precision, and recall <br>
    • To understand probabilistic models used in text classification

    </div>
    </div>
    """, unsafe_allow_html=True)


# -------- PURPOSE --------
elif slide == "Purpose":

    st.markdown("""
    <div class="slide-box">
    <div class="slide-content">

    <div class="slide-title">Purpose</div>

    • To understand how machine learning can classify text documents <br>
    • To explore Naive Bayes usage in natural language processing <br>
    • To analyze classification performance using evaluation metrics

    </div>
    </div>
    """, unsafe_allow_html=True)


# -------- CONCEPT --------
elif slide == "Decision Tree Concept":

    st.markdown("""
    <div class="slide-box">
    <div class="slide-content">

    <div class="slide-title">Naive Bayes Concept</div>

    • Naive Bayes is a probabilistic classification algorithm <br>
    • It is based on Bayes Theorem <br>
    • It assumes independence between features <br>
    • In document classification, words act as features for prediction

    </div>
    </div>
    """, unsafe_allow_html=True)


# -------- WORKING PRINCIPLE --------
elif slide == "Working Principle":

    st.markdown("""
    <div class="slide-box">
    <div class="slide-content">

    <div class="slide-title">Working Principle</div>

    • Documents are converted into numerical feature vectors <br>
    • The Naive Bayes model learns probabilities from training documents <br>
    • It calculates likelihood for each document class <br>
    • The document is assigned to the class with highest probability

    </div>
    </div>
    """, unsafe_allow_html=True)



# -------- APPLICATIONS --------
elif slide == "Applications":

    st.markdown("""
    <div class="slide-box">
    <div class="slide-content">

    <div class="slide-title">Applications</div>

    • Email spam detection systems <br>
    • News article classification <br>
    • Sentiment analysis in social media <br>
    • Automatic document categorization

    </div>
    </div>
    """, unsafe_allow_html=True)


# -------- ADVANTAGES --------
elif slide == "Advantages":

    st.markdown("""
    <div class="slide-box">
    <div class="slide-content">

    <div class="slide-title">Advantages</div>

    • Simple and efficient algorithm <br>
    • Works well for text classification problems <br>
    • Performs well with small training datasets <br>
    • Fast training and prediction process

    </div>
    </div>
    """, unsafe_allow_html=True)