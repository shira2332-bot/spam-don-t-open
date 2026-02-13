import streamlit as st
import random
import time

st.set_page_config(page_title="ולנטיין 💘", page_icon="💘", layout="centered")

st.markdown(
    """
    <style>
      .big-title { font-size: 44px; font-weight: 800; text-align: center; margin-top: 10px; }
      .sub { font-size: 22px; text-align: center; opacity: 0.9; margin-bottom: 25px; }
      .hearts { font-size: 34px; text-align: center; line-height: 1.25; }
      .btns { margin-top: 10px; }
    </style>
    """,
    unsafe_allow_html=True
)

# מצב ראשוני
if "stage" not in st.session_state:
    st.session_state.stage = "ask"  # ask / yes / no

# מסך "כניסה" - השאלה
if st.session_state.stage == "ask":
    st.markdown('<div class="big-title">האם תהיה הולנטיין שלי?</div>', unsafe_allow_html=True)
    c1, c2 = st.columns(2)

    with c1:
        if st.button("כן 💖", use_container_width=True):
            st.session_state.stage = "yes"
            st.rerun()

    with c2:
        if st.button("לא 🙃", use_container_width=True):
            st.session_state.stage = "no"
            st.rerun()

# אם ענו "כן"
elif st.session_state.stage == "yes":
    st.markdown('<div class="big-title" 💘</div>', unsafe_allow_html=True)

    # אפקט לבבות "נופלים" קטן
    placeholder = st.empty()
    for _ in range(18):
        hearts_line = " ".join(random.choice(["💖","💘","❤️","💕","💗","😍"]) for _ in range(14))
        placeholder.markdown(f'<div class="hearts">{hearts_line}</div>', unsafe_allow_html=True)
        time.sleep(0.08)

    st.balloons()

    if st.button("חזרה להתחלה"):
        st.session_state.stage = "ask"
        st.rerun()

# אם ענו "לא"
else:
    st.markdown('<div class="big-title">חבל 😌</div>', unsafe_allow_html=True)
    st.markdown('<div class="sub">אין לך בחירה.</div>', unsafe_allow_html=True)

    st.markdown('<div class="hearts">💘 💘 💘</div>', unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        if st.button("טוב נו… כן 😅", use_container_width=True):
            st.session_state.stage = "yes"
            st.rerun()
    with c2:
        if st.button("חזרה", use_container_width=True):
            st.session_state.stage = "ask"
            st.rerun()
