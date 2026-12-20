import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Quản lý điểm sinh viên", layout="wide")
st.title("QUẢN LÝ ĐIỂM SINH VIÊN")

# Thay bộ dữ liệu dưới đây nếu Phần 1 của bạn dùng điểm khác
data = {
    "Ho_ten": ["An", "Bình", "Chi", "Dũng", "Hà", "Lan", "Minh", "Nam", "Phúc", "Trang"],
    "Chuyen_can": [8.0, 8.5, 7.0, 9.5, 7.5, 6.0, 9.0, 7.0, 8.0, 9.5],
    "Giua_ky": [7.5, 8.0, 6.0, 9.0, 7.0, 5.5, 8.5, 6.5, 7.5, 9.0],
    "Cuoi_ky": [7.8, 8.3, 6.5, 9.2, 7.2, 6.0, 8.6, 7.0, 7.3, 9.5],
}

df = pd.DataFrame(data)
df["Tong_ket"] = (
    0.2 * df["Chuyen_can"] + 0.3 * df["Giua_ky"] + 0.5 * df["Cuoi_ky"]
).round(2)


def xep_loai(diem: float) -> str:
    if diem >= 8.5:
        return "Giỏi"
    if diem >= 7.0:
        return "Khá"
    if diem >= 5.0:
        return "Trung bình"
    return "Yếu"


df["Xep_loai"] = df["Tong_ket"].apply(xep_loai)

# 1. Bảng điểm
st.subheader("Bảng điểm sinh viên")
df_display = df.rename(
    columns={
        "Ho_ten": "Họ tên",
        "Chuyen_can": "Chuyên cần",
        "Giua_ky": "Giữa kỳ",
        "Cuoi_ky": "Cuối kỳ",
        "Tong_ket": "Tổng kết",
        "Xep_loai": "Xếp loại",
    }
)
st.dataframe(df_display, use_container_width=True, hide_index=True)

# 2. Thống kê
diem_tb = df["Tong_ket"].mean()
max_diem = df["Tong_ket"].max()
min_diem = df["Tong_ket"].min()
sv_cao = ", ".join(df[df["Tong_ket"] == max_diem]["Ho_ten"].tolist())
sv_thap = ", ".join(df[df["Tong_ket"] == min_diem]["Ho_ten"].tolist())
so_dat = int((df["Tong_ket"] >= 5.0).sum())

c1, c2, c3, c4 = st.columns(4)
c1.metric("Điểm trung bình lớp", f"{diem_tb:.2f}")
c2.metric("Điểm cao nhất", f"{max_diem:.2f}", sv_cao)
c3.metric("Điểm thấp nhất", f"{min_diem:.2f}", sv_thap)
c4.metric("Số sinh viên đạt", f"{so_dat} / {len(df)}")

# 3. Chọn sinh viên xem chi tiết
st.subheader("Tra cứu chi tiết sinh viên")
ten_chon = st.selectbox("Chọn sinh viên", df["Ho_ten"].tolist())
sv = df[df["Ho_ten"] == ten_chon].iloc[0]

col_a, col_b, col_c, col_d, col_e = st.columns(5)
col_a.metric("Chuyên cần", f"{sv['Chuyen_can']:.2f}")
col_b.metric("Giữa kỳ", f"{sv['Giua_ky']:.2f}")
col_c.metric("Cuối kỳ", f"{sv['Cuoi_ky']:.2f}")
col_d.metric("Tổng kết", f"{sv['Tong_ket']:.2f}")
col_e.metric("Xếp loại", sv["Xep_loai"])

# 4. Biểu đồ cột
st.subheader("Biểu đồ điểm tổng kết")
fig, ax = plt.subplots(figsize=(10, 4.5))
ax.bar(df["Ho_ten"], df["Tong_ket"], color="#4A90E2")
ax.set_title("Điểm tổng kết của 10 sinh viên")
ax.set_xlabel("Sinh viên")
ax.set_ylabel("Điểm tổng kết")
ax.set_ylim(0, 10)
ax.grid(axis="y", linestyle="--", alpha=0.5)
st.pyplot(fig)

# 5. Chân trang chữ nhỏ (sửa Họ tên và MSSV thật trước khi nộp)
st.markdown(
    "<p style='font-size: 12px; color: gray; text-align: center; margin-top: 2rem;'>"
    "Người tạo ứng dụng: Nguyễn Văn A - MSSV: 12345678</p>",
    unsafe_allow_html=True,
)