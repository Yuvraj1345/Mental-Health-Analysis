import pandas as pd
import streamlit as st
import plotly.express as px

df = pd.read_csv("cleaned_datasets/psychosis.csv")

def show():
    st.subheader("Diagnosis Count by Age Group")
    diagnosed_df = df[df["Diagnosed"] == 1]

    age_group_counts = diagnosed_df["Age Group"].value_counts().sort_index()
    age_group_df = age_group_counts.reset_index()
    age_group_df.columns = ["Age Group", "Count"]


    fig = px.bar(
    age_group_df,
    x="Age Group",
    y="Count",
    labels={"Count": "Number of Diagnosed Cases"},
    text="Count",
    color='Age Group'
    )

    fig.update_traces(textposition="outside")
    fig.update_layout(xaxis_title="Age Group", yaxis_title="Diagnosed Count")
    st.plotly_chart(fig,use_container_width=False)
   
       
    st.subheader("Sunburst Chart: Country → Gender → Primary Symptom") 
    diagnosed_df = df[df['Diagnosed'] == 1]

    fig1 = px.sunburst(
    diagnosed_df,
    path=['Country', 'Gender', 'Primary Symptom'],
    color='Primary Symptom',
    width=900,
    height=700
     )
    st.plotly_chart(fig1,use_container_width=False)
    
    st.subheader("Distribution of Trigger Causes")
    trigger_cause_counts = df['Trigger Cause'].value_counts().reset_index()
    trigger_cause_counts.columns = ['Trigger Cause', 'Count']
    fig2 = px.pie(
    trigger_cause_counts,
    names='Trigger Cause',
    values='Count',
    hole=0.5, 
     )
    st.plotly_chart(fig2)
    
    st.subheader("Primary Symptom by Age Group")
    symptom_age_data = (
    df[df['Diagnosed'] == 1]
    .groupby(['Country', 'Age Group', 'Primary Symptom'])
    .size()
    .reset_index(name='Count')
     )
    
    fig3 = px.bar(
    symptom_age_data,
    x='Age Group',
    y='Count',
    color='Primary Symptom',
    animation_frame='Country', 
    category_orders={'Age Group': sorted(df['Age Group'].unique())}
    )

    fig3.update_layout(
    xaxis_title='Age Group',
    yaxis_title='Diagnosed Count'
    )
    st.plotly_chart(fig3)
 
    
