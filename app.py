import streamlit as st
import sqlite3
from datetime import date

# ---------- DB CONNECTION ----------
def get_connection():
    conn = sqlite3.connect('lost_found.db')
    return conn


# ---------- UTILITY FUNCTIONS ----------
def add_user(name, email, phone):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO Users (name, email, phone) VALUES (?, ?, ?)", (name, email, phone))
    conn.commit()
    user_id = cursor.lastrowid
    conn.close()
    return user_id


def add_lost_item(item_name, category, date_lost, location, description, user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO Lost_Items (item_name, category, date_lost, location, description, user_id)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (item_name, category, date_lost, location, description, user_id))
    conn.commit()
    conn.close()


def add_found_item(item_name, category, date_found, location, description, user_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO Found_Items (item_name, category, date_found, location, description, user_id)
        VALUES (?, ?, ?, ?, ?, ?)
    """, (item_name, category, date_found, location, description, user_id))
    conn.commit()
    conn.close()


def view_table(table_name):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM {table_name}")
    data = cursor.fetchall()
    conn.close()
    return data


def find_matches():
    conn = get_connection()
    cursor = conn.cursor()
    query = """
        SELECT L.item_name, L.category, L.location, F.item_name, F.category, F.location
        FROM Lost_Items L
        JOIN Found_Items F
        ON L.category = F.category AND L.location = F.location
    """
    cursor.execute(query)
    data = cursor.fetchall()
    conn.close()
    return data


# ---------- STREAMLIT UI ----------
st.set_page_config(page_title="Lost & Found Management", page_icon="🎒", layout="wide")
st.title("🎒 Lost & Found Management System")

menu = ["Home", "Report Lost Item", "Report Found Item", "View All Records", "Search Matches"]
choice = st.sidebar.selectbox("📍 Select Option", menu)

# ---------- HOME ----------
if choice == "Home":
    st.subheader("Welcome to the Lost & Found Management System")
    st.markdown("""
        This system helps record lost and found items within an organization or public area.
        - 🧾 Report lost or found items easily  
        - 🔍 View all records  
        - 🔗 Automatically find possible matches between lost and found reports
    """)

# ---------- REPORT LOST ITEM ----------
elif choice == "Report Lost Item":
    st.subheader("📋 Report a Lost Item")

    with st.form("lost_form"):
        name = st.text_input("Your Name")
        email = st.text_input("Email")
        phone = st.text_input("Phone")
        item_name = st.text_input("Item Name")
        category = st.selectbox("Category", ["Electronics", "Clothing", "Documents", "Accessories", "Others"])
        date_lost = st.date_input("Date Lost", value=date.today())
        location = st.text_input("Location Lost")
        description = st.text_area("Description")
        submit = st.form_submit_button("Submit Lost Report")

        if submit:
            user_id = add_user(name, email, phone)
            add_lost_item(item_name, category, date_lost, location, description, user_id)
            st.success("✅ Lost item reported successfully!")

# ---------- REPORT FOUND ITEM ----------
elif choice == "Report Found Item":
    st.subheader("📋 Report a Found Item")

    with st.form("found_form"):
        name = st.text_input("Your Name")
        email = st.text_input("Email")
        phone = st.text_input("Phone")
        item_name = st.text_input("Item Name")
        category = st.selectbox("Category", ["Electronics", "Clothing", "Documents", "Accessories", "Others"])
        date_found = st.date_input("Date Found", value=date.today())
        location = st.text_input("Location Found")
        description = st.text_area("Description")
        submit = st.form_submit_button("Submit Found Report")

        if submit:
            user_id = add_user(name, email, phone)
            add_found_item(item_name, category, date_found, location, description, user_id)
            st.success("✅ Found item reported successfully!")

# ---------- VIEW ALL RECORDS ----------
elif choice == "View All Records":
    st.subheader("📑 All Lost & Found Records")

    tab1, tab2 = st.tabs(["Lost Items", "Found Items"])

    with tab1:
        lost_data = view_table("Lost_Items")
        st.write("📦 Lost Items List")
        st.dataframe(lost_data)

    with tab2:
        found_data = view_table("Found_Items")
        st.write("📦 Found Items List")
        st.dataframe(found_data)

# ---------- MATCH SEARCH ----------
elif choice == "Search Matches":
    st.subheader("🔍 Possible Matches Between Lost & Found Items")
    matches = find_matches()
    if matches:
        st.write("Here are possible matches based on category and location:")
        st.table(matches)
    else:
        st.info("No matches found yet.")
