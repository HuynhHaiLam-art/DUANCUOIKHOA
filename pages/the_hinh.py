import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

csv_file = 'D:\\DUANCUOIKHOA\\nba_player_stats_clean.csv'
df = pd.read_csv(csv_file)

st.set_page_config(
    page_title="XEM CHỈ SỐ THỂ HÌNH CỦA CẦU THỦ NBA",
    page_icon="🏀",
    layout="wide"
)
st.title("XEM CHỈ SỐ THỂ HÌNH CỦA CẦU THỦ NBA 💪")


# Button Chiều cao trung bình của các cầu thủ
submit_button = st.button("Chiều cao trung bình của các cầu thủ")
if submit_button:
    st.metric(label="Chiều cao trung bình", value=f"{df['height'].mean():.2f} cm")

# Button Cân nặng trung bình của các cầu thủ
submit_button = st.button("Cân nặng trung bình của các cầu thủ")
if submit_button:
    st.metric(label="Cân nặng trung bình", value=f"{df['weight'].mean():.2f} kg")

# Button Tiêu chuẩn thể hình của các cầu thủ
submit_button = st.button("Tiêu chuẩn thể hình của các cầu thủ")
if submit_button:
    st.dataframe(df['Tiêu chuẩn thể hình'].value_counts())  

#Selectbox biểu đồ thể hình
st.subheader("Biểu đồ thể hình của các cầu thủ")

lua_chon = st.selectbox("Chọn loại biểu đồ thể hình", ["Biểu đồ phân bố chiều cao của các cầu thủ", 
                                                       "Biểu đồ phân bố cân nặng của các cầu thủ", 
                                                       "Biểu đồ phân bố tiêu chuẩn thể hình của các cầu thủ"
                                                       ])
plt.figure(figsize=(10, 6))
if lua_chon == "Biểu đồ phân bố chiều cao của các cầu thủ":
    sns.histplot(df['height'], bins=20, kde=True)
    plt.title('Phân bố chiều cao của các cầu thủ')
    plt.xlabel('Chiều cao (cm)')
    plt.ylabel('Số lượng cầu thủ')
    st.pyplot(plt)

elif lua_chon == "Biểu đồ phân bố cân nặng của các cầu thủ":
    sns.histplot(df['weight'], bins=20, kde=True)
    plt.title('Phân bố cân nặng của các cầu thủ')
    plt.xlabel('Cân nặng (kg)')
    plt.ylabel('Số lượng cầu thủ')
    st.pyplot(plt)

elif lua_chon == "Biểu đồ phân bố tiêu chuẩn thể hình của các cầu thủ":
    sns.countplot(x='Tiêu chuẩn thể hình', data=df)
    plt.title('Phân bố tiêu chuẩn thể hình của các cầu thủ')
    plt.xlabel('Tiêu chuẩn thể hình')
    plt.ylabel('Số lượng cầu thủ')
    st.pyplot(plt)

#Textbox tìm kiếm cầu thủ theo tên
st.subheader("Tìm kiếm cầu thủ theo tên")
search_name = st.text_input("Nhập tên cầu thủ muốn tìm kiếm?")
search_button = st.button("Tìm kiếm")
if search_button:
    result = df[df['Player'].str.contains(search_name, case=False)][['Player', 'height', 'weight', 'Tiêu chuẩn thể hình']]
    if not result.empty:
        st.dataframe(result)
    else:
        st.write("Không tìm thấy cầu thủ nào với tên đã nhập.")

#Slider lọc cầu thủ theo chiều cao và cân nặng
st.subheader("Lọc cầu thủ theo chiều cao và cân nặng")
height_range = st.slider("Chọn khoản chiều cao (cm)",
                          int(df['height'].min()), 
                          int(df['height'].max()), 
                          value = (int(df['height'].min()), int(df['height'].max())))
weight_range = st.slider("Chọn khoản cân nặng (kg)", 
                         int(df['weight'].min()), 
                         int(df['weight'].max()), 
                         value = (int(df['weight'].min()), int(df['weight'].max())))
filtered_df = df[df['height'].between(height_range[0], height_range[1]) & df['weight'].between(weight_range[0], weight_range[1])]
if not filtered_df.empty:
    st.dataframe(filtered_df)
else:
    st.write("Không có cầu thủ nào trong khoảng chiều cao và cân nặng đã chọn.")

#Tabs xem thông top các cầu thủ theo chiều cao và cân nặng
st.subheader("Xem thông tin top các cầu thủ theo chiều cao và cân nặng")
tab1, tab2, tab3, tab4 = st.tabs(["Top cầu thủ cao nhất", "Top cầu nặng nhất","Top cầu thủ thấp nhất", "Top cầu thủ nhẹ nhất"])
with tab1:
    top_height = st.slider("Chọn số lượng cầu thủ cao nhất muốn xem", 1, 20, 10)
    st.dataframe(df[['Player','height']].sort_values(by = 'height', ascending = False).head(top_height))
with tab2:
    top_weight = st.slider("Chọn số lượng cầu thủ nặng nhất muốn xem", 1, 20, 10)
    st.dataframe(df[['Player','weight']].sort_values(by = 'weight', ascending = False).head(top_weight))
with tab3:
    top_height_low = st.slider("Chọn số lượng cầu thủ thấp nhất muốn xem", 1, 20, 10)
    st.dataframe(df[['Player','height']].sort_values(by = 'height', ascending = True).head(top_height_low))
with tab4:
    top_weight_low = st.slider("Chọn số lượng cầu thủ nhẹ nhất muốn xem", 1, 20, 10)
    st.dataframe(df[['Player','weight']].sort_values(by = 'weight', ascending = True).head(top_weight_low))