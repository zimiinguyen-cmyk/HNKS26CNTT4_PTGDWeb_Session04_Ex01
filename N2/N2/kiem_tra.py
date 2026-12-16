"""Bài N2 - kiểm cấu trúc.  Chạy:  python kiem_tra.py   (kiểm starter/index.html)
Kiểm tệp khác:  python kiem_tra.py duong/dan/index.html
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "cong_cu"))
try:
    from kiem_html import BaiKiem
except ImportError:
    sys.exit("Không thấy cong_cu/kiem_html.py. Giữ nguyên thư mục cong_cu nằm cạnh thư mục bài tập.")

k = BaiKiem(__file__, "N2")
k.bo_khung(tieu_de="Vé gửi xe tháng – Bãi xe sinh viên")
k.dong_the()
k.long_nhau()
k.khong_dung_s03()
k.dan_y([(1, "Đăng ký vé gửi xe tháng")])
k.bieu_mau("Biểu mẫu gửi tới /ve-thang, dữ liệu cá nhân không lộ trên địa chỉ", action="/ve-thang", method="post")
k.o_trong_bieu_mau()
k.o_nhap("ma_sinh_vien", "Mã sinh viên: bắt buộc, chữ SV viết hoa rồi đúng 6 chữ số, có ví dụ mờ",
         kieu="text", nhan="Mã sinh viên", bat_buoc=True, co_goi_y=True,
         khop_mau=(["SV240117", "SV000001"], ["sv240117", "SV24011", "SV2401177", "SV24O117", "240117", "SV 240117"]))
k.o_nhap("so_dien_thoai", "Số điện thoại: bắt buộc, đúng 10 chữ số bắt đầu bằng 0", kieu="tel", nhan="Số điện thoại",
         bat_buoc=True, khop_mau=(["0912000345"], ["091200034", "1912000345", "0912-000-345"]))
k.nhom_chon("loai_xe", "Loại xe: chọn đúng một, bắt buộc chọn", kieu="radio",
            cac_gia_tri=["xe_dap", "xe_may"], cac_nhan=["Xe đạp", "Xe máy"], bat_buoc=True)
k.o_nhap("bien_so", "Biển số: được để trống (xe đạp không có biển), tối đa 12 ký tự",
         kieu="text", nhan="Biển số", bat_buoc=False, maxlength="12")
k.o_nhap("so_thang", "Số tháng: bắt buộc, từ 1 đến 6, mở phiếu đã sẵn 1", kieu="number", nhan="Số tháng",
         bat_buoc=True, min="1", max="6", gia_tri="1")
k.o_nhap("ngay_bat_dau", "Ngày bắt đầu: bắt buộc, chọn trên lịch", kieu="date", nhan="Ngày bắt đầu", bat_buoc=True)
k.moi_o_co_nhan()
k.moi_o_co_name()
k.quy_uoc_id_name()
k.nut("submit", "Gửi phiếu", "Nút \"Gửi phiếu\" gửi biểu mẫu")
k.nut("reset", "Nhập lại", "Nút \"Nhập lại\" đưa các ô về ban đầu, không gửi")
k.ket_luan()
