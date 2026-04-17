import streamlit as st
from data import *

def judul():
    st.title("Dashboard MBG")
    st.write('Selamat Datang di Dashboard MBG')
    
st.sidebar.title('Navigasi')
menu=st.sidebar.radio('pilih halaman',['Home','Halaman Data'])

if menu == 'Home':
    judul()
elif menu == 'Halaman Data':
    judul()
    show_data()
    total_kasus()
    

    