import streamlit as st
import plotly.express as px
import pandas as pd


df=pd.read_csv("Dataset_with_Anxiety_and_depression.csv")
df['Depressive_Disorders_%_of_Population'] = df['Depressive_Disorders_%_of_Population'].str.rstrip('%').astype(float)
df['Anxiety_Disorders_%_of_Population'] = df['Anxiety_Disorders_%_of_Population'].str.rstrip('%').astype(float)

df['Depressive_Disorders_Total_Cases'] = pd.to_numeric(df['Depressive_Disorders_Total_Cases'], errors='coerce')
df['Anxiety_Disorders_Total_Cases'] = pd.to_numeric(df['Anxiety_Disorders_Total_Cases'], errors='coerce')

df.columns = df.columns.str.strip()

def show():
   
    top10 = df.sort_values(by='Depressive_Disorders_Total_Cases', ascending=False).head(10)
    fig = px.bar(
        top10,
        x='Depressive_Disorders_Total_Cases',
        y='Country',
        orientation='h',
        title='Top 10 Countries with Highest Depression Cases',
        color='Country',
        labels={'Depressive_Disorders_Total_Cases': 'Total Depression Cases', 'Country': 'Country'}
    )

    fig.update_layout(yaxis=dict(autorange="reversed")) 
    st.plotly_chart(fig)
    

    top10 = df.sort_values(by='Depressive_Disorders_%_of_Population', ascending=False).head(10)
    fig1 = px.sunburst(
        top10,
        path=['Country','Depressive_Disorders_%_of_Population'],
        values='Depressive_Disorders_%_of_Population',
        title='Top 10 Countries by Depression % of Population',
        color='Depressive_Disorders_%_of_Population',
        color_continuous_scale='RdBu'
    )
    st.plotly_chart(fig1, use_container_width=False, width=1000, height=1000)

    top = df.copy()
    top['Total_Mental_Health_Cases'] = top['Depressive_Disorders_Total_Cases'] + top['Anxiety_Disorders_Total_Cases']
    top10 = top.sort_values(by='Total_Mental_Health_Cases', ascending=False).head(10)
    df_melted = top10.melt(
        id_vars='Country',
        value_vars=['Depressive_Disorders_Total_Cases', 'Anxiety_Disorders_Total_Cases'],
        var_name='Disorder Type',
        value_name='Total Cases'
    )
    df_melted['Disorder Type'] = df_melted['Disorder Type'].replace({
        'Depressive_Disorders_Total_Cases': 'Depression',
        'Anxiety_Disorders_Total_Cases': 'Anxiety'
    })

    fig2= px.bar(
        df_melted,
        x='Country',
        y='Total Cases',
        color='Disorder Type',
        barmode='group',
        title='Top 10 Countries: Depression vs Anxiety Total Cases',
    )

    st.plotly_chart(fig2, use_container_width=True)
    
    top10 = df.sort_values(by='Anxiety_Disorders_Total_Cases', ascending=False).head(10)
    fig = px.pie(
        top10,
        names='Country',
        values='Anxiety_Disorders_Total_Cases',
        hole=0.4,  
        title='Top 10 Countries with Highest Anxiety Cases'
    )

    st.plotly_chart(fig, use_container_width=True)
    
