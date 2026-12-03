import streamlit as st
import pandas as pd
import plotly.express as px

# Load dataset
df=pd.read_csv('cleaned_datasets/panic_disorder_survey_large.csv')


def show():
   
    # 1️⃣ Country-wise Panic Disorder (bar chart)
    country_data=df.groupby('Country')['Panic Disorder'].mean().reset_index()
    fig_country=px.bar(country_data,x='Country',y='Panic Disorder',color='Country',
                       title='Country-wise Panic Disorder Rate',text_auto='.2%',
                       color_discrete_sequence=px.colors.qualitative.Set3)
    st.plotly_chart(fig_country,use_container_width=True)

    # 2️⃣ Dropdown for Age Group selection
    age_selected=st.selectbox('Select Age Group to Analyze:',df['Age Group'].unique())
    filtered_df=df[df['Age Group']==age_selected]

    # Columns for two graphs
    col1,col2=st.columns(2)

    # 3️⃣ Sunburst chart (Country → Panic Disorder → Age Group)
    with col1:
        st.subheader('🌍 Country → Panic Disorder')
        sunburst_data=filtered_df.copy()
        sunburst_data['Panic Disorder']=sunburst_data['Panic Disorder'].replace({1:'Has Disorder',0:'No Disorder'})
        fig_sun=px.sunburst(sunburst_data,path=['Country','Panic Disorder'],
        color='Panic Disorder',
        color_discrete_map={'Has Disorder':'#ff4d4d','No Disorder':'#4d79ff'},
        title=f'Sunburst for {age_selected} Age Group')
        st.plotly_chart(fig_sun,use_container_width=True)

    # 4️⃣ Pie chart (Male vs Female ratio among panic disorder cases)
    with col2:
        st.subheader('👫 Gender Ratio of Panic Disorder')
        gender_data=filtered_df[filtered_df['Panic Disorder']==1]['Gender'].value_counts().reset_index()
        gender_data.columns=['Gender','Count']
        fig_pie=px.pie(gender_data,names='Gender',values='Count',color='Gender',
                       color_discrete_sequence=px.colors.qualitative.Pastel,
                       title=f'Gender Ratio ({age_selected})')
        st.plotly_chart(fig_pie,use_container_width=True)

    st.divider()
    
