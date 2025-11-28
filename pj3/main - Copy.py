import pandas as pd
import streamlit as st

data=pd.DataFrame(pd.read_csv('pj3/data.csv'))
data.astype({'ID':'int64','Quận/Huyện':'object','Diện tích (m2)':'int64','Giá bán (tổng)':'int64','Loại hình nhà ở':'object','Giá bán/m2':'float64'})
st.write('Bộ dữ liệu:')
st.dataframe(data)
###
st.write('Các ngôi nhà có giá trị trên 100tr/m2:')
st.dataframe(data[data['Giá bán/m2']>100])
###
st.write('Ngôi nhà có giá cao nhất, thấp nhất:')
st.write('Thấp nhất:')
st.dataframe(data.loc[data['Giá bán (tổng)'].idxmin()])
#
st.write('Cao nhất:')
st.dataframe(data.loc[data['Giá bán (tổng)'].idxmax()])
###
st.write('Quận có giá nhà cao nhất và thấp nhất:')
st.write('Thấp nhất: Cầu giấy')
st.write('Cao nhất: Đống Đa')

###
st.write('Đặc điểm loại hình nhà có giá thành cao và thấp:')
st.write('Giá thành cao: Biệt thự, Nhà phố')
st.write('Giá thành thấp: Nhà cấp 4, Căn hộ chung cư')


