import streamlit as st
import random

st.title("🎯 Number Guessing Game")

# Initialize the secret number in session state
if "secret_number" not in st.session_state:
    st.session_state.secret_number = random.randint(1, 100)

if "message" not in st.session_state:
    st.session_state.message = ""

st.write("I'm thinking of a number between **1 and 100**. Can you guess it?")

# User input
guess = st.number_input("Enter your guess:", min_value=1, max_value=100, step=1)

# Guess button
if st.button("Guess"):
    if guess < st.session_state.secret_number:
        st.session_state.message = "🔼 Too low! Try again."
    elif guess > st.session_state.secret_number:
        st.session_state.message = "🔽 Too high! Try again."
    else:
        st.session_state.message = "🎉 Correct! You guessed it!"
        
    st.write(st.session_state.message)

# Reset button
if st.button("Restart Game"):
    st.session_state.secret_number = random.randint(1, 100)
    st.session_state.message = "🔄 Game restarted! Guess the new number."
    st.write(st.session_state.message)
