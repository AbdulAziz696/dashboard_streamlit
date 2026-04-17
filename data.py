import streamlit as st
import pandas as  pd

def load_data():
    df= pd.read_csv("D:\Semester 4\dashboard\covid_19_indonesia_time_series_all.csv")
    return df

def show_data():
    df= load_data()
    st.subheader('data covid')
    st.dataframe(df.head(10))
    st.subheader('Statistik Deskriptif')
    st.dataframe(df.describe())

def total_kasus():
    df= load_data()
    st.subheader('Statistik Deskriptif')

    # Menampilkan kolom tertentu saja
    df_filtered = df.loc[:, "Location":"Total Recovered"]
    st.dataframe(df_filtered.head(10))
    
    # Menampilkan total kasus keseluruhan
    total_kasus = df["Total Cases"].sum()
    st.subheader("Total Kasus Keseluruhan")
    st.write(total_kasus)
    if st.button("Hapus Data Sesi"):
        st.session_state.clear()
        st.rerun()