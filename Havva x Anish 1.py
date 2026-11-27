import streamlit as st

# Page setup (browser tab title & icon)
st.set_page_config(page_title="Havva x Anish", page_icon="❤️", layout="centered")

# Custom CSS for clean UI/UX (works in both light & dark mode)
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #fff0f5 0%, #ffe4ec 50%, #fdf2f8 100%);
    }
    .love-card {
        background: #ffffff;
        padding: 28px;
        border-radius: 20px;
        box-shadow: 0 10px 30px rgba(219, 39, 119, 0.12);
        text-align: center;
        margin: 16px 0 20px 0;
        border: 1px solid #fbcfe8;
    }
    .love-card h1 {
        color: #db2777;
        font-size: 3.2rem;
        margin: 8px 0;
    }
    .love-card p {
        color: #4a2535;
        font-size: 1.1rem;
        margin: 0;
    }
    .special-note {
        background: linear-gradient(90deg, #ec4899, #f43f5e);
        color: #ffffff;
        padding: 16px 20px;
        border-radius: 14px;
        text-align: center;
        font-weight: 600;
        font-size: 1.05rem;
        margin-bottom: 16px;
        box-shadow: 0 6px 18px rgba(244, 63, 94, 0.25);
    }
    div.stButton > button, div.stFormSubmitButton > button {
        border-radius: 12px;
        font-weight: 600;
        padding: 0.6rem 1rem;
        border: 1px solid #f472b6;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

# Accounts
users = {
    "admin": "Havva0367",
    "havva": "Anish0367",
}

# Initialize session state (keeps you logged in when clicking buttons)
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    st.session_state.current_user = ""
    st.session_state.love_score = 100
    st.session_state.hugs = 0
    st.session_state.just_logged_in = False
    st.session_state.celebrate_200 = False
    st.session_state.hug_toast = False


# ---------------- LOGIN SCREEN ----------------
if not st.session_state.logged_in:
    st.markdown(
        """
        <div class="love-card">
            <p style="font-size: 2rem;">💌</p>
            <h2 style="color: #9d174d; margin-bottom: 6px;">Havva x Anish</h2>
            <p>Sign in to unlock the Love Calculator</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    with st.form("login_form"):
        login = st.text_input("Username", placeholder="Enter your username").strip().lower()
        password = st.text_input("Password", type="password", placeholder="Enter your password")
        submitted = st.form_submit_button("Unlock ❤️", use_container_width=True)

        if submitted:
            if login in users and users[login] == password:
                st.session_state.logged_in = True
                st.session_state.current_user = login
                st.session_state.just_logged_in = True
                st.rerun()
            else:
                st.error("Login failed! Check your username and password.")

# ---------------- MAIN DASHBOARD ----------------
else:
    user = st.session_state.current_user
    score = st.session_state.love_score

    # One-time animations/toasts after rerun
    if st.session_state.just_logged_in:
        st.balloons()
        st.session_state.just_logged_in = False
    if st.session_state.celebrate_200:
        st.balloons()
        st.toast("200% unlocked! Ring shopping time 💍")
        st.session_state.celebrate_200 = False
    if st.session_state.hug_toast:
        st.toast("Virtual hug delivered! 🤍")
        st.session_state.hug_toast = False

    st.markdown(f"<h2 style='text-align:center; color:#831843;'>Welcome, {user.title()} ✨</h2>", unsafe_allow_html=True)

    # Special message for Havva
    if user == "havva":
        st.markdown(
            '<div class="special-note">Special message: Havva, Havva iyi ki varsın! Sen seviyorum! ❤️</div>',
            unsafe_allow_html=True,
        )

    # Dynamic message from your original logic
    if score >= 200:
        status_msg = "💍 You should just get married!"
    elif score >= 100:
        status_msg = "🔥 You are a perfect match, you should huss him up!"
    else:
        status_msg = "💬 You might need to work on your relationship."

    # Score Card
    st.markdown(
        f"""
        <div class="love-card">
            <p style="text-transform: uppercase; letter-spacing: 1.5px; font-size: 0.85rem; color: #9d174d;">Love Score</p>
            <h1>{score}%</h1>
            <p>{status_msg}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Visual progress bar toward 200%
    st.progress(min(score, 200) / 200)
    if score < 200:
        st.caption(f"{200 - score}% away from unlocking the secret marriage tier...")
    else:
        st.caption("Max tier unlocked! ✨")

    st.write("")

    # Interactive Buttons
    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("❤️ Boost +25%", use_container_width=True):
            st.session_state.love_score += 25
            if st.session_state.love_score == 200:
                st.session_state.celebrate_200 = True
            st.rerun()

    with col2:
        if st.button(f"🤗 Hug ({st.session_state.hugs})", use_container_width=True):
            st.session_state.hugs += 1
            st.session_state.hug_toast = True
            st.rerun()

    with col3:
        if st.button("🔄 Reset", use_container_width=True):
            st.session_state.love_score = 100
            st.rerun()

    # Interactive Secret Envelope
    st.write("")
    with st.expander("💌 Open Secret Note"):
        st.write("Built from scratch in Python just for you. Tap **Boost +25%** until it hits 200%!")

    st.divider()

    # Log Out Button
    if st.button("Log Out", use_container_width=True):
        st.session_state.logged_in = False
        st.session_state.current_user = ""
        st.session_state.love_score = 100
        st.session_state.hugs = 0
        st.rerun()