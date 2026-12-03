import pandas as pd
import plotly.express as px
import streamlit as st

df=pd.read_csv('cleaned_datasets/eating_disorder.csv')

def show():
    country_totals = df.groupby('Country')[['Anorexia_Cases', 'Bulimia_Cases']].sum().reset_index()
    country_totals['Total_Cases'] = country_totals['Anorexia_Cases'] + country_totals['Bulimia_Cases']

    top14 = country_totals.sort_values(by='Total_Cases', ascending=False).head(14)
    fig = px.pie(
    top14,
    values='Total_Cases',
    names='Country',
    hole=0.5,
    title='Total Estimated Eating Disorder Cases by Regions (Anorexia + Bulimia)(Top 15 Regions)'
    )
    st.plotly_chart(fig, use_container_width=True)
    
    st.subheader("🌍 Eating Disorder Trends by Regions")
    countries = sorted(df['Country'].unique())
    selected_country = st.selectbox("Select a Country", countries)
    country_data = df[df['Country'] == selected_country]
    
    fig1 = px.line(country_data, x='Year', y='Anorexia_Cases',
               title=f"Anorexia Cases Over Time in {selected_country}")
    fig1.update_layout(xaxis=dict(dtick=1))
    st.plotly_chart(fig1, use_container_width=True)
    
    fig2 = px.line(country_data, x='Year', y='Bulimia_Cases',
               title=f"Bulimia Cases Over Time in {selected_country}")
    fig2.update_layout(xaxis=dict(dtick=1))
    st.plotly_chart(fig2, use_container_width=True)
    
    fig3 = px.area(country_data, x='Year', y=['Anorexia_Cases', 'Bulimia_Cases'],
               title=f"Combined Eating Disorder Trends in {selected_country}")
    fig3.update_layout(xaxis=dict(dtick=1))
    st.plotly_chart(fig3, use_container_width=True)
    
    
