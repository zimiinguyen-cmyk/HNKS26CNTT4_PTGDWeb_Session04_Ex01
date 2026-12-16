## N2. Phiếu đăng ký vé gửi xe tháng

- Mức: Nâng cao (bắt buộc khi được giao)
- Mức AI: AI-0
- Kiến thức: GET và POST, kiểu ô, mẫu `pattern`, `min`, `max`, `maxlength`, `placeholder` (Lesson 01, 02)

**Bối cảnh.** Bãi xe sinh viên in vé tháng theo phiếu trên trang. Tháng trước máy in ra vé mang mã "sv24117" (thiếu một chữ số, viết thường), vé 12 tháng dù bãi chỉ bán tối đa 6 tháng, và bạn đi xe đạp phải bịa biển số mới gửi được phiếu.

**Giao diện mẫu.** Trang hoàn thành phải trông như ảnh dưới đây (thanh trên cùng của ảnh là tên tab). Ảnh để đối chiếu; yêu cầu chấm vẫn theo đề.

Ở điện thoại (390 px):

![Giao diện mẫu N2, 390 px](mau/mau_390.png)

Ở máy tính (1280 px):

![Giao diện mẫu N2, 1280 px](mau/mau_1280.png)

**Yêu cầu.** Dựng phiếu gửi tới `/ve-thang`; phiếu có mã sinh viên, số điện thoại nên không để lộ trên địa chỉ. Mỗi ô có nhãn; tự chọn kiểu ô và ràng buộc để trình duyệt chặn đúng các trường hợp trên:

| Nhãn | Tên trường | Quy tắc |
|---|---|---|
| Mã sinh viên | `ma_sinh_vien` | Bắt buộc; chữ `SV` viết hoa rồi đúng 6 chữ số; trong ô hiện mờ ví dụ `SV240117` |
| Số điện thoại | `so_dien_thoai` | Bắt buộc; 10 chữ số, bắt đầu bằng 0 |
| Loại xe | `loai_xe` | Chọn một: `xe_dap` (Xe đạp), `xe_may` (Xe máy); bắt buộc |
| Biển số (xe máy) | `bien_so` | Được để trống; tối đa 12 ký tự |
| Số tháng | `so_thang` | Bắt buộc; từ 1 đến 6; mở phiếu đã sẵn 1 |
| Ngày bắt đầu | `ngay_bat_dau` | Bắt buộc; chọn trên lịch |

Có nút "Gửi phiếu" và "Nhập lại". Nhóm "Loại xe" được phép bọc trong `fieldset` có `legend` "Loại xe"; không bắt buộc.

Tệp phát: `N2.zip` (link sẽ gắn trên LMS).

**Đầu vào.** `starter/index.html` (chỉ có tiêu đề và đoạn giới thiệu).

**Đầu ra.** Tệp `index.html`. Ví dụ kết quả:

| Dữ liệu | Kết quả |
|---|---|
| `SV240117`, `0905111222`, Xe đạp, biển số trống, 3 tháng, ngày 01/12/2026 | Gửi đi; thân yêu cầu có `bien_so=` rỗng, `so_thang=3` (thanh địa chỉ không hiện; muốn tự nhìn, tạm đổi `post` thành `get`, gửi một lần, đọc thanh địa chỉ, rồi đổi lại `post`) |
| Như trên nhưng mã `sv240117` | Bị chặn ở ô mã sinh viên |
| Như trên nhưng 7 tháng | Bị chặn ở ô số tháng |

**Câu hỏi thêm (không chấm).** Nếu quán muốn "chọn xe máy thì bắt buộc nhập biển số", HTML thuần có chặn được không? Quy tắc nào giữa hai ô trình duyệt không chặn được, và ai phải kiểm lại? Ghi câu trả lời ngắn, nêu khi lên lớp.

**Tự kiểm.** Trong thư mục `N2`, chạy `python kiem_tra.py`.
