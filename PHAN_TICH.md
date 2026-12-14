# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Tuấn Huỳnh (cập nhật lại họ tên đầy đủ theo danh sách lớp nếu cần)
- **Lớp:** CNTT6
- **Link repository:** https://github.com/tuanhuynh1122007-bit/CNTT6_IT301_MiniProject01
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** AMD64 Family 23 Model 104 Stepping 1 (AuthenticAMD), Windows 11, Python 3.14.5

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | `LinkedQueue` (danh sách liên kết đơn có `head`, `tail`, `_size`) | `enqueue` $O(1)$, `dequeue` $O(1)$, `size` $O(1)$ | Vào cuối ra đầu đều thực hiện trong $O(1)$, không phải dịch mảng khi xe vào trụ sạc | Python `list` (`pop(0)` tốn $O(n)$ do dịch toàn bộ xe phía sau); `LinkedList` không có `tail` (`enqueue` tốn $O(n)$) |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` (`hang_uu_tien`, `hang_thuong`) + biến đếm `_lien_tiep` | `goi_xe` $O(1)$, `so_xe_cho` $O(1)$ | Tách riêng hai mức ưu tiên theo FIFO, kiểm soát công bằng sau tối đa 3 xe ưu tiên liên tiếp trong $O(1)$ | Một hàng đợi duy nhất kèm sắp xếp/tìm kiếm tuyến tính mỗi lần gọi ($O(n)$) gây chậm khi trạm đông |
| Xe rời hàng chờ (FR-07) | `LinkedQueue.roi_hang(value)` duyệt liên kết đơn từ `head` | Tìm và ngắt node $O(n)$ | Chỉ cần đổi 1–2 con trỏ (`head`, `prev.next`, `tail`), giữ nguyên thứ tự các xe còn lại | Dựng lại cả hàng bằng hai hàng đợi phụ tốn thêm bộ nhớ $O(n)$ không cần thiết |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | `list` `ds_lich` + hai `LinkedStack` (`_lich_su`, `_lam_lai`) | `push`/`pop`/`clear` $O(1)$; `dat_lich` $O(n)$ (kiểm tra trùng); `huy_lich` $O(n)$ | Ngăn xếp liên kết đảm bảo LIFO cho hoàn tác/làm lại trong $O(1)$, hỗ trợ `insert(vi_tri, bs)` trả xe đúng vị trí | `LinkedStack` cho lịch chính không chèn lại giữa danh sách theo `vi_tri` dễ dàng; lưu bản sao cả list mỗi thao tác tốn bộ nhớ $O(m \cdot n)$ |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` | `append` $O(1)$ | Khi đủ 5 xe, `append` tự động đẩy xe cũ nhất ở đầu trái ra trong $O(1)$ | `list` cắt đầu (`pop(0)`) vừa chậm hơn về lý thuyết vừa dễ sai khi tự kiểm soát độ dài |
| Tính tiền theo bậc (FR-08) | Đệ quy trên danh sách bậc giá `BANG_GIA` | Độ sâu đệ quy = số bậc $O(B)$ (với 3 bậc là $O(1)$) | Tuân thủ đúng ràng buộc FR-08, cấu trúc tách bậc đầu + phần kWh còn lại trực tiếp và rõ ràng | Vòng lặp `for`/`while` hoặc comprehension bị cấm theo FR-08; đệ quy theo từng 1 kWh gây tràn stack nếu `kwh` lớn |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | $O(1)$ | Tạo node mới và nối thẳng vào sau `self.tail` rồi cập nhật `self.tail` và `_size`. |
| LinkedQueue.dequeue | $O(1)$ | Lấy giá trị ở `self.head`, dời `self.head = self.head.next` và đưa `tail = None` nếu rỗng. |
| LinkedQueue.roi_hang | $O(n)$ | Phải duyệt tuần tự từ `head` để tìm node đầu tiên khớp biển số (xấu nhất đi hết $n$ node). |
| LichSac.huy_lich | $O(n)$ | Kiểm tra và tìm `vi_tri` trong `ds_lich`, rồi `pop(vi_tri)` dịch các phần tử sau đó tối đa $n$ bước. |
| LichSac.hoan_tac (thao tác huỷ) | $O(n)$ | Gọi `ds_lich.insert(vi_tri, bien_so)` để trả biển số về đúng vị trí cũ nên phải dịch tối đa $n$ phần tử. |
| TramSac.xe_den | $O(n)$ | Phải duyệt cả hai hàng đợi (`hang_uu_tien` và `hang_thuong`) để kiểm tra xe đã có trong hàng chờ chưa trước khi `enqueue`. |
| TramSac.goi_xe | $O(1)$ | Kiểm tra rỗng/biến đếm `_lien_tiep`, `dequeue()` một lần và `gan_day.append()` đều tốn thời gian hằng số. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 63.1 | 12.8 | 2.9
40000 | 222.1 | 19.0 | 4.3
80000 | 964.4 | 44.3 | 8.8
```

Nhận xét: khi `n` tăng gấp đôi (`20000 -> 40000 -> 80000`), thời gian của `list.pop(0)` tăng khoảng 3.5 đến 4.3 lần (`63.1 -> 222.1 -> 964.4` ms) đúng với quy luật bậc hai $O(n^2)$ vì mỗi lần xóa đầu phải dịch toàn bộ phần còn lại. Trong khi đó `LinkedQueue` và `deque` chỉ tăng xấp xỉ 1.5 đến 2.3 lần (`12.8 -> 19.0 -> 44.3` ms và `2.9 -> 4.3 -> 8.8` ms), phù hợp quy luật tuyến tính $O(n)$ do mỗi lần lấy phần tử chỉ tốn $O(1)$. Vì vậy VoltGo nên dùng `LinkedQueue` (hàng đợi chuẩn cho tự cài) hoặc `deque` (thư viện chuẩn cài bằng C) thay cho `list.pop(0)`.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | $O(n)$ | Duyệt một lượt cộng `phien["kwh"]`, không sửa dữ liệu đầu vào, xử lý đúng cả danh sách rỗng (`0`). |
| ai_bo_phien_xong | Sai | $O(n^2)$ | Gọi `ds_phien.remove(phien)` ngay trong vòng lặp đang duyệt vừa làm biến đổi list đầu vào, vừa bỏ sót phần tử đứng sau phần tử vừa xóa, lại tốn $O(n^2)$ do dịch mảng. |
| ai_dem_luot | Đúng chức năng, kém hiệu năng | $O(n^2)$ | Trả về đúng `(bien_so, so_luot)` theo thứ tự gặp lần đầu nhưng mỗi vòng lặp đều dựng lại `[cap[0] for cap in ket_qua]` ($O(k)$) và gọi `ds_bien_so.count(bs)` ($O(n)$). |
