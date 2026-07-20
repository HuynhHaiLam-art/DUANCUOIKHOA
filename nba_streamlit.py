import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Widget data dang bang
csv_file = 'D:\\DUANCUOIKHOA\\nba_player_stats_clean.csv'
df = pd.read_csv(csv_file)

st.set_page_config(
    page_title="NBA Player Analytics",
    page_icon="🏀",
    layout="wide"
)

st.title("NBA Player Analytics")

# st.table(df)
st.dataframe(df)

# Button Tổng số lượng cầu thủ
submit_button = st.button("Tổng số lượng cầu thủ")
if submit_button:
    st.metric(label="Tổng số lượng cầu thủ", value=df['Player'].count())

#Textbox tìm kiếm cầu thủ theo tên
st.subheader("Thông tin cầu thủ")
search_name = st.text_input("Nhập tên cầu thủ muốn tìm kiếm?")
search_button = st.button("Tìm kiếm")
if search_button:
    result = df[df['Player'].str.contains(search_name, case=False)][['Player', 'born', 'collage','Đánh giá sự nghiệp']]
    if not result.empty:
        st.dataframe(result)
    else:
        st.write("Không tìm thấy cầu thủ nào với tên đã nhập.")
