import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="PowerTec Solutions",
    page_icon="⚡",
    layout="wide"
)

# ----------------------
# Sidebar
# ----------------------

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Products",
        "Services",
        "AI Assistant",
        "Book Technician",
        "Checkout"
    ]
)

# ----------------------
# Home
# ----------------------

if page == "Home":

    st.title("⚡ PowerTec Solutions")

    st.subheader("Power Safety & Reliability")

    st.image(
        "https://images.unsplash.com/photo-1517048676732-d65bc937f952?w=1200",
        use_container_width=True
    )

    st.markdown("---")

    st.write(
        """
Welcome to **PowerTec Solutions**, your trusted partner for:

- Professional Electrical Installation
- Electrical Repairs
- Inverter & UPS Installation
- Power Backup Solutions
- Earthing Systems
- Electrical Safety Inspection
- Genuine Electrical Products
"""
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Products", "150+")

    with col2:
        st.metric("Certified Technicians", "30+")

    with col3:
        st.metric("Projects Completed", "2,000+")

# ----------------------
# Products
# ----------------------

elif page == "Products":

    st.title("Electrical Products")

    df = pd.read_csv("data/products.csv")

    st.dataframe(df, use_container_width=True)

# ----------------------
# Services
# ----------------------

elif page == "Services":

    st.title("Professional Services")

    df = pd.read_csv("data/services.csv")

    st.table(df)

# ----------------------
# AI Assistant
# ----------------------

elif page == "AI Assistant":

    st.title("🤖 AI Electrical Assistant")

    question = st.text_input("Ask me anything...")

    if question:

        q = question.lower()

        if "inverter" in q:

            st.success(
                "For a typical 3-bedroom home we recommend a 3kVA inverter with a 200Ah battery."
            )

        elif "inspection" in q:

            st.success(
                "We recommend scheduling an Electrical Safety Inspection every 12 months."
            )

        elif "backup" in q:

            st.success(
                "Our AI recommends a hybrid inverter with battery backup for uninterrupted power."
            )

        else:

            st.info(
                "Thank you! A certified technician can provide a detailed assessment."
            )

# ----------------------
# Booking
# ----------------------

elif page == "Book Technician":

    st.title("Book a Technician")

    name = st.text_input("Full Name")

    phone = st.text_input("Phone Number")

    service = st.selectbox(
        "Service",
        [
            "Electrical Installation",
            "Electrical Repairs",
            "Safety Inspection",
            "Inverter Installation",
            "Earthing Installation"
        ]
    )

    date = st.date_input("Preferred Date")

    if st.button("Book Now"):

        st.success("Booking submitted successfully!")

        st.write("Customer:", name)

        st.write("Phone:", phone)

        st.write("Service:", service)

        st.write("Date:", date)

# ----------------------
# Checkout
# ----------------------

elif page == "Checkout":

    st.title("Checkout")

    st.write("Total Amount")

    amount = st.number_input("KES", value=35000)

    if st.button("Pay with M-Pesa"):

        st.success("Mock Payment Successful")

        st.balloons()

        st.write("Receipt Number: PG20260001")