import streamlit as st
import random
st.title("PASSWORD ANALYSER")
password=st.text_input("enter password",type="password")
#st.button("validate")
if st.button("validate"):
    upper=lower=digit=special=False
    for ch in password:
        if ch.isupper():
            upper=True
        elif ch.islower():
            lower=True
        elif ch.isdigit():
            digit=True
        else:
            special=True
    if len(password)>8 and upper and lower and special and digit:
        st.success("Strong password")
    else:
        st.error("invalid")
    if len(password)<8:
        st.write("length less than 8")
    if not upper:
        st.write("must contain upper")
    if not lower:
        st.write("must contain lower")
    if not special:
        st.write("must contain special")
    if not digit:
        st.write("must contain digit")
    

    