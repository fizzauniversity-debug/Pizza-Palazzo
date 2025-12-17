import streamlit as st

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Pizza Palazzo",
    page_icon="🍕",
    layout="wide"
)

# ---------------- SESSION STATE ----------------
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "cart" not in st.session_state:
    st.session_state.cart = []

# ---------------- MENU DATA ----------------
menu = {
    "Margherita Pizza": 1100,
    "Pepperoni Pizza": 1400,
    "BBQ Chicken Pizza": 1500,
    "Cheese Burst Pizza": 1600,
    "Chicken Burger": 650,
    "French Fries": 350,
    "Onion Rings": 300,
    "Chicken Wings": 750,
    "Chicken Legs": 800,
    "Chicken Lollipops": 850,
    "Creamy Alfredo Pasta": 950,
    "Cold Drink": 180
}

# ---------------- LOGIN PAGE ----------------
def login_page():
    st.title("🍕 Pizza Palazzo")

    st.image(
        "https://images.unsplash.com/photo-1604382355076-af4b0eb60143",
        use_container_width=True
    )

    st.subheader("Sign In to Continue")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Login"):
            if username != "" and password != "":
                st.session_state.logged_in = True
                st.balloons()
                st.success("Login Successful!")
            else:
                st.error("Please enter username and password")

    with col2:
        if st.button("Continue with Google"):
            st.session_state.logged_in = True
            st.balloons()
            st.success("Signed in with Google")

# ---------------- MAIN APP ----------------
def main_app():
    st.sidebar.title("🍽 Pizza Palazzo")

    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.cart = []
        st.experimental_rerun()

    st.header("Welcome to Pizza Palazzo 🍕")

    st.image(
        "https://images.unsplash.com/photo-1541745537411-b8046dc6d66c",
        use_container_width=True
    )

    st.subheader("🔥 Our Menu")

    for item, price in menu.items():
        col1, col2, col3 = st.columns([3, 1, 1])
        col1.write(f"**{item}**")
        col2.write(f"Rs. {price}")
        if col3.button("Add", key=item):
            st.session_state.cart.append((item, price))
            st.success(f"{item} added to cart")

    st.subheader("🛒 Your Order")

    if st.session_state.cart:
        total = 0
        for item, price in st.session_state.cart:
            st.write(f"{item} - Rs. {price}")
            total += price

        st.write(f"### Total Bill: Rs. {total}")

        if st.button("Place Order"):
            st.success("🎉 Your order has been placed successfully!")
            st.session_state.cart = []
    else:
        st.info("Your cart is empty")

# ---------------- APP CONTROL ----------------
if st.session_state.logged_in:
    main_app()
else:
    login_page()
