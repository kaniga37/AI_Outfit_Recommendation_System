import streamlit as st
import pandas as pd
import time
import base64
import sqlite3

# ----------------------------
# PAGE CONFIG
# ----------------------------
st.set_page_config(
    page_title="AI Fashion Stylist",
    page_icon="👗",
    layout="wide"
)

# ----------------------------
# BACKGROUND FUNCTION
# ----------------------------
def set_bg(image_file):

    with open(image_file, "rb") as image:
        encoded = base64.b64encode(
            image.read()
        ).decode()

    st.markdown(
        f"""
        <style>

        .stApp {{
            background-image:
            url("data:image/jpg;base64,{encoded}");

            background-size: cover;
            background-position: center;
            background-attachment: fixed;
        }}

        .glass {{
            background: rgba(255,255,255,0.20);
            backdrop-filter: blur(20px);
            padding: 30px;
            border-radius: 25px;
            text-align: center;
            box-shadow: 0px 0px 20px rgba(255,255,255,0.4);
        }}

        </style>
        """,
        unsafe_allow_html=True
    )

# ----------------------------
# SESSION STATE
# ----------------------------
if "page" not in st.session_state:
    st.session_state.page = "login"

if "username" not in st.session_state:
    st.session_state.username = ""

if "gender" not in st.session_state:
    st.session_state.gender = ""

# ----------------------------
# LOGIN PAGE
# ----------------------------
if st.session_state.page == "login":

    set_bg("images/login-bg.jpg")

    st.markdown(
        """
        <div class="glass">

        <h1>
        ✨ AI Fashion Stylist ✨
        </h1>

        <h3>
        Your Personal Fashion Assistant
        </h3>

        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")
    st.write("")

    username = st.text_input("👤 Username")

    password = st.text_input(
        "🔒 Password",
        type="password"
    )

    st.write("")

    if st.button(
        "✨ Login",
        use_container_width=True
    ):

        if username.strip() == "":

            st.warning(
                "Please enter username"
            )

        else:

            st.session_state.username = username

            conn = sqlite3.connect("fashion.db")
            cursor = conn.cursor()

            cursor.execute(
                "INSERT INTO users(username, gender) VALUES (?, ?)",
                (username, "")
            )

            conn.commit()
            conn.close()

            st.session_state.page = "gender"

            st.rerun()

# ----------------------------
# GENDER PAGE
# ----------------------------
elif st.session_state.page == "gender":

    set_bg("images/gender-bg.jpg")

    st.markdown(
        """
        <div class="glass">

        <h1>
        Choose Your Style
        </h1>

        <h3>
        Select who you are
        </h3>

        </div>
        """,
        unsafe_allow_html=True
    )

    st.write("")
    st.write("")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown(
            """
            ### 👑 Girl

            Fashion • Beauty • Style
            """
        )

        if st.button(
            "Select Girl",
            use_container_width=True
        ):

            st.session_state.gender = "Girl"

            conn = sqlite3.connect("fashion.db")
            cursor = conn.cursor()

            cursor.execute(
                "UPDATE users SET gender=? WHERE username=?",
                ("Girl", st.session_state.username)
            )

            conn.commit()
            conn.close()

            st.session_state.page = "welcome"

            st.rerun()

    with col2:

        st.markdown(
            """
            ### 😎 Boy

            Fashion • Confidence • Style
            """
        )

        if st.button(
            "Select Boy",
            use_container_width=True
        ):

            st.session_state.gender = "Boy"

            conn = sqlite3.connect("fashion.db")
            cursor = conn.cursor()

            cursor.execute(
                "UPDATE users SET gender=? WHERE username=?",
                ("Boy", st.session_state.username)
            )

            conn.commit()
            conn.close()

            st.session_state.page = "welcome"

            st.rerun()
# ----------------------------
# WELCOME PAGE
# ----------------------------
elif st.session_state.page == "welcome":

    if st.session_state.gender == "Girl":

        set_bg("images/girl-bg.jpg")

        st.markdown(
            f"""
            <div style="
            text-align:center;
            margin-top:250px;
            font-size:70px;
            color:white;
            font-weight:bold;">
            ✨ HELLO GORGEOUS
            <span style="color:gold;">
            {st.session_state.username.upper()}
            </span>
            ✨
            </div>
            """,
            unsafe_allow_html=True
        )

    else:

        set_bg("images/boy-bg.jpg")

        st.markdown(
            f"""
            <div style="
            text-align:center;
            margin-top:250px;
            font-size:70px;
            color:white;
            font-weight:bold;">
            😎 HELLO HANDSOME
            <span style="color:gold;">
            {st.session_state.username.upper()}
            </span>
            😎
            </div>
            """,
            unsafe_allow_html=True
        )

    time.sleep(4)

    if st.session_state.gender == "Girl":
        st.session_state.page = "girl_outfit"
    else:
        st.session_state.page = "boy_outfit"

    st.rerun()
# ----------------------------
# GIRL OUTFIT PAGE
# ----------------------------
elif st.session_state.page == "girl_outfit":

    set_bg("images/girl-bg.jpg")

    st.markdown(
        f"""
        <div class="glass">
        <h1>👗 Girl Fashion Stylist</h1>
        <h3 style="color:gold;">
        Welcome {st.session_state.username}
        </h3>
        </div>
        """,
        unsafe_allow_html=True
    )

    girl_data = pd.read_csv("girl_outfits.csv")

    col1, col2 = st.columns(2)

    with col1:
        occasion = st.selectbox(
            "🎉 Occasion",
            ["Wedding", "Party", "College"]
        )

    with col2:
        color = st.selectbox(
            "🎨 Color",
            ["Pink", "Blue", "Black"]
        )

    mood = st.selectbox(
        "💖 Mood",
        ["Cute", "Elegant", "Casual"]
    )

    if st.button(
        "👗 Recommend Outfit",
        use_container_width=True
    ):

        result = girl_data[
            (girl_data["Occasion"] == occasion)
            &
            (girl_data["Color"] == color)
            &
            (girl_data["Mood"] == mood)
        ]

        if not result.empty:

            image_path = "images/girls/" + result.iloc[0]["Image"]

            st.success("✨ Perfect Outfit Found!")

            c1, c2, c3 = st.columns([1,2,1])

            with c2:
                st.image(
                    image_path,
                    width=300
                )

            st.balloons()

        else:
            st.error("No outfit found")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("🔄 Recommend Again"):
            st.rerun()

    with col2:
        if st.button("🚪 Logout"):
            st.session_state.page = "login"
            st.rerun()
            # ----------------------------
# ----------------------------
# BOY OUTFIT PAGE
# ----------------------------
# ----------------------------
# BOY OUTFIT PAGE
# ----------------------------
elif st.session_state.page == "boy_outfit":

    set_bg("images/boy-bg.jpg")

    st.markdown(
        f"""
        <div class="glass">
        <h1>😎 Boy Fashion Stylist</h1>
        <h3 style="color:gold;">
        Welcome {st.session_state.username}
        </h3>
        </div>
        """,
        unsafe_allow_html=True
    )

    boy_data = pd.read_csv("boy_outfits.csv")

    col1, col2 = st.columns(2)

    with col1:
        occasion = st.selectbox(
            "🎉 Occasion",
            ["Wedding", "Party", "College"]
        )

    with col2:
        color = st.selectbox(
            "🎨 Color",
            ["Blue", "Black", "White"]
        )

    mood = st.selectbox(
        "😎 Mood",
        ["Formal", "Cool", "Casual"]
    )

    if st.button(
        "😎 Recommend Outfit",
        use_container_width=True
    ):

        result = boy_data[
            (boy_data["Occasion"] == occasion)
            &
            (boy_data["Color"] == color)
            &
            (boy_data["Mood"] == mood)
        ]

        if not result.empty:

            image_path = "images/boys/" + result.iloc[0]["Image"]

            st.success("✨ Perfect Outfit Found!")

            c1, c2, c3 = st.columns([1,2,1])

            with c2:
                st.image(
                    image_path,
                    width=300
                )

            st.balloons()

        else:
            st.error("No outfit found")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("🔄 Recommend Again"):
            st.rerun()

    with col2:
        if st.button("🚪 Logout"):
            st.session_state.page = "login"
            st.rerun()