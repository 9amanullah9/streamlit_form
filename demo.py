import pandas as pd
import streamlit as st

st.set_page_config('std_form',layout='centered')

st.title('Student Form ')
st.write('Write your name and marks')

with st.form('marks_form'):
    name = st.text_input('student name',value='')
    python = st.number_input('Enter your python marks(out of 100)', min_value=0 , max_value=100)
    C = st.number_input('Enter your C marks(out of 100)', min_value=0 , max_value=100)
    R = st.number_input('Enter your R marks(out of 100)', min_value=0 , max_value=100)
    submit = st.form_submit_button('submit')

def std_percentage(marks):
    return round((sum(marks)/ 300)*100,2)

def std_grade(pct):
    if pct>= 80:
        return  'A'
    elif pct>= 60:
        return'B'
    elif pct> 40:
        return'C'
    else:
        return'F'
if submit:
    marks = [python, C, R]
    pct = std_percentage(marks)
    grade = std_grade(pct)
    st.subheader(f"Student name is {name}")
    st.write(f"your percentage is {pct}%")
    st.write(f"your grade is {grade}")
    df = pd.DataFrame({'subject':['python','C','R'],
                   'marks ':marks})

    st.table(df)