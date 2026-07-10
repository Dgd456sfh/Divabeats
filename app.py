import streamlit as st
from src.recommender import recommend

st.set_page_config(
    page_title="DivaBeats",
    page_icon="🎵",
    layout="wide"
)

# ---------- CSS ----------
st.markdown("""
<style>

.stApp{
background: linear-gradient(135deg,#050816,#081b33,#07111f);
color:white;
}

.title{
text-align:center;
font-size:60px;
font-weight:bold;
color:#00E5FF;
text-shadow:0 0 20px cyan;
}

.subtitle{
text-align:center;
font-size:20px;
color:#B0BEC5;
margin-bottom:40px;
}

div.stButton>button{
width:100%;
height:55px;
border-radius:15px;
background:#00E5FF;
color:black;
font-weight:bold;
font-size:18px;
}

div.stButton>button:hover{
background:#00BCD4;
}

.card{
background:rgba(255,255,255,0.08);
padding:18px;
border-radius:18px;
margin-top:15px;
box-shadow:0px 0px 15px rgba(0,229,255,.3);
}

</style>
""", unsafe_allow_html=True)

# ---------- Logo ----------
# ---------- Center Logo ----------
st.markdown("""
<style>
.logo-container{
    display:flex;
    justify-content:center;
    margin-top:10px;
    margin-bottom:10px;
}
.logo-container img{
    width:220px;
    filter: drop-shadow(0 0 20px #00E5FF);
}
</style>
""", unsafe_allow_html=True)

import base64

with open("assets/luna.png", "rb") as f:
    logo = base64.b64encode(f.read()).decode()

st.markdown(f"""
<div class="logo-container">
    <img src="data:image/png;base64,{logo}">
</div>
""", unsafe_allow_html=True)

st.markdown("<h1 class='title'>DivaBeats</h1>", unsafe_allow_html=True)

st.markdown(
"<p class='subtitle'>AI Powered Music Recommendation System</p>",
unsafe_allow_html=True
)

song = st.text_input("🔍 Search any song")

if st.button("Recommend Songs"):

    recs = recommend(song)

    if recs:

        st.success(f"Top {len(recs)} Recommendations")

        for r in recs:

            st.markdown(f"""
            <div class='card'>
            <h3>🎵 {r['Song']}</h3>
            <b>Artist:</b> {r['Artist']}<br>
            <b>Genre:</b> {r['Genre']}
            </div>
            """, unsafe_allow_html=True)

    else:
        st.error("Song not found.")