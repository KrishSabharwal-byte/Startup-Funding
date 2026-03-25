import streamlit as st
import pandas as pd

# Text Utility
st.title('Startup Dashboard')
st.header('Learning Streamlit')
st.subheader('About')

st.write('Normal Text')

st.markdown('''
    ### My fav movies 
    - Mission Impossible
    - Dhurandhar
    - Avengers''')

st.code("""
def foo(input):
    return foo**2

x = foo(2)
""")

st.latex('x^2 + y^2 + 2 = 0')

# Display Utility

df = pd.DataFrame({'Name': ['Harshit', 'Veeral', 'Krish'],
                   'Marks': [89, 98, 96],
                   'Package': [20, 25, 50]
                   })
st.dataframe(df)

st.metric('Revenue', 'Rs 3L', '-3%')

st.json({'Name': ['Harshit', 'Veeral', 'Krish'],
         'Marks': [89, 98, 96],
         'Package': [20, 25, 50]
         })

st.image('Pic1.jpg')

st.sidebar.title('Sidebar Title')

col1, col2 = st.columns(2)
with col1:
    st.image('Pic1.jpg')
with col2:
    st.image('Pic1.jpg')

st.error('Login Falied')
st.success('Login Successful')
st.info('Registered User')
st.warning('Secure Password')

email = st.text_input('Email')
number = st.number_input('Age')
date = st.date_input('Date')

email = st.text_input('Email')
password = st.text_input('password')
gender = st.selectbox('Gender',['Male','Female'])

btn = st.button('Login')

if btn:
    if email == 'krish@gmail.com' and password =='1234':
        st.success('Login Successful')
        st.balloons()
    else:
        st.error('Login Failed')

file = st.file_uploader('Upload File')

if file is not None:
    df = pd.read_csv(file)
    st.dataframe(df.describe())