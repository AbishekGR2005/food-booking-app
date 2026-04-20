import streamlit as st
from datetime import datetime, timedelta

# ---------------- PAGE SETTINGS ----------------
st.set_page_config(
    page_title="Madras Meals - South Indian Food",
    layout="wide"
)

# ---------------- SESSION STATE ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "cart" not in st.session_state:
    st.session_state.cart = []

# ---------------- ADD TO CART FUNCTION ----------------
def add_to_cart(item, price):
    st.session_state.cart.append((item, price))
    st.success(f"✅ {item} added to cart")

# ---------------- LOGIN PAGE ----------------
def login_page():
    st.markdown("""
    <style>
    .stApp {
        background: #b7f0a1;
    }

    .login-box {
        background: #d9fdd3;
        padding: 40px;
        border-radius: 20px;
        box-shadow: 0 8px 24px rgba(0,0,0,0.12);
        margin-top: 60px;
    }

    .title {
        font-size: 42px;
        font-weight: bold;
        color: #f4b400;
    }

    .green-label {
        color: green;
        font-size: 18px;
        font-weight: bold;
    }

    input {
        background-color: #1e1e2f !important;
        color: white !important;
        border-radius: 10px !important;
    }

    .stButton>button {
        background-color: #0b1220;
        color: white;
        border-radius: 10px;
        height: 45px;
        font-size: 18px;
    }
    </style>
    """, unsafe_allow_html=True)

    left, right = st.columns([1, 1.2])

    # LEFT SIDE LOGIN
    with left:
        st.markdown('<div class="login-box">', unsafe_allow_html=True)

        st.markdown(
            '<p class="title">🍛 Madras Meals</p>',
            unsafe_allow_html=True
        )
        st.write("Login to continue your food journey")

        st.markdown(
            '<p class="green-label">Username</p>',
            unsafe_allow_html=True
        )
        user = st.text_input("", key="username")

        st.markdown(
            '<p class="green-label">Password</p>',
            unsafe_allow_html=True
        )
        pwd = st.text_input("", type="password", key="password")

        if st.button("Login", use_container_width=True):
            if user == "admin" and pwd == "1234":
                st.session_state.logged_in = True
                st.rerun()
            else:
                st.error("❌ Invalid login")

        st.markdown('</div>', unsafe_allow_html=True)

    # RIGHT SIDE IMAGES
    with right:
        st.image(
            "https://images.unsplash.com/photo-1589302168068-964664d93dc0",
            caption="Crispy Dosa"
        )

        st.image(
            "https://images.unsplash.com/photo-1668236543090-82eba5ee5976",
            caption="Soft Idli"
        )

# ---------------- DASHBOARD PAGE ----------------
def dashboard_page():
    st.markdown("""
    <style>
    .stApp {
        background: #b7f0a1;
    }

    .food-card {
        background: #d9fdd3;
        padding: 15px;
        border-radius: 15px;
        box-shadow: 0 4px 10px rgba(0,0,0,0.1);
        margin-bottom: 20px;
    }

    .stButton>button {
        background-color: #0b1220;
        color: white;
        border-radius: 10px;
        height: 40px;
    }

    .stSelectbox label {
        color: green !important;
        font-weight: bold;
    }
    </style>
    """, unsafe_allow_html=True)

    st.markdown("<h1 style='color:darkgreen;'>🍽️ Madras Meals Dashboard</h1>", unsafe_allow_html=True)
    st.markdown("<h3 style='color:green;'>Hello, Patricia 👋</h3>", unsafe_allow_html=True)

    menu = [
    ("Fish Burger", 120, "https://images.unsplash.com/photo-1568901346375-23c9450c58cd"),
    ("Cheese Burger", 140, "https://images.unsplash.com/photo-1550547660-d9450f859349"),
    ("Pizza", 200, "https://images.unsplash.com/photo-1565299624946-b28f40a0ae38"),
    ("Idli", 40, "https://images.unsplash.com/photo-1668236543090-82eba5ee5976"),
    ("Dosa", 60, "https://images.unsplash.com/photo-1589302168068-964664d93dc0"),
    ("Vada", 50, "https://images.unsplash.com/photo-1606491956689-2ea866880c84"),
    ("Meals", 120, "https://images.unsplash.com/photo-1617093727343-374698b1b08d"),
    ("Poori", 70, "https://images.unsplash.com/photo-1601050690597-df0568f70950"),
    ("Parotta", 80, "https://images.unsplash.com/photo-1630383249896-424e482df921")
]

    cols = st.columns(3)

    for i, (item, price, img) in enumerate(menu):
        with cols[i % 3]:
            st.markdown('<div class="food-card">', unsafe_allow_html=True)
            st.image(img, caption=f"{item} - ₹{price}")
            st.write("⭐ 4.5 / 5")
            if st.button(f"Add to Cart - {item}", key=item):
                add_to_cart(item, price)
            st.markdown('</div>', unsafe_allow_html=True)

    st.subheader("🛒 Your Cart")

    total = 0

    if st.session_state.cart:
        for item, price in st.session_state.cart:
            st.write(f"🍴 {item} - ₹{price}")
            total += price

        st.markdown(f"## 💰 Total Amount: ₹{total}")

        payment = st.selectbox(
            "💳 Select Payment Method",
            ["Cash on Delivery", "UPI", "Card", "Net Banking"]
        )

        if st.button("Place Order"):
            delivery_time = datetime.now() + timedelta(minutes=30)

            st.success("🎉 Order placed successfully!")
            st.info(
                f"🚚 Delivery in 30 minutes | Expected at {delivery_time.strftime('%I:%M %p')}"
            )
            st.write(f"💳 Payment Mode: {payment}")

    else:
        st.info("🛒 Cart is empty")

    if st.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.cart = []
        st.rerun()
# ---------------- MAIN ----------------
if st.session_state.logged_in:
    dashboard_page()
else:
    login_page()