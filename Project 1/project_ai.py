# filepath: c:\Users\hp\OneDrive\Desktop\PYTHON\Project 1\project_ai_web.py
import streamlit as st
import random

SYMBOLS = {'Rock': '🪨', 'Paper': '📄', 'Scissors': '✂️'}
choices = list(SYMBOLS.keys())

st.title("Rock, Paper, Scissors Game 🕹️")
st.write("Choose your move:")

user_choice = st.selectbox("Your Choice", choices)
if st.button("Play!"):
    computer_choice = random.choice(choices)
    st.write(f"You chose: {SYMBOLS[user_choice]} {user_choice}")
    st.write(f"Computer chose: {SYMBOLS[computer_choice]} {computer_choice}")

    if user_choice == computer_choice:
        st.success("It's a tie!")
    elif (user_choice == 'Rock' and computer_choice == 'Scissors') or \
         (user_choice == 'Scissors' and computer_choice == 'Paper') or \
         (user_choice == 'Paper' and computer_choice == 'Rock'):
        st.balloons()
        st.success("You Win!")
    else:
        st.error("Computer Wins!")