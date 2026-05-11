import streamlit as st
import time

# إعداد الصفحة لتظهر بشكل احترافي جداً للأجانب
st.set_page_config(page_title="AI Income Blueprint 2024", page_icon="📈", layout="centered")

# تصميم CSS مخصص لجعل الصفحة تبدو كأنها موقع مدفوع وثقة
st.markdown("""
    <style>
    .main { background-color: #f4f7f6; }
    .stButton>button { 
        width: 100%; 
        border-radius: 12px; 
        background: linear-gradient(90deg, #28a745 0%, #218838 100%); 
        color: white; 
        font-weight: bold; 
        font-size: 20px;
        height: 3.5em;
        border: none;
        box-shadow: 0 4px 15px rgba(40, 167, 69, 0.3);
    }
    .stButton>button:hover { background: #1e7e34; color: white; }
    .offer-card { 
        border: 2px solid #28a745; 
        padding: 30px; 
        border-radius: 20px; 
        background-color: #ffffff; 
        text-align: center;
        box-shadow: 0 10px 30px rgba(0,0,0,0.1);
    }
    .guarantee-text { color: #555; font-size: 14px; margin-top: 10px; }
    </style>
    """, unsafe_allow_html=True)

# رأس الصفحة
st.title("🤖 Personal AI Income Analyzer")
st.markdown("##### Discover which AI business model can generate **$5,000/month** based on your current skills.")
st.divider()

# الاختبار (Quiz) لجذب الزبون
name = st.text_input("Enter your first name:")
time_available = st.select_slider("How many hours can you dedicate daily?", options=[1, 2, 3, 4, "5+"])
experience = st.radio("Do you have prior experience in online business?", ["Total Beginner", "I know some basics", "Experienced"])

if st.button("GET MY AI STRATEGY 🚀"):
    with st.spinner('Analyzing market data and matching your profile...'):
        time.sleep(2.5) # إيهام الزبون بوجود عملية تحليل حقيقية لزيادة الثقة
    
    st.balloons()
    
    # قسم العرض المقنع (The Pitch)
    st.markdown(f"### 🎉 Great News, {name}!")
    st.write("Based on our algorithm, your profile has a **98.7% match** for the **'AI Cash Flow System'**.")
    
    # الصندوق الاحترافي الذي يحتوي على رابطك
    st.markdown(f"""
        <div class="offer-card">
            <h2 style="color: #28a745;">The AI Cash Flow Blueprint</h2>
            <p style="font-size: 18px; color: #333;">The most efficient way to turn ChatGPT into a daily income stream without technical skills.</p>
            <hr>
            <ul style="text-align: left; display: inline-block;">
                <li>✅ <b>Automated</b> - Works while you sleep</li>
                <li>✅ <b>Scalable</b> - Reach $10k+ faster</li>
                <li>✅ <b>Beginner Friendly</b> - No coding required</li>
            </ul>
            <br><br>
            <a href="https://www.digistore24.com/redir/680219/Ud8369/" target="_blank" 
               style="display: inline-block; padding: 20px 40px; font-size: 24px; color: white; background-color: #28a745; text-decoration: none; border-radius: 12px; font-weight: bold; box-shadow: 0 4px 15px rgba(40, 167, 69, 0.4);">
               ACTIVATE YOUR SYSTEM NOW ⮕
            </a>
            <p class="guarantee-text">🛡️ <b>60-Day Money-Back Guarantee</b> - 100% Risk Free</p>
            <p style="font-size: 11px; color: #aaa; margin-top: 15px;">Official Secure Link: https://www.digistore24.com/redir/680219/Ud8369/</p>
        </div>
    """, unsafe_allow_html=True)

st.divider()
st.caption("© 2024 AI Solutions Inc. | Secure Checkout via Digistore24")
