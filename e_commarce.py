import streamlit as st

st.set_page_config(
    layout="wide",
    initial_sidebar_state="expanded"
)
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "show_login" not in st.session_state:
    st.session_state.show_login = False

def login_ui():
    st.markdown("## 🔐 Login Required")

    username = st.text_input("Username")
    password = st.text_input("Password", type="password")

    if st.button("Login"):
        if username == "user" and password == "1234":
            st.session_state.logged_in = True
            st.session_state.username = username   # save name
            st.session_state.show_login = False  # hide login after success
            st.success("Login successful ✅")
            st.rerun()
        else:
            st.error("Invalid credentials ❌")

# Only show logout if logged in
if st.session_state.logged_in:
    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.success("Logged out ✅")
        st.rerun()
# ---------------------------
# PRODUCT DATA
# --------------------------

products = {
    "Laptops": [
        ("Dell Laptop", 50000),
        ("HP Ryzen Laptop", 55000),
        ("Lenovo Laptop", 48000),
        ("Asus Laptop", 60000),
        ("Acer Laptop", 52000),
        ("Mac Laptop", 52000),
        ("LG sony Laptop", 57000),
        ("Samsug Laptop", 58000),
       
    ],
    "Desktops": [
        ("Dell Desktop", 60000),
        ("HP Desktop", 65000),
        ("Lenovo Desktop", 58000),
        ("Asus Desktop", 70000),
        ("Acer Desktop", 62000),
        ("Mac Desktop", 62000),
        ("LG sony Desktop", 67000),
        ("Samsug Desktop", 68000),
    ],
  " laptops CPUs": [
        ("Intel Core i3", 25000),
        ("Intel Core i5", 30000),
        ("Intel Core i7", 35000),
        ("Intel Core i9", 40000),
        ("AMD Ryzen 3", 20000),
        ("AMD Ryzen 5", 25000),
        ("AMD Ryzen 7", 30000),
        ("AMD Ryzen 9", 35000),
    ],
    "Cameras": [
        ("Nikon DSLR", 80000),
        ("Canon DSLR", 90000),
        ("Sonys DSLR", 100000),
        ("Olympus DSLR", 80000),
        ("Fujisnon DSLR", 85000),
        ("Leica DSLR", 95000),
        ("Panasonic DSLR", 70000),
        ("Kodak DSLR", 60000),
    ],
    "Phones": [
        ("iPhone", 70000),
        ("Samsung", 30000),
        ("OnePlus", 35000),
        ("Realme", 15000),
        ("Redmi", 12000),
        ("Vivo", 20000),
        ("Oppo", 25000),
        ("Nokia", 10000),
    ],
    "Accessories": [
        ("Headphones", 2000),
        ("Mouse", 500),
        ("Keyboard", 1500),
        ("Charger", 800),
        ("USB Cable", 300),
        ("Laptop Bag", 1200),
        ("Mouse Pad", 600),
        ("Screen Protector", 400),

    ]
}


st.markdown("""
<style>

/* Remove top padding */
.block-container {
    padding-top: 0rem !important;
    padding-bottom: 2rem;
    padding-left: 2rem;
    padding-right: 2rem;
}

/* Remove header spacing */
header {
    visibility: hidden;
}

/* Remove extra margin from main */
main > div {
    padding-top: 0rem !important;
}

/* Optional: remove footer spacing */
footer {
    visibility: hidden;
}

</style>
""", unsafe_allow_html=True)



# ---------------------------
# SESSION (cart)
# ---------------------------
if "cart" not in st.session_state:
    st.session_state.cart = []

if "orders" not in st.session_state:
    st.session_state.orders = []

# ---------------------------
# TITLE
# ---------------------------
st.markdown(
    "<h1 style='text-align: center;'>🛒 My E-Commerce Store</h1>",
    unsafe_allow_html=True
)
# ---------------------------
# SIDEBAR MENU
# ---------------------------
st.sidebar.title("🛒 My Store")
menu = st.sidebar.selectbox(
    "📂 Menu",
    ["Home", "Cart", "Users", "Orders"]
)

st.sidebar.markdown("---")
st.sidebar.subheader("🧾 Cart Summary")

total_items = len(st.session_state.cart)
total_price = sum(price for _, price in st.session_state.cart)

st.sidebar.write(f"Items: {total_items}")
st.sidebar.write(f"Total: ₹{total_price}")


if st.sidebar.button("Clear Cart"):
    st.session_state.cart = []
    st.sidebar.success("Cart cleared")


st.sidebar.markdown("---")
search = st.sidebar.text_input("🔍 Search product",placeholder="Search Product")
st.sidebar.subheader("⚙️ Controls")

dark_mode = st.sidebar.checkbox("🌙 Dark Mode")
if dark_mode:
    st.markdown("""
    <style>
    /* Main App */
    .stApp {
        background: linear-gradient(135deg, #1a1a1a, #2c3e50, #4b6cb7);
        color: white;
    }

    /* Sidebar */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0f2027, #203a43);
        color: white;
    }

    /* Text color fix */
    section[data-testid="stSidebar"] * {
        color: white !important;
    }
          
                
/* Default Button */
.stButton > button {
    background-color: #444 !important;
    color: white !important;
    border: 1px solid #444 !important;
    border-radius: 8px;
    padding: 0.5rem 1rem;
    transition: all 0.3s ease;
}

/* Hover */
.stButton > button:hover {
    background-color: #00aced !important;
    color: #ffffff !important;
    border: 1px solid #00aced !important;
    transform: scale(1.03);
}

/* Active (click effect) */
.stButton > button:active {
    transform: scale(0.97);
}

/* Focus */
.stButton > button:focus {
    outline: none !important;
    box-shadow: 0 0 5px #00aced !important;
}
                

                /* ===== FIX WHITE BACKGROUND IN SELECTBOX ===== */

/* Main container */
.stSelectbox div[data-baseweb="select"] > div {
    background-color: #444 !important;
    color: white !important;
}

/* Input area (selected value) */
.stSelectbox div[data-baseweb="select"] input {
    color: white !important;
}

/* Dropdown arrow area */
.stSelectbox div[data-baseweb="select"] svg {
    fill: white !important;
}

/* Dropdown list */
div[role="listbox"] {
    background-color: #333 !important;
}

/* Options */
div[role="option"] {
    background-color: #333 !important;
    color: white !important;
}

/* Hover */
div[role="option"]:hover {
    background-color: #00aced !important;
    color: white !important;
}



/* Text input + textarea background */
.stTextInput input,
.stTextArea textarea {
    background-color: #444 !important;
    color: white !important;
    border: 1px solid #444 !important;
    border-radius: 6px;
}

/* Placeholder color */
.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #bbbbbb !important;
                
}

/* Labels */
.stTextInput label,
.stTextArea label {
    color: white !important;
    font-weight: 600;
}

/* Focus effect */
.stTextInput input:focus,
.stTextArea textarea:focus {
    border: 2px solid #00aced !important;
    box-shadow: none !important;
}

                
                
    </style>
    """, unsafe_allow_html=True)
    
rating = st.sidebar.slider("⭐ Rate app", 1, 5)

st.sidebar.info("Demo e-commerce app using Streamlit")

st.sidebar.write("📧 support@mystore.com")

# ---------------------------
# HOME PAGE (PRODUCTS)
# ---------------------------
if menu == "Home":
    st.markdown(
    "<h2 style='text-align: center;'>🛍️ Products</h2>",
    unsafe_allow_html=True
)

    if st.session_state.show_login and not st.session_state.logged_in:
        st.markdown("---")
        st.warning("🔐 Please login below to add items to your cart.")
        login_ui()

    message_box = st.empty()

    for category, items in products.items():

        # 🔍 FILTER FIRST
        filtered_items = [
            (name, price)
            for name, price in items
            if not search or search.lower() in name.lower()
        ]

        if not filtered_items:
            continue  # skip empty category

        st.subheader(f"📦 {category}")

        cols = st.columns(4)

        for i, (name, price) in enumerate(filtered_items):

            with cols[i % 4]:
                st.write(f"**{name}**")
                st.write(f"₹{price}")

                if st.button("Add", key=f"{category}-{name}"):
                    if not st.session_state.logged_in:
                        st.session_state.show_login = True
                        st.rerun()  # to show login immediately
                    else:
                        st.session_state.cart.append((name, price))
                        message_box.success(f"{name} added to Cart✅")

    # Show login if needed
    if st.session_state.show_login:
        st.markdown("---")
        st.warning("🔐 Please login to add items to your cart.")
        login_ui()
# ---------------------------
# CART PAGE
# ---------------------------
elif menu == "Cart":
    if not st.session_state.logged_in:
        st.warning("🔐 Please login to view your cart.")
        login_ui()
    else:
        st.header("🧾 Your Cart")

        if len(st.session_state.cart) == 0:
            st.warning("Cart is empty")
        else:
            total = 0
            for item, price in st.session_state.cart:
                st.write(f"{item} - ₹{price}")
                total += price

            st.write(f"### Total: ₹{total}")

# ---------------------------
# Users PAGE
# ---------------------------
elif menu == "Users":

    if not st.session_state.logged_in:
        login_ui()
        st.stop()

    st.markdown("## 💳 Customer Orders")

    col1, col2 = st.columns([2,1])

    with col1:
        st.subheader("👤 Customer Details")

        name = st.text_input("Full Name", placeholder="Enter your name")
        email = st.text_input("Email", placeholder="Enter your email")

        gender = st.selectbox(
            "Gender",
            ["Select your Gender", "Male", "Female", "Other"]
        )

        mobile = st.text_input("Mobile", placeholder="Enter mobile number")
        address = st.text_area("Address", placeholder="Enter address")

    with col2:
        st.subheader("🛒 Order Summary")

        if len(st.session_state.cart) == 0:
            st.warning("Cart is empty")
        else:
            total = sum(price for _, price in st.session_state.cart)
            for item, price in st.session_state.cart:
                st.write(f"{item} - ₹{price}")
            st.write(f"### Total: ₹{total}")

    if st.button("🚀 Place Order"):
        if name and email and gender != "Select your Gender" and mobile and address and len(st.session_state.cart) > 0:

            order = {
                "name": name,
                "email": email,
                "gender": gender,
                "mobile": mobile,
                "address": address,
                "items": st.session_state.cart.copy(),
                "total": sum(price for _, price in st.session_state.cart)
            }

            st.session_state.orders.append(order)
            st.session_state.cart = []

            st.success("🎉 Order placed successfully!")
        else:
            st.error("⚠️ Fill all details & cart should not be empty")


# ---------------------------
# ORDERS PAGE
# ---------------------------
elif menu == "Orders":
    if not st.session_state.logged_in:
        st.warning("🔐 Please login to view your orders.")
        login_ui()
    else:
        st.header("📦 Your Orders")

        if len(st.session_state.orders) == 0:
            st.warning("No orders found")
        else:
            for i, order in enumerate(st.session_state.orders, start=1):

                st.markdown(f"### 🧾 Order {i}")

                col1, col2 = st.columns([1, 2])

                with col1:
                    st.markdown("#### 👤 Customer Details")
                    st.write(f"👤Name: {order['name']}")
                    st.write(f"📧Email: {order['email']}")
                    st.write(f"📞Mobile: {order['mobile']}")
                    st.write(f"👤Gender: {order['gender']}")
                    st.write(f"📍Address: {order['address']}")
                with col2:
                    st.markdown("#### 🛒 Order Items")

                    total = 0
                    for item, price in order["items"]:
                        st.write(f"{item} - ₹{price}")
                        total += price

                    st.markdown("---")
                    st.write(f"Total: ₹{total}")

                st.markdown("---")


col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("About")
    st.write("We provide best laptops and accessories at affordable prices.")

with col2:
    st.subheader("Quick Links")
    st.write("💻 Laptops")
    st.write("🎧 Accessories")
    st.write("📷 Camera")

with col3:
    st.subheader("Contact")
    st.write("📧 support@mystore.com")
    st.write("📞 +91 9876543210")
    st.write("🌐 www.mystore.com")

# Bottom line
st.markdown("---")
st.markdown("© 2026 My Store | All Rights Reserved")