import streamlit as st

st.title("My Streamlit App")
st.header("This is my First Streamlit App")
st.subheader("welcome")
st.write(" # hello user")
st.text(" # Welcome to my Streamlit application! This is a simple app to demonstrate the capabilities of Streamlit.")
st.markdown("text file")
x =10
st.write(x)

st.success("This is a success message!")
st.error("This is an error message!")
st.warning("This is a warning message!")
st.info("This is an info message!")

st.text_input("Enter your name", key="name")
n=st.number_input("Enter a number", key="number")

if n!=0:
    st.write("the number is:",n)
else:
    st.write(" ")



n1=st.number_input("enter a number1")
n2 =st.number_input("enter a number2")
st.write("The sum of the two numbers is:", n1+n2)

account_type =st.selectbox(
"Select your account type",
["Savings", "Current", "Fixed Deposit"])
st.write("You selected:", account_type)

gender = st.radio(
"Select your gender",
["Male","Female","Other"])
st.write("You selected:", gender)

agree = st.checkbox("I agree")

if st.button("Submit"):
    st.write("Form submitted!")

col1,col2 =st.columns(2)
with col1:
    st.header("Column 1")
    st.write("left")
    st.write("left")
    st.write("left")
    st.write("left")

with col2:
    st.header("Column 2")
    st.write("right")
    st.write("right")
    st.write("right")
    st.write("right")


choice = st.sidebar.selectbox(
    "Menu",
    ["Home", "Deposit", "withdraw", "Transfer"]
)


st.title("Main Page")
st.write("This is the main content area.")

st.sidebar.title("Sidebar Options")
st.sidebar.write("Hello from the sidebar!")

name = st.sidebar.text_input("Enter your name:")
age = st.sidebar.number_input("Enter your age:", 0, 100)

st.write("Name:", name)
st.write("Age:", age)
st.badge("New")

