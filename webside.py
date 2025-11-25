import streamlit as st
from datetime import datetime

st.set_page_config(
    page_title="Maharashtra Multi Service",
    page_icon="♻",
    layout="wide",
)

# -------------------------
# CUSTOM CSS
# -------------------------
st.markdown("""
<style>
body {
    background: linear-gradient(to bottom right, #0d47a1, #002171);
    color: white;
}
h1, h2, h3 {
    color: #ffcc00 !important;
    text-shadow: 0px 0px 8px black;
}
.footer {
    text-align: center;
    margin-top: 50px;
    padding: 12px;
    color: #ffcc00;
    font-size: 14px;
}
</style>
""", unsafe_allow_html=True)

# -------------------------
# SIDEBAR
# -------------------------
menu = st.sidebar.radio(
    "📌 Website Menu",
    ["🏠 Home", "ℹ About Us", "💼 Services", "💰 Scrap Rates", "🚛 Book Pickup", "💳 Payments", "⭐ Reviews", "📞 Contact"]
)

# -------------------------
# HOME
# -------------------------
if menu == "🏠 Home":
    st.title("💙 Maharashtra Multi Service")
    st.subheader("♻ Scrap Buyers | Best Market Price | Free Pickup | Professional Service")

    st.image("https://i.ibb.co/P4d1fQ1/scrap-banner-blue-gold.jpg", use_column_width=True)

    st.markdown("## ⭐ Why Choose Us?")
    st.write("""
    - Highest Market Price  
    - Free Doorstep Pickup  
    - Digital Weight Machine  
    - Fast & Trusted Since 2010  
    - Professional Service  
    """)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.image("https://i.ibb.co/xjCQW3w/iron-scrap.jpg")
        st.write("### 🟦 Iron Scrap")

    with col2:
        st.image("https://i.ibb.co/4SYg0Vs/copper-scrap.jpg")
        st.write("### 🟧 Copper Scrap")

    with col3:
        st.image("https://i.ibb.co/9NfSVgS/plastic-scrap.jpg")
        st.write("### 🟩 Plastic Scrap")

# -------------------------
# ABOUT US
# -------------------------
elif menu == "ℹ About Us":
    st.title("ℹ About Maharashtra Multi Service")
    st.image("https://i.ibb.co/4tvsC8T/about-us-banner.jpg", use_column_width=True)

    st.write("""
    *Maharashtra Multi Service* is a trusted scrap collection and recycling service  
    based in *Chhatrapati Sambhajinagar* with over *14 years of experience*.

    We provide:
    - Best Market Price  
    - Free Home Pickup  
    - Digital Weight Accuracy  
    - Quick Payment  
    """)

    st.markdown("### 👨‍🔧 Owner: *Usman Baig*")

# -------------------------
# SERVICES
# -------------------------
elif menu == "💼 Services":
    st.title("💼 Our Services")
    st.image("https://i.ibb.co/94d6tcm/services-banner.jpg", use_column_width=True)

    st.markdown("""
    ### ✔ We Deal In:
    - Iron Scrap  
    - Copper Scrap  
    - Plastic Scrap  
    - Paper & Newspaper  
    - Aluminium  
    - Brass  
    - Battery Scrap  
    """)

    st.markdown("### ✔ Additional Services")
    st.write("""
    - Home & Office Clearance  
    - Warehouse Scrap Removal  
    - Industrial Scrap Collection  
    - Old Vehicle Scrap  
    - Society Bulk Pickup  
    """)

# -------------------------
# SCRAP RATES
# -------------------------
elif menu == "💰 Scrap Rates":
    st.title("💰 Today's Scrap Rates")

    st.image("https://i.ibb.co/dp4Vd7f/rates-banner.jpg", use_column_width=True)

    rates = {
        "Iron": "₹25 – ₹35 / KG",
        "Copper": "₹650 – ₹780 / KG",
        "Aluminium": "₹80 – ₹110 / KG",
        "Plastic": "₹10 – ₹25 / KG",
        "Newspaper": "₹12 – ₹15 / KG",
        "Waste Paper": "₹8 – ₹12 / KG",
        "Brass": "₹400 – ₹500 / KG",
        "Battery": "₹60 – ₹90 / KG"
    }

    for m, p in rates.items():
        st.markdown(f"### 🟦 {m}: *{p}*")

# -------------------------
# PICKUP BOOKING
# -------------------------
elif menu == "🚛 Book Pickup":
    st.title("🚛 Free Pickup Booking")

    st.image("https://i.ibb.co/9c5mzXk/pickup-truck-blue.jpg", use_column_width=True)

    name = st.text_input("Full Name")
    phone = st.text_input("Mobile Number")
    address = st.text_area("Full Address")
    material = st.selectbox("Scrap Type", ["Iron", "Copper", "Plastic", "Paper", "Waste Paper", "Aluminium", "Brass", "Battery"])
    weight = st.slider("Approx Weight (KG)", 1, 500)
    date = st.date_input("Pickup Date", min_value=datetime.today())

    if st.button("📩 Submit"):
        st.success("🎉 Pickup Booked! We will contact you soon.")

# -------------------------
# PAYMENT PAGE
# -------------------------
elif menu == "💳 Payments":
    st.title("💳 Payment Options")
    st.image("https://i.ibb.co/ZGQfPJJ/payment-banner.jpg", use_column_width=True)

    st.markdown("### ✔ UPI Accepted")
    st.write("Google Pay / PhonePe / Paytm")

    st.image("https://i.ibb.co/02mH0sS/qr-placeholder.jpg", width=300)
    st.write("Scan & Pay")

# -------------------------
# REVIEWS
# -------------------------
elif menu == "⭐ Reviews":
    st.title("⭐ Customer Reviews")
    st.image("https://i.ibb.co/86rsFbJ/reviews-banner.jpg", use_column_width=True)

    st.markdown("""
    ⭐⭐⭐⭐⭐ – Very honest & fast service.  
    ⭐⭐⭐⭐⭐ – Market se best rate mile.  
    ⭐⭐⭐⭐⭐ – Pickup time pe ho gaya, good behaviour.  
    ⭐⭐⭐⭐⭐ – Highly recommended in Aurangabad.  
    """)

# -------------------------
# CONTACT
# -------------------------
elif menu == "📞 Contact":
    st.title("📞 Contact Us")
    st.image("https://i.ibb.co/WFr56Vm/contact-us-blue.jpg", use_column_width=True)

    st.markdown("""
    ### 📍 Address  
    24 No. Gangla, Chawni  
    Chhatrapati Sambhajinagar  

    ### 📞 Mobile  
    *9326918289*

    ### 📧 Email  
    *osmanbaig83@gmail.com*
    """)

    st.markdown("### 🗺 Live Location")
    st.markdown("""
    <iframe 
        src="https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3769.369674298742!2d75.3200!3d19.8762!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x3bdba24e9e50a8ef%3A0xb8f3c38078cb8f4a!2sChhatrapati%20Sambhajinagar!5e0!3m2!1sen!2sin!4v1700000000000" 
        width="100%" height="350" style="border:0;border-radius:12px;" allowfullscreen="" loading="lazy">
    </iframe>
    """, unsafe_allow_html=True)

    st.markdown("### 💬 WhatsApp")
    st.markdown("""
    <a href="https://wa.me/919326918289" target="_blank">
        <button style="background-color:#ffcc00;padding:10px 25px;border:none;border-radius:8px;">
        Chat on WhatsApp
        </button>
    </a>
    """, unsafe_allow_html=True)

# -------------------------
# FOOTER
# -------------------------
st.markdown("""
<div class="footer">
    © 2025 Maharashtra Multi Service | Designed by Ayan & ChatGPT
</div>
""", unsafe_allow_html=True)