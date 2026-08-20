import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Sales Dashboard",
    layout="wide")

st.header("📊Interactive Sales Dashboard")

st.markdown("""
This interactive dashboard provides an overview of sales performance. Use the filters in the sidebar 
to explore the data and gain deeper insights.
""")

df = pd.read_csv('Online Sales Data.csv')

st.sidebar.header( '🔎Filter Data')
region_filter = st.sidebar.multiselect('select_region(s)',options=df['Region'].unique(),default=df['Region'].unique())
product_filter = st.sidebar.multiselect('select_product(s)',options=df['Product Category'].unique(),default=df['Product Category'].unique())

filtered_df = df[(df['Region'].isin(region_filter))&(df['Product Category'].isin(product_filter))]

st.markdown(f'##### Region Selected:{region_filter} \n ##### Product Selected:{product_filter}')

col1,col2,col3=st.columns(3)
with col1:
    total_sales = filtered_df["Total Revenue"].sum()
    st.metric('Total Revenue' ,f'${total_sales:.2f}')

with col2:
    avg_sales = filtered_df["Total Revenue"].mean()
    st.metric('Average Revenue' ,f'${avg_sales:.2f}')

with col3:
    total_units = filtered_df["Units Sold"].sum()
    st.metric('Total Units Sold' ,f'{total_units:.2f}')

tab1,tab2=st.tabs(['📦Sales by Product','🌍Sales by Region'])
with tab1:
    st.subheader('Sales by Product')
    product_data = filtered_df.groupby('Product Category')['Total Revenue'].sum().reset_index()
    fig1 = px.bar(product_data,
                  x='Product Category',
                  y='Total Revenue', 
                  color='Product Category', 
                  text= 'Total Revenue')
    st.plotly_chart(fig1)

with tab2:
    st.subheader('Sales by Region')
    region_data = filtered_df.groupby('Region')['Total Revenue'].sum().reset_index()
    fig2 = px.pie(region_data,
                  names='Region',
                  values='Total Revenue', 
                  title= 'Sales by Region')
    st.plotly_chart(fig2)