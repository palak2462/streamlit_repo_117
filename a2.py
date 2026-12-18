import streamlit as st
x=st.radio(label='Are you a student',
options=['yes','no'])

if x=='yes':
    st.write("student")
else:
    st.write('not student')

st.title('loan Approval App')


st.balloons()
st.button('check')


name = st.text_input("Enter your Name")
age = st.number_input("Enter your Age", min_value=1, max_value=100, value=18)
salary = st.number_input("Monthly Salary (₹)", min_value=0, value=25000)
loan_amount = st.number_input("Loan Amount (₹)", min_value=0, value=100000)
credit_score = st.number_input("Credit Score", min_value=300, max_value=900, value=650)

