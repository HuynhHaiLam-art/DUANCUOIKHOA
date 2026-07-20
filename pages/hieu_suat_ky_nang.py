import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

csv_file = 'D:\\DUANCUOIKHOA\\nba_player_stats_clean.csv'
df = pd.read_csv(csv_file)

st.set_page_config(
    page_title="HIỆU SUẤT KỸ NĂNG CỦA CẦU THỦ NBA",
    page_icon="🏀",
    layout="wide"
)
st.title("HIỆU SUẤT KỸ NĂNG CỦA CẦU THỦ NBA 💪")

#SelectBox hiệu suất kỹ năng
st.subheader("Biểu đồ hiệu suất kỹ năng của các cầu thủ")

lua_chon = st.selectbox("Chọn loại đánh giá hiệu suất kỹ năng",["Đánh giá hiệu suất cú ném", 
                                                                "Đánh giá tận dụng cơ hội",
                                                                "Đánh giá khả năng ném xa",
                                                                "Đánh giá khả năng ném gần",
                                                                "Đánh giá khả năng tranh bóng bật bảng tấn công",
                                                                "Đánh giá khả năng tranh bóng bật bảng phòng ngự",
                                                                "Hiệu suất kiến tạo",
                                                                "Đánh giá khả năng cướp bóng",
                                                                "Đánh giá khả năng chắn bóng",
                                                                "Đánh giá số lần mất bóng",
                                                                "Đánh giá lỗi cầu thủ",
                                                                "Đánh giá ghi điểm của cầu thủ",
                                                                ])
plt.figure(figsize=(10, 6))
if lua_chon == "Đánh giá hiệu suất cú ném":
    sns.countplot(x=df['Đánh giá hiệu suất cú ném'])
    plt.title('Bảng đánh giá hiệu suất cú ném của các cầu thủ')
    plt.xlabel('Đánh giá hiệu suất cú ném')
    plt.ylabel('Số lượng cầu thủ')
    st.pyplot(plt)
    st.info("Có sự chênh lệch rõ ràng giữa số lượng cầu thủ có hiệu suất ném cao và số lượng cầu thủ có hiệu suất thấp. Điều này cho thấy phần lớn cầu thủ trong đội hình vẫn đáp ứng khả năng chuyển hóa cơ hội dứt điểm trong trận đấ. Tuy nhiên, lượng cầu thủ có hiệu suất kém vẫn còn chiếm khoảng 500 cầu thủ tương đương 20% trên tổng số lượng cầu thủ phản ánh cầu thủ chưa tận dụng tốt cơ hội ghi điểm. Các cầu thủ trung bình, kém cần được cho tập luyện kỹ năng lựa chọn vị trí ném rổ và dứt điểm nhiều hơn để cải thiện hiệu suất ném bóng cùng với kỹ năng phối hợp đồng đội nhuần nhuyễn để tăng tỉ lệ chiến thắng của đội bóng.")
elif lua_chon == "Đánh giá tận dụng cơ hội":
    sns.countplot(x=df["Đánh giá tận dụng cơ hội"])
    plt.title('Bảng đánh giá tận dụng cơ hội của các cầu thủ')
    plt.xlabel("Đánh giá tận dụng cơ hội")
    plt.ylabel("Số lượng cầu thủ")
    st.pyplot(plt)
    st.info("Trong trận đấu khi hai đội rượt đuổi tỉ số, bất phân thắng bại thì khi một trong hai đội phạm lỗi cho đội đối phương được quả ném phạt, mỗi quả ném phạt có thể thay đổi cục diện trận đấu. Số lượng cầu thủ ném phạt tốt chiếm tỉ lệ cao cho thấy những cầu thủ này biết tận dụng sai lầm của đội bạn để chuyển hóa bàn thắng gia tăng lợi thế về mặt tỉ số. Số lượng cầu thủ tỉ lệ ném phạt thấp chiếm 15% trên tổng số cầu thủ và điều này có thể xuất phát từ kỹ thuật ném chưa ổn định hoặc khả năng du trì áp lực chưa tốt. Các cầu thủ tỉ lệ thấp cần cải thiện kỹ năng ném chuẩn xác và đặc biệt tạo thêm môi trường mô phỏng những tình huống áp lực để cầu thủ học cách giữ vững tâm lý và giữ bình tĩnh khi ném phạt để có những cú dứt điểm thành công.")
elif lua_chon == "Đánh giá khả năng ném xa":
    sns.histplot(df["Đánh giá khả năng ném xa"], bins=20, kde=True)
    plt.title("Bảng đánh giá khả năng ném xa của các cầu thủ")
    plt.xlabel("Đánh giá khả năng ném xa")
    plt.ylabel("Số lượng cầu thủ")
    st.pyplot(plt)
    st.info("Khi thi đấu, tùy vào chiến thuật của từng đội, những cầu thủ có khả năng ghi bàn ngoài vạch 3 điểm thường là cầu thủ có vai trò ném xa như hậu vệ dẫn bóng hoặc hậu vệ ghi điểm, tạo ra những đột biến về điểm số, có khả năng kéo giãn đội hình của đối thủ tạo ra nhiều khoảng cách để đồng đội dồn vào tấn công. Đáng lưu ý là số lượng cầu thủ có ném xa kém chiếm tỉ lệ rất cao, khoảng 1500 cầu thủ tương đương 60% trong danh sách, điều này cho thấy cầu thủ chưa có hiệu quả cao trong các tình huống dứt điểm ngoài vòng 3 điểm, chưa biết kéo giãn đội hình phòng thủ, trong trường hợp đội đối thủ có nhiều cầu thủ thiên về ném xa thì đội đối thủ hoàn toàn có khả năng tạo đột biến ngoài vòng 3 điểm khiến đội nhà buộc phải kéo giãn hàng phòng ngự và gặp bất lợi đặc biệt nếu đội nhà thiên về phòng thủ gần dẫn đến bỏ xa đội nhà về mặt điểm số. Các cầu thủ cần cải thiện ném xa ngoài vòng 3 điểm, xây dựng đội hình tạo khoảng trống để ném và cải thiện việc bố trí đội hình để ứng biến với nhiều kiểu ném bóng đặc biệt với đội có lối chơi ném xa.")
elif lua_chon == "Đánh giá khả năng ném gần":
    sns.histplot(df["Đánh giá khả năng ném gần"], bins=20, kde=True)
    plt.title("Bảng đánh giá khả năng ném gần của các cầu thủ")
    plt.xlabel("Đánh giá khả năng ném gần")
    plt.ylabel("Số lượng cầu thủ")
    st.pyplot(plt)
    st.info("Cầu thủ có tỷ lệ ném 2 điểm cao thường sở hữu khả năng dứt điểm hiệu quả ở khu vực trong vòng 3 điểm. Họ thường đảm nhận vai trò tấn công gần rổ, tận dụng thể hình, sức mạnh phù hợp làm mũi nhọn tấn công trong đội hình hoặc khả năng đột phá để ghi điểm.Khoảng 81% cầu thủ có hiệu suất ném 2 điểm ở mức tốt trở lên, cho thấy phần lớn cầu thủ trong tập dữ liệu có khả năng ghi điểm hiệu quả ở khu vực gần rổ và trong vòng 3 điểm. Đây là nền tảng quan trọng giúp đội bóng duy trì sức ép tấn công và tạo ra nguồn điểm số ổn định, còn những cầu thủ ném gần yếu thì chỉ chiếm khoảng 19% cho thấy một bộ phận chưa tận dụng tốt các cơ hội ghi điểm ở cự ly gần thì những cầu thủ này cần được huấn luyện kỹ năng tranh chấp bóng và va chạm, kiểm soát bóng khi bị áp sát, cần cải thiện sức mạnh trong những pha tranh chấp bóng quyết liệt dưới rổ, di chuyển bóng để tạo khoảng trống để tăng cơ hội ghi bàn.")
elif lua_chon == "Đánh giá khả năng tranh bóng bật bảng tấn công":
    sns.histplot(df["Đánh giá khả năng tranh bóng bật bảng tấn công"], bins=20, kde=True)
    plt.title("Bảng đánh giá khả năng tranh bóng bật bảng tấn công của các cầu thủ")
    plt.xlabel("Đánh giá khả năng tranh bóng bật bảng tấn công")
    plt.ylabel("Số lượng cầu thủ")
    st.pyplot(plt)
    st.info("Trong trận đấu, cầu thủ có thể gặp phải góc ném bóng xa dẫn đến thực hiện cú ném rổ không thành công khiến bóng bật bảng ra, thì những đồng đội tạo thêm cơ hội thứ hai để tranh giành quyền kiểm soát bóng hoặc tạo thêm cơ hội dứt điểm. Thông qua số liệu thống kê cho biết số lượng cầu thủ có khả năng tranh bóng bật bảng tấn công tốt và chưa tốt có sự chênh lệch rất nhỏ, chỉ khoảng 1%. Đáng chú ý, cả hai nhóm cầu thủ có khả năng tranh bóng rất tốt và rất kém đều chỉ chiếm khoảng 5,1%, trong khi khoảng 89% cầu thủ còn lại nằm ở nhóm trung bình-tốt. Phần lớn kỹ năng tranh bóng bật bảng của các cầu thủ chỉ ở mức trung bình khá dẫn đến việc duy trì kiểm soát bóng và tạo cơ hội ghi điểm lần hai còn hạn chế. Cần rèn luyện kỹ năng bật nhảy cao và sức mạnh trong những tình huống tranh chấp, kỹ năng lựa chọn vị trí và khả năng phối hợp với đồng đội trong việc kiểm soát bóng, luyện tập khả năng phán đoán tình huống bóng không vào rổ.")
elif lua_chon == "Đánh giá khả năng tranh bóng bật bảng phòng ngự":
    sns.histplot(df["Đánh giá khả năng tranh bóng bật bảng phòng ngự"], bins=20, kde=True)
    plt.title("Bảng đánh giá khả năng tranh bóng bật bảng phòng ngự của các cầu thủ")
    plt.xlabel("Đánh giá khả năng tranh bóng bật bảng phòng ngự")
    plt.ylabel("Số lượng cầu thủ")
    st.pyplot(plt)
    st.info("Trong trận đấu, cầu thủ thực hiện cú ném rổ có thể mắc sai lầm trong kỹ thuật hoặc bị đối phương áp lực ném bóng dẫn đến những cú ném bóng không chính xác khiến bóng bật bảng ra, thì đây là lúc để cầu thủ đối phương nắm bắt cơ hội lấy quyền kiểm soát bóng, phá vỡ đợt tấn công và tổ chức tấn công lên đội còn lại. Nhìn qua số liệu thống kê thì ta thấy tỉ lệ cầu thủ tranh bóng phòng ngự lên tới 95% , điều này phản ánh các cầu thủ đều có khả năng tranh bóng khi đối phương thực hiện cú ném không thành công, tạo điều kiện cho đội nhà giành lại quyền kiểm soát bóng và tổ chức đội hình phản công dứt điểm lại đội đối phương.Tuy chỉ chiếm khoảng 5%, nhóm cầu thủ có khả năng tranh bóng bật bảng phòng thủ kém vẫn có thể làm giảm khả năng giành lại quyền kiểm soát bóng sau các cú ném hỏng của đối phương, từ đó tạo thêm cơ hội ghi điểm cho đội bạn, những cầu thủ này cần luyện tập khả năng giành vị trí tranh bóng, kỹ năng bật cao và phối hợp đồng đội phòng ngự trước những cú úp rổ của đối thủ.")
elif lua_chon == "Hiệu suất kiến tạo":
    sns.histplot(df["Hiệu suất kiến tạo"], bins=20, kde=True)
    plt.title("Bảng hiệu suất kiến tạo của các cầu thủ")
    plt.xlabel("Hiệu suất kiến tạo")
    plt.ylabel("Số lượng cầu thủ")
    st.pyplot(plt)
    st.info("Trong trận đấu, sự phối hợp giữa các cầu thủ là yếu tố quan trọng để tạo ra cơ hội ghi điểm. Khi đội bóng tổ chức đội hình tấn công, cầu thủ có khả năng kiến tạo sẽ thực hiện chính xác giúp đồng đội có cơ hội dứt điểm thành công. Dựa vào biểu đồ, có thể thấy sự phân bố khả năng kiến giữa nhóm cầu thủ không đồng đều. Nhóm cầu thủ có khả năng kiến tạo tốt chiếm 4.9% và nhóm xuất sắc chỉ chiếm 1.3%. Ngược lại, khoản 93.2% cầu thủ còn lại nằm ở mức trung bình đến rất thấp. Điều này phản ánh phần lớn cầu thủ trong tập dữ liệu chưa có nhiều khả năng hoặc chưa có nhiều cơ hội kiến tạo, hoặc cầu thủ thường xuyên không đảm nhận vai trò tổ chức tấn công. Để nâng cao hiệu quả phối hợp của toàn đội, các cầu thủ cần cải thiện tư duy quan sát, đọc tình huống, chuyền bóng chính xác và tăng cường khả năng phối hợp với đồng đội để tăng cơ hội ghi điểm")
elif lua_chon == "Đánh giá khả năng cướp bóng":
    sns.histplot(df["Đánh giá khả năng cướp bóng"], bins=20, kde=True)
    plt.title("Bảng đánh giá khả năng cướp bóng của các cầu thủ")
    plt.xlabel("Đánh giá khả năng cướp bóng")
    plt.ylabel("Số lượng cầu thủ")
    st.pyplot(plt)
    st.info("Khi vào trận đấu, việc giành quyền kiểm soát bóng là yếu tố quan trọng trong việc định hình chiến thắng của đội bóng, nhưng không phải lúc nào đội bóng toàn quyền kiểm soát bóng xuyên suốt trận đấu, đối thủ sẽ liên tục gây áp lực, phán đoán đường truyền để cướp bóng, cướp vị trí bắt bóng hoặc trực tiếp gạt bóng của cầu thủ để giành lại quyền kiểm soát bóng. Những cầu thủ có khả năng cướp bóng là những người có thể đọc tình huống, phán đoán đường truyền của đối phương tạo cơ hội ghi điểm cho đội nhưng thông biểu đồ ta thấy được nhóm cầu thủ Tốt và Xuất sắc cộng lại chỉ được 5.5.% trong khi phần còn lại thì chỉ nằm ở mức trung bình đến rất thấp. Điều này cho ta thấy khả năng cướp bóng chỉ nổi bật ở một số nhóm cầu thủ còn lại thì đảm nhận vai trò khác. Các cầu thủ cần được rèn luyện phán đoán tình huống, khả năng phối hợp cùng đồng đội để áp sát đúng thời điểm để cướp bóng đối thủ. ")
elif lua_chon == "Đánh giá khả năng chắn bóng":
    sns.histplot(df["Đánh giá khả năng chắn bóng"], bins=20, kde=True)
    plt.title("Bảng đánh giá khả năng chắn bóng của các cầu thủ")
    plt.xlabel("Đánh giá khả năng chắn bóng")
    plt.ylabel("Số lượng cầu thủ")
    st.pyplot(plt)
    st.info("Khi bước vào giao tranh bóng, cầu thủ tìm được khoảng trống và vị trí để ghi điểm và thực hiện thành công cú ghi điểm nhưng ngay khoảng khắc bóng bay gần tới rổ thì cầu thủ đối phương bật nhảy cao ngay vị trí bóng sẽ bay tới và chặn hoàn toàn cú ghi điểm của cầu thủ. Cầu thủ có khả năng chắn bóng là cầu thủ sở hữu thân hình cao với sải tay dài, kết hợp với khả năng phán đoán đường chuyền bóng. Trên biểu đồ ta thấy được nhóm cầu thủ xuất sắc chỉ chiếm chưa đến 3% còn lại gần 97% đều ở mức thấp. Các cầu nên tập luyện nhiều hơn cho kỹ năng nhảy xa, phối hợp với kỹ năng phán đoán đường bóng sẽ bay tới.")
elif lua_chon == "Đánh giá số lần mất bóng":
    sns.histplot(df["Đánh giá số lần mất bóng"], bins=20, kde=True)
    plt.title("Bảng đánh giá số lần mất bóng của các cầu thủ")
    plt.xlabel("Đánh giá số lần mất bóng")
    plt.ylabel("Số lượng cầu thủ")
    st.pyplot(plt)
    st.info("Trong trận đấu, việc cầu thủ giữ được bóng là yếu tố quan trọng giúp đội bóng luôn có được quyền kiểm soát bóng để tổ chức đội hình tấn công nhưng không phải lúc nào cầu thủ cũng giữ được lâu vì cầu thủ đối thủ có thể tạo áp lực, áp sát và cướp lấy bóng, việc cầu thủ nhiều lần làm mất bóng khiến đội bóng gặp bất lợi trong việc giành lại quyền kiểm soát bóng cũng như là trận đấu. Ta nhìn vào biểu đồ nhìn được đa phần cầu thủ đều có khả năng giữ bóng lâu nằm ở mức từ mất bóng rất ít đền mất bóng trung bình, còn những cầu thủ ở mức mất bóng nhiều đến rất nhiều chiếm tổng 4.2%, việc này cho thấy cầu thủ thường xuyên mất bóng trong quá trình xử lý và kiểm soát, làm giảm hiệu quả tấn công. Các cầu thủ thường xuyên mất bóng cần rèn luyện kiểm soát bóng, nâng cao độ chính xác đường chuyền, rèn luyện khả năng xử lý tình huống dưới áp lực và phối hợp với đồng đội để giảm tỉ lệ mất bóng.")
elif lua_chon == "Đánh giá lỗi cầu thủ":
    sns.histplot(df["Đánh giá lỗi cầu thủ"], bins=20, kde=True)
    plt.title("Bảng đánh giá lỗi cầu thủ của các cầu thủ")
    plt.xlabel("Đánh giá lỗi cầu thủ")
    plt.ylabel("Số lượng cầu thủ")
    st.pyplot(plt)
    st.info("Khi ra sân, các cầu thủ phải thật tập trung vào nhịp độ trận đấu, phán đoán tình huống di chuyển của đối phương, đường chuyền bóng, chiến thuật của đội mình và đặc biệt là phải tuân thủ luật thi đấu để hạn chế phạm lỗi cá nhân không cần thiết. Nếu một cầu thủ thường xuyên mắc lỗi cá nhân sẽ khiến đội đối thủ được hưởng quả ném phạt, nếu cầu thủ phạm nhiều lỗi trong trận đấu sẽ bị truất quyền thi đấu khiến đội bóng mất đi cầu quan trọng trong đội hình hoặc phải thay người dẫn đến hiệu suất chiến thuật cho đội hình tấn công giảm rõ rệt. Nhìn vào biểu đồ ta thấy phần lớn cầu thủ tuân thủ quy định ở mức rất ít phạm lỗi đến thường phạm lỗi chiếm 92%, nhóm cầu thủ phạm lỗi nhiều chiểm tổng 8%. Các cầu thủ cần cải thiện kỹ năng kiểm soát tâm lý và giữ bình tĩnh trong những pha tranh chấp bóng, nâng cao khả năng phòng thủ cá nhân với đồng đội đúng luật.")
elif lua_chon == "Đánh giá ghi điểm của cầu thủ":
    sns.histplot(df["Đánh giá ghi điểm của cầu thủ"], bins=20, kde=True)
    plt.title("Bảng đánh giá ghi điểm của cầu thủ")
    plt.xlabel("Đánh giá ghi điểm của cầu thủ")
    plt.ylabel("Số lượng cầu thủ")
    st.pyplot(plt)
    st.info("Vào những pha quyết định khi cầu thủ đã nhìn được khoảng trống của đối thủ và tìm được vị trí thích hợp thì cầu thủ thực hiện cú ghi điểm thành công, và tùy vào vị trí đứng của cầu thủ mà điểm số ghi vào có thể khác, đứng ngoài vạch 3 thì được 3 điểm, khu vực bên trong vạch 3 được tính 2 điểm, ném phạt được 1 điểm. Nhóm cầu thủ thường xuyên ghi điểm ở mức cao đến xuất sắc chiếm tỷ lệ nhỏ trong khi phần lớn cầu thủ nằm ở mức trung bình đến thấp. Điều này cho thấy chỉ một số ít cầu thủ đóng góp phần lớn số điểm của đội, còn đa số cầu thủ có mức đóng góp ghi điểm khiêm tốn hơn. Để nâng cao hiệu quả tấn công, các cầu thủ có chỉ số ghi điểm thấp cần cải thiện kỹ năng dứt điểm, lựa chọn vị trí ném bóng hợp lý và tăng khả năng tận dụng cơ hội ghi điểm trong trận đấu.")