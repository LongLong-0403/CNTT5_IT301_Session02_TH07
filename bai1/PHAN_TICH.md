# PHÂN TÍCH

## 1. Input/Output
- Tóm tắt: hai sổ → số giao dịch, tổng tiền.
- Thêm: sổ, mã, tiền → thành công hoặc lỗi theo docstring.
- Đối soát: hai sổ → ba nhóm sai lệch, mã tăng dần.
- Đo: n = 1000, 2000, 4000 → thời gian, tỉ lệ tăng.
- Thoát: in “Đã lưu biên bản đối soát. Tạm biệt!”.

Bẫy: so theo mã; sổ rỗng xử lý bình thường; nhóm rỗng in `(không có)`; không đổi sổ gốc; dữ liệu/menu sai báo đúng thông báo đề.

## 2. Luồng
Khởi tạo → menu → nhập → xử lý → lặp; chọn 5 thì thoát.

## 3. Giải pháp
- GP1: duyệt từng giao dịch, tìm trong sổ kia; phân nhóm, sắp xếp kết quả.
- GP2: sắp xếp bản sao; dùng hai con trỏ. Mã nhỏ hơn thuộc riêng sổ đó; bằng nhau thì so tiền; xử lý phần dư.

Mẫu: VP1005 chỉ ở hệ thống; VP1004 chỉ ở ngân hàng; VP1003 lệch 89.000đ/98.000đ.

## 4. So sánh
n là tổng số giao dịch; bộ nhớ chưa tính kết quả.

| Tiêu chí | GP1 | GP2 |
|---|---|---|
| Thời gian | O(n²) | O(n log n) |
| Bộ nhớ phụ | O(1) | O(n) |
| Dễ đọc | Dễ | Vừa |
| Bảo trì | Dễ | Chú ý phần dư |
| Phù hợp | Sổ nhỏ | Ngày sale |

Số đo timeit trên máy:

| n | GP1 ms (tỉ lệ) | GP2 ms (tỉ lệ) |
|---|---|---|
| 1000 | ... | ... |
| 2000 | ... | ... |
| 4000 | ... | ... |

Tỉ lệ = thời gian hiện tại / lần trước.

## 5. Chọn
Chọn GP2 vì nhanh với dữ liệu lớn. Kiểm tra 100.000 giao dịch phải dưới 2 giây.