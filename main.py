import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(layout="wide", page_title='Startup Analysis')

df = pd.read_csv('startup_cleaned.csv')
df['date'] = pd.to_datetime(df['date'], format='%d/%m/%Y', errors='coerce')
df['month'] = df['date'].dt.month

def load_overall_analysis():

    #total investment amount
    total = round(df['amount'].sum())

    # max amount infused in a startup
    max_funding = df.groupby('startup')['amount'].max().sort_values(ascending=False).head(1).values[0]

    # min amount infused in a startup
    min_funding = df.groupby('startup')['amount'].min().sort_values(ascending=True).head(1).values[0]

    # avg ticket size
    avg_funding = df.groupby('startup')['amount'].sum().mean()

    # total funded startup
    num_startups = df['startup'].nunique()


    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric('Total', str(total) + ' Cr')
    with col2:
        st.metric('Max Funding', str(max_funding) + ' Cr', '%')
    with col3:
        st.metric('Min Funding', str(min_funding) + ' Cr', '-%')
    with col4:
        st.metric('Avg', str(round(avg_funding)) + ' Cr', '%')

    # Total Funded Startup
    num_startups = df['startup'].nunique()

    st.metric('Funded Startups', str(num_startups))

def load_investor_details(investor):
    st.title(investor)
    # Most recent Investments
    recent_investment = df[df['investors'].str.contains(investor)][['date', 'startup', 'vertical', 'city', 'round', 'amount']]
    st.subheader('Most Recent Investment')
    st.dataframe(recent_investment)

    col1, col2 = st.columns(2)
    with col1:
        # Biggest Investments
        big_investment = df[df['investors'].str.contains(investor)].groupby('startup')['amount'].sum().sort_values(ascending=False).head()
        st.subheader('Biggest Investment')
        #st.dataframe(big_investment)

        fig, ax = plt.subplots()
        ax.bar(big_investment.index, big_investment.values)
        st.pyplot(fig)

    with col2:
        vertical_series = df[df['investors'].str.contains(investor)].groupby('vertical')['amount'].sum()

        st.subheader('Sectors invested in: ' )
        fig1, ax1 = plt.subplots()
        ax1.pie(vertical_series, labels = vertical_series.index, autopct="%0.01f")
        st.pyplot(fig1)

    col3, col4 = st.columns(2)
    with col3:
        city_invested = df[df['investors'].str.contains(investor)].groupby('city')['amount'].sum()
        st.subheader('Cities Invested in:')

        fig2, ax2 = plt.subplots()
        ax2.pie(city_invested, labels=city_invested.index, autopct="%0.01f")
        st.pyplot(fig2)

    with col4:
        rounds = df[df['investors'].str.contains(investor)].groupby('round')['amount'].sum()
        st.subheader('Rounds:')

        fig2, ax2 = plt.subplots()
        ax2.pie(rounds, labels=rounds.index, autopct="%0.01f")
        st.pyplot(fig2)






st.sidebar.title('Startup Funding Analysis')

option = st.sidebar.selectbox('Services', ['Overall Analysis', 'Startup', 'Investor'])

if option == 'Overall Analysis':
    st.title('Overall Analysis')
    btn0 = st.sidebar.button('Show Overall Analysis')
    if btn0:
        load_overall_analysis()

elif option == 'Startup':
    st.sidebar.selectbox('Select Startup', sorted(df['startup'].unique().tolist()))
    btn1 = st.sidebar.button('Find Startup Details')
    st.title('Startup')
else:
    df['Investors Name'] = df['investors'].fillna('Undisclosed')
    selected_investor = st.sidebar.selectbox('Select Startup', sorted(set(df['investors'].str.split(',').sum())))
    btn2 = st.sidebar.button('Find Startup Details')
    if btn2:
        load_investor_details(selected_investor)
