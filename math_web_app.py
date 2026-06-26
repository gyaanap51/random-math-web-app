import random
import streamlit as st

st.title("Random Math Problem Generator")
st.write("Practice addition and subtraction!")

# Create random numbers only once
if "num1" not in st.session_state:
    st.session_state.num1 = random.randint(1, 50)
    st.session_state.num2 = random.randint(1, 50)

# Function to create a new problem
def new_problem():
    st.session_state.num1 = random.randint(1, 50)
    st.session_state.num2 = random.randint(1, 50)

# Get numbers from memory
num1 = st.session_state.num1
num2 = st.session_state.num2

num3 = max(num1, num2)
num4 = min(num1, num2)

addsol = num1 + num2
minussol = num3 - num4

st.subheader("Solve these problems")

useraddsol = st.number_input(
    f"What is {num1} + {num2}?",
    step=1
)

userminussol = st.number_input(
    f"What is {num3} - {num4}?",
    step=1
)

if st.button("Check Answers"):
    if useraddsol == addsol and userminussol == minussol:
        st.success("Good job! Both answers are correct!")
        st.balloons()

    elif useraddsol != addsol and userminussol == minussol:
        st.warning("Addition is incorrect, but subtraction is correct. Try again.")

    elif useraddsol == addsol and userminussol != minussol:
        st.warning("Subtraction is incorrect, but addition is correct. Try again.")

    else:
        st.error("Both are wrong. Try again.")

if st.button("New Problem"):
    new_problem()
    st.rerun()