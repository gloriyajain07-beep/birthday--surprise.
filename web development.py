import streamlit as st
import time

st.set_page_config(page_title="Birthday Surprise", page_icon="🎁")

st.title("🎉 I made something for you!")
st.write("Do you wanna see it?")

col1, col2 = st.columns(2)

with col1:
    yes = st.button("💜 Yes")

with col2:
    no = st.button("🙈 No")

if no:
    st.warning("Nice try 😂 You have to press YES!")

if yes:
    st.balloons()
    st.success("Happy Birthday! 🎂❤️")

    st.header("A little message for you")
    st.write("""
    You are amazing.
    I hope your day is filled with happiness,
    laughter and lots of cake! 🎂🎉
    """)

    time.sleep(1)

    st.image(
        "https://images.unsplash.com/photo-1464349095431-e9a21285b5f3",
        caption="Have a wonderful birthday!"
    )
    