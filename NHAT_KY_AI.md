# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Antigravity (Google DeepMind) | (Sinh viên điền link chia sẻ hoặc giữ bản lưu hội thoại nếu giảng viên yêu cầu) | Phần 2 (FR-05 – FR-11): `tram_sac.py`, `tien_sac.py`, `do_hieu_nang.py`, `main.py`, bản sửa `bo_phien_xong` trong `ai_thong_ke.py`, kiểm tra số đo hiệu năng. Phần 1 (`ctdl.py`, `lich_sac.py`, `test_cua_toi.py`) giữ đúng phạm vi AI-0. |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | `[{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 20, "trang_thai": "xong"}, {"bien_so": "51K-333.33", "kwh": 15, "trang_thai": "dang_sac"}]` -> `45`; `[]` -> `0` | Cộng chính xác trường `"kwh"`, chạy $O(n)$, không làm thay đổi danh sách gốc. |
| ai_bo_phien_xong | Loại bỏ (thay bằng `bo_phien_xong`) | Dùng dữ liệu 3 phiên trên (2 phiên `"xong"` đứng liền nhau): `ai_bo_phien_xong` trả về `[{'bien_so': '51K-222.22', ..., 'trang_thai': 'xong'}, {'bien_so': '51K-333.33', ...}]` và rút list gốc còn 2 phần tử; còn `bo_phien_xong` trả về `[{'bien_so': '51K-333.33', ...}]` và giữ nguyên list gốc 3 phần tử | Vi phạm cả 3 yêu cầu: bỏ sót phần tử `"xong"` đứng liền kề vì xóa tại chỗ khi duyệt tiến, làm hỏng dữ liệu đầu vào, và độ phức tạp là $O(n^2)$ thay vì $O(n)$. |
| ai_dem_luot | Sửa | `["51K-111.11", "30A-222.22", "51K-111.11"]` -> `[('51K-111.11', 2), ('30A-222.22', 1)]` | Kết quả đúng trên danh sách nhỏ, nhưng độ phức tạp $O(n^2)$ vì vừa tạo `[cap[0] for cap in ket_qua]` vừa gọi `ds_bien_so.count(bs)` trong vòng lặp; cần sửa bằng gom nhóm/đếm một lượt nếu mở rộng quy mô. |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

- **Trường hợp 1 – Dữ liệu biên cho `pin_text` và `kwh` (`bool` / số thập phân / biên `20%`):** Khi kiểm tra hàm `xe_den` và chọn chức năng 9 trong `main.py`, nếu chỉ dùng `int(pin_text)` hoặc `isinstance(x, int)` sơ sài thì giá trị `True` (`isinstance(True, int) == True` trong Python) hoặc `"1_0"` dễ lọt qua. Khi chạy thử với các đầu vào `"-1"`, `"101"`, `"15.5"`, `"abc"`, `""`, `True` và ranh giới `"19"` (ưu tiên) / `"20"` (thường), mã đã được rà soát để từ chối chặt mọi trường hợp không phải số nguyên chuẩn ASCII trong đoạn `0..100` (`xe_den`) và `1..200` (chức năng 9).
- **Trường hợp 2 – Quy tắc in `Lịch sạc:` ở chức năng 6 của `main.py`:** SRS mục 3.2 quy định chức năng 5–8 in thêm `Lịch sạc: <ds>`, *chỉ trừ* khi báo `"Lỗi: Biển số không hợp lệ"` hoặc `"Lỗi: Xe đã có lịch sạc"`. Khi thử nhập biển số hợp lệ nhưng không có trong lịch (`6` rồi `"51K-999.99"`), phải đảm bảo sau `"Lỗi: Không có lịch của xe này"` vẫn in tiếp `Lịch sạc: ...`, trong khi `"6"` với `"abc"` chỉ in `"Lỗi: Biển số không hợp lệ"`.
- **Trường hợp 3 – Đếm xe ưu tiên liên tiếp trong `goi_xe()`:** Thử nghiệm với kịch bản 5 xe ưu tiên + 2 xe thường (`U1..U5, T1, T2`) để xác nhận thứ tự ra chính xác là `U1, U2, U3, T1, U4, U5, T2` và `gan_day` chỉ giữ 5 xe sau cùng.
