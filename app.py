import json
import re
from datetime import date
import streamlit as st

FILENAME = "daily_records.json"

# --- Page Configuration ---
st.set_page_config(
    page_title="Personal Activity Tracker",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded",
)


# --- Custom Styling (High Contrast & Clean Visibility) ---
st.markdown(
    """
    <style>
    /* Main Background Accent */
    .stApp {
        background-color: #0b132b;
        color: #ffffff;
    }
    
    /* Input Fields & Text Visibility Fixes */
    label, .stTextInput label, .stSelectbox label, .stNumberInput label {
        color: #f1f5f9 !important;
        font-weight: 600 !important;
        font-size: 15px !important;
    }
    
    input, div[data-baseweb="input"] > div {
        background-color: #1c2541 !important;
        color: #ffffff !important;
        border-radius: 8px !important;
        border: 1px solid #3a506b !important;
    }

    div[data-baseweb="select"] > div {
        background-color: #1c2541 !important;
        color: #ffffff !important;
        border-radius: 8px !important;
        border: 1px solid #3a506b !important;
    }

    /* Sidebar Contrast */
    section[data-testid="stSidebar"] {
        background-color: #1c2541 !important;
    }
    section[data-testid="stSidebar"] * {
        color: #f8fafc !important;
    }
    
    /* Card Styling */
    .metric-card {
        background: linear-gradient(135deg, #1c2541 0%, #3a506b 100%);
        border-left: 5px solid #00b4d8;
        padding: 20px;
        border-radius: 12px;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.4);
        margin-bottom: 15px;
    }
    
    .entry-card {
        background-color: #1c2541;
        border: 1px solid #3a506b;
        border-radius: 12px;
        padding: 18px;
        margin-bottom: 12px;
        box-shadow: 0 2px 8px rgba(0,0,0,0.3);
    }
    
    .entry-card:hover {
        border-color: #00b4d8;
    }
    
    /* Category Badges */
    .tag-coding { background-color: #0284c7; color: #ffffff; padding: 4px 12px; border-radius: 12px; font-size: 13px; font-weight: bold; }
    .tag-fitness { background-color: #16a34a; color: #ffffff; padding: 4px 12px; border-radius: 12px; font-size: 13px; font-weight: bold; }
    .tag-reading { background-color: #d97706; color: #ffffff; padding: 4px 12px; border-radius: 12px; font-size: 13px; font-weight: bold; }
    .tag-work { background-color: #9333ea; color: #ffffff; padding: 4px 12px; border-radius: 12px; font-size: 13px; font-weight: bold; }
    .tag-other { background-color: #475569; color: #ffffff; padding: 4px 12px; border-radius: 12px; font-size: 13px; font-weight: bold; }

    /* Custom Gradient Submit Button */
    div.stButton > button, div[data-testid="stFormSubmitButton"] > button {
        background: linear-gradient(90deg, #2563eb 0%, #7c3aed 100%) !important;
        color: #ffffff !important;
        font-weight: bold !important;
        font-size: 16px !important;
        border: none !important;
        padding: 12px 24px !important;
        border-radius: 8px !important;
        width: 100% !important;
        box-shadow: 0 4px 14px rgba(37, 99, 235, 0.4) !important;
    }

    div.stButton > button:hover, div[data-testid="stFormSubmitButton"] > button:hover {
        background: linear-gradient(90deg, #1d4ed8 0%, #6d28d9 100%) !important;
        transform: translateY(-2px);
    }
    </style>
""",
    unsafe_allow_html=True,
)


# --- Helper Functions ---
def load_records():
    try:
        with open(FILENAME, "r") as file:
            return json.load(file)
    except (FileNotFoundError, json.JSONDecodeError):
        return []


def save_records(records):
    with open(FILENAME, "w") as file:
        json.dump(records, file, indent=4)


def parse_hours(duration_str):
    """Utility to safely extract numeric hours from user input text."""
    try:
        match = re.search(r"(\d+(\.\d+)?)", str(duration_str))
        if match:
            val = float(match.group(1))
            if "min" in str(duration_str).lower():
                return round(val / 60, 2)
            return val
    except Exception:
        pass
    return 1.0


records = load_records()

# --- Sidebar ---
st.sidebar.image(
    "https://cdn-icons-png.flaticon.com/512/3209/3209265.png", width=80
)
st.sidebar.title("Dashboard Navigation")
menu = st.sidebar.radio(
    "Go to", ["📌 Overview & Logs", "➕ Add New Entry", "📊 Insights"]
)

# --- Header ---
st.title("⚡ Daily Activity & Reflection Tracker")
st.caption("Track your growth, log activities, and keep moving forward.")
st.divider()

# --- SECTION 1: Overview & Logs ---
if menu == "📌 Overview & Logs":
    col1, col2, col3 = st.columns(3)

    total_logs = len(records)
    today_str = str(date.today())
    today_logs = sum(1 for r in records if r.get("date") == today_str)
    categories = len(set(r.get("category", "") for r in records))

    with col1:
        st.markdown(
            f"""
            <div class="metric-card">
                <span style="color:#94a3b8; font-size:14px;">Total Logs Saved</span>
                <h2 style="color:#38bdf8; margin:5px 0 0 0;">{total_logs}</h2>
            </div>
        """,
            unsafe_allow_html=True,
        )

    with col2:
        st.markdown(
            f"""
            <div class="metric-card">
                <span style="color:#94a3b8; font-size:14px;">Logged Today</span>
                <h2 style="color:#4ade80; margin:5px 0 0 0;">{today_logs}</h2>
            </div>
        """,
            unsafe_allow_html=True,
        )

    with col3:
        st.markdown(
            f"""
            <div class="metric-card">
                <span style="color:#94a3b8; font-size:14px;">Categories Tracked</span>
                <h2 style="color:#facc15; margin:5px 0 0 0;">{categories}</h2>
            </div>
        """,
            unsafe_allow_html=True,
        )

    st.subheader("📖 Activity Feed")

    # Category Filter
    selected_cat = st.selectbox(
        "Filter by Category:",
        ["All"] + list(set(r.get("category", "Other") for r in records)),
    )

    if not records:
        st.info("No records found yet. Go to 'Add New Entry' to create one!")
    else:
        for idx in range(len(records) - 1, -1, -1):
            item = records[idx]

            if (
                selected_cat != "All"
                and item.get("category", "Other") != selected_cat
            ):
                continue

            cat = item.get("category", "Other").lower()
            tag_class = (
                f"tag-{cat}"
                if cat in ["coding", "fitness", "reading", "work"]
                else "tag-other"
            )

            card_col, del_col = st.columns([6, 1])

            with card_col:
                st.markdown(
                    f"""
                    <div class="entry-card">
                        <div style="display: flex; justify-content: space-between; align-items: center;">
                            <span class="{tag_class}">{item.get('category', 'Other').upper()}</span>
                            <span style="color: #cbd5e1; font-size: 13px;">📅 {item.get('date')}</span>
                        </div>
                        <h4 style="margin: 10px 0 5px 0; color: #ffffff;">{item.get('activity')}</h4>
                        <span style="color: #38bdf8; font-size: 14px;">⏱️ Duration: <b style="color:#ffffff;">{item.get('duration')}</b></span>
                    </div>
                """,
                    unsafe_allow_html=True,
                )

            with del_col:
                st.write("")
                st.write("")
                if st.button("🗑️ Delete", key=f"del_{idx}"):
                    records.pop(idx)
                    save_records(records)
                    st.rerun()

# --- SECTION 2: Add New Entry ---
elif menu == "➕ Add New Entry":
    st.subheader("📝 Record New Daily Task")

    with st.form("entry_form", clear_on_submit=True):
        activity = st.text_input(
            "Activity Name", placeholder="e.g., Solved 2 LeetCode problems"
        )
        col1, col2 = st.columns(2)
        with col1:
            category = st.selectbox(
                "Category", ["Coding", "Fitness", "Reading", "Work", "Other"]
            )
        with col2:
            # Manual typing text box!
            duration_input = st.text_input(
                "Time Spent",
                placeholder="e.g., 1.5 hrs, 45 mins, 2 hours",
                value="1 hour",
            )

        submitted = st.form_submit_button("🚀 Submit Activity")

        if submitted:
            if activity and duration_input:
                calculated_hours = parse_hours(duration_input)
                new_entry = {
                    "date": str(date.today()),
                    "activity": activity,
                    "category": category,
                    "duration": duration_input,
                    "hours": calculated_hours,
                }
                records.append(new_entry)
                save_records(records)
                st.balloons()
                st.success("Entry recorded successfully!")
            else:
                st.warning("Please fill in both Activity and Duration.")

# --- SECTION 3: Insights ---
elif menu == "📊 Insights":
    st.subheader("📈 Total Hours Spent per Category")

    if records:
        cat_hours = {}
        for r in records:
            cat = r.get("category", "Other")
            hrs = r.get("hours") if "hours" in r else parse_hours(r.get("duration", "1"))
            cat_hours[cat] = round(cat_hours.get(cat, 0.0) + hrs, 2)

        st.bar_chart(cat_hours)
    else:
        st.info("Start logging activities to view visual analytics.")