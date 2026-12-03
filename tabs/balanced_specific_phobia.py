import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

def show():
    st.title("specific phobia Analysis Dashboard")

    
    df=pd.read_csv("balanced_specific_phobia_dataset.csv")

 
    df_clean=df.dropna(subset=['Country','Phobia Type','Severity','Treatment Sought','Age Group','Diagnosed']).copy()

    if df_clean['Diagnosed'].dtype=='object':
        df_clean['Diagnosed']=df_clean['Diagnosed'].apply(lambda x:1 if str(x).lower() in ['yes','true','1'] else 0)

    st.subheader("Cleaned Data Preview")
    st.dataframe(df_clean.head())

    
    st.subheader("Country of Diagnosis")
    country_diag=df_clean.groupby('Country')['Diagnosed'].sum().reset_index()
    fig_country=px.bar(country_diag,x='Country',y='Diagnosed',color='Country',
                       title='Number of Diagnosed Cases per Country',
                       text='Diagnosed')
    st.plotly_chart(fig_country,use_container_width=True)

    st.subheader("Age Group vs Phobia Type")
    age_phobia=df_clean.groupby(['Age Group','Phobia Type']).size().reset_index(name='Count')
    fig_age_phobia=px.bar(age_phobia,x='Age Group',y='Count',color='Phobia Type',
                          title='Age Group vs Phobia Type',
                          barmode='group')
    st.plotly_chart(fig_age_phobia,use_container_width=True)
    

   
    st.subheader("Phobia Type Distribution")
    phobia_dist=df_clean['Phobia Type'].value_counts().reset_index()
    phobia_dist.columns=['Phobia Type','Count']
    fig_phobia=px.bar(phobia_dist,x='Phobia Type',y='Count',color='Phobia Type',
                      title='Phobia Type Distribution')
    st.plotly_chart(fig_phobia,use_container_width=True)

    
    st.subheader("Sunburst Chart: Age Group → Treatment Sought")
    age_treat=df_clean.groupby(['Age Group','Treatment Sought']).size().reset_index(name='Count')
    fig_sunburst=px.sunburst(age_treat,
                             path=['Age Group','Treatment Sought'],
                             values='Count',
                             title='Age Group → Treatment Sought',
                             color='Treatment Sought',
                             color_discrete_map={'Yes':"#fc93b6",'No':"#ff486c"})
    fig_sunburst.update_traces(textinfo='label+value')
    st.plotly_chart(fig_sunburst,use_container_width=True)

    st.subheader("Treatment Sought by Severity")
    treat_severity=df_clean.groupby(['Severity','Treatment Sought']).size().reset_index(name='Count')
    fig_treat=px.bar(treat_severity,x='Severity',y='Count',color='Treatment Sought',
                     barmode='group',title='Treatment Sought by Severity')
    st.plotly_chart(fig_treat,use_container_width=True)


