# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Lương Huy
- **Lớp:** CNTT5
- **Link repository:** `[Điền link GitHub CNTT5_IT301_MiniProject01 sau khi push]`
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Intel64 Family 6 Model 126 Stepping 5 (Windows 11), Python 3.14.5

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | Hai `LinkedQueue` (`hang_uu_tien`, `hang_thuong`) tự cài bằng `Node` | `enqueue` $O(1)$, `dequeue` $O(1)$, `size` $O(1)$, `xe_den` kiểm tra trùng $O(n)$ | Đáp ứng đúng chuẩn FIFO (vào trước ra trước) và quy định không dùng `list`/`deque` trong `ctdl.py`; thêm cuối, lấy đầu đều $O(1)$. | `list` Python: `pop(0)` khi gọi xe mất $O(n)$ vì phải dồn toàn bộ phần tử sau sang trái. |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` kết hợp biến đếm `_lien_tiep` | `goi_xe()` tốn $O(1)$ | Chỉ kiểm tra số lần gọi ưu tiên liên tiếp (`< 3`) và `is_empty()` để quyết định `dequeue` từ hàng nào, giữ cả hai hàng FIFO độc lập mà không bị đói xe thường. | Trộn chung vào 1 hàng đợi hoặc `PriorityQueue` thuần: xe pin $\ge 20\%$ dễ bị bỏ quên vô hạn nếu xe ưu tiên đến liên tục. |
| Xe rời hàng chờ (FR-07) | Duyệt tuần tự trên `LinkedQueue` (`roi_hang`) | `roi_hang(value)` tốn $O(n)$ | Biển số có thể nằm bất kỳ đâu trong hàng (đầu, giữa, cuối); gỡ trực tiếp bằng con trỏ `prev`/`current` mà không cần tạo danh sách mới. | Chép sang `list` để xóa rồi dựng lại hàng: tốn thêm $O(n)$ bộ nhớ và vi phạm thiết kế liên kết nút. |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | `list` `ds_lich` + hai `LinkedStack` (`_lich_su`, `_lam_lai`) | `push`/`pop`/`clear` $O(1)$; `dat_lich`/`huy_lich` $O(n)$ | Thao tác Hoàn tác/Làm lại hoạt động đúng cơ chế LIFO (gần nhất hoàn tác trước); lưu chỉ số `vi_tri` khi huỷ giúp `hoan_tac` khôi phục đúng vị trí ban đầu. | Chỉ lưu bản sao toàn bộ `ds_lich` mỗi bước: tốn $O(n)$ bộ nhớ cho mỗi thao tác thay vì $O(1)$ thông tin sai khác. |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` | `append` $O(1)$ | Khi vượt quá 5 xe, `deque(maxlen=5)` tự động loại bỏ xe cũ nhất ở đầu trong $O(1)$ và giữ thứ tự cũ trước $\rightarrow$ mới sau. | `list` kèm `pop(0)`: mỗi lần vượt 5 phần tử phải tự kiểm tra độ dài và dịch trái bằng `pop(0)`. |
| Tính tiền theo bậc (FR-08) | Đệ quy trên `list` bảng giá `BANG_GIA` (`tien_sac`) | Thời gian $O(b)$, bộ nhớ call stack $O(b)$ ($b$ là số bậc giá) | Cấu trúc bảng giá bậc thang mang tính lặp lại trên phần kWh dư; độ sâu đệ quy chỉ phụ thuộc số bậc ($b = 3$) nên không phụ thuộc lớn nhỏ của `kwh`. | Vòng lặp bị cấm theo đặc tả FR-08; đệ quy theo từng 1 kWh sẽ sâu $O(\text{kwh})$ và dễ tràn stack. |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| `LinkedQueue.enqueue` | $O(1)$ | Có sẵn con trỏ `tail`, chỉ tạo `Node` mới rồi nối vào sau `tail` và cập nhật `tail`. |
| `LinkedQueue.dequeue` | $O(1)$ | Chỉ lấy `head.value` và đẩy `head = head.next` (cập nhật `tail = None` nếu rỗng). |
| `LinkedQueue.roi_hang` | $O(n)$ | Trường hợp xấu nhất phải duyệt qua toàn bộ $n$ node (xe nằm cuối hoặc không có). |
| `LichSac.huy_lich` | $O(n)$ | Phải tìm vị trí biển số trong `ds_lich` và dùng `pop(vi_tri)` dịch các phần tử phía sau. |
| `LichSac.hoan_tac` (thao tác huỷ) | $O(n)$ | Khi hoàn tác thao tác huỷ ở đầu danh sách, `ds_lich.insert(vi_tri, bien_so)` phải dịch $n$ phần tử sang phải. |
| `TramSac.xe_den` | $O(n)$ | Phải duyệt cả hai hàng đợi để kiểm tra biển số trùng trước khi `enqueue` ($O(1)$). |
| `TramSac.goi_xe` | $O(1)$ | Chỉ kiểm tra biến `_lien_tiep`, `is_empty()`, gọi `dequeue()` và `gan_day.append()`. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)
20000 | 695.6 | 6.4 | 1.2
40000 | 2987.3 | 14.7 | 1.9
80000 | 27706.8 | 54.5 | 9.6
```

Nhận xét: Khi $n$ tăng gấp đôi (`20.000 -> 40.000 -> 80.000`), thời gian của `list.pop(0)` tăng theo cấp số nhân bậc hai (khoảng **4,3 lần** rồi **9,3 lần**, từ `695,6 ms` vọt lên `27.706,8 ms`) vì mỗi lần xóa đầu danh sách phải dịch toàn bộ phần tử còn lại sang trái ($O(n^2)$ tổng thể). Ngược lại, `LinkedQueue.dequeue()` và `deque.popleft()` tăng gần tuyến tính ($O(n)$ tổng thể vì mỗi lần lấy đầu chỉ tốn $O(1)$), trong đó `deque` nhanh hơn `LinkedQueue` khoảng 5–7 lần nhờ được cài đặt bằng ngôn ngữ C với các khối bộ nhớ liên tiếp. Vì vậy, VoltGo nên dùng `LinkedQueue` cho bài toán tự cài đặt không dùng thư viện ngoài, hoặc `collections.deque` trong sản phẩm thực tế thay vì `list.pop(0)`.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| `ai_tong_kwh` | Đúng | $O(n)$ | Duyệt một lượt qua `ds_phien` để cộng dồn `phien["kwh"]`, không làm thay đổi danh sách đầu vào. |
| `ai_bo_phien_xong` | Sai | $O(n^2)$ | Thứ nhất, gọi `ds_phien.remove(phien)` làm **biến đổi trực tiếp** danh sách đầu vào; thứ hai, xóa phần tử trong khi lặp khiến phần tử `"xong"` đứng liền sau bị nhảy cóc bỏ sót; thứ ba, `remove` lồng trong vòng lặp làm độ phức tạp thành $O(n^2)$. |
| `ai_dem_luot` | Đúng kết quả nhưng chậm | $O(n^2)$ | Giữ đúng thứ tự xuất hiện đầu tiên, nhưng mỗi vòng lặp lại dựng list `[cap[0] for cap in ket_qua]` và gọi `ds_bien_so.count(bs)` mất $O(n)$, nên tổng thời gian là $O(n^2)$. |
