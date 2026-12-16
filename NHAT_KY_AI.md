# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Antigravity (Gemini) | Phiên làm việc cục bộ trong IDE (VS Code / Antigravity) | Hỗ trợ triển khai Phần 2 (`tram_sac.py`, `tien_sac.py`, `do_hieu_nang.py`, `main.py`, `bo_phien_xong` trong `ai_thong_ke.py`) và kiểm thử đối chiếu. |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| `ai_tong_kwh` | Giữ | `[{"bien_so": "51K-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51K-222.22", "kwh": 20, "trang_thai": "xong"}, {"bien_so": "51K-333.33", "kwh": 15, "trang_thai": "dang_sac"}]` $\rightarrow$ trả về `45` | Tính đúng tổng kWh, duyệt 1 lượt $O(n)$, bộ nhớ phụ $O(1)$, không sửa `ds_phien`. |
| `ai_bo_phien_xong` | Loại bỏ (viết lại thành `bo_phien_xong`) | Dùng dữ liệu 3 phiên trên (2 phiên `"xong"` đứng liền nhau): `ai_bo_phien_xong(ds_copy)` trả về tới 2 phần tử gồm cả `"51K-222.22"` (`trang_thai == "xong"`) và rút ngắn `ds_copy` từ `3` xuống `2`. | Gọi `ds_phien.remove(phien)` vừa phá vỡ yêu cầu không sửa danh sách gốc, vừa nhảy cóc phần tử `"xong"` đứng kế tiếp, lại tốn $O(n^2)$. Bản sửa `bo_phien_xong` dùng list comprehension lọc 1 lượt $O(n)$, giữ nguyên đầu vào. |
| `ai_dem_luot` | Giữ (ghi chú cần tối ưu nếu dữ liệu lớn) | `["A", "B", "A", "C", "B", "A"]` $\rightarrow$ `[("A", 3), ("B", 2), ("C", 1)]` | Trả về đúng kết quả theo thứ tự xuất hiện đầu tiên nhưng tốn $O(n^2)$ vì tạo list kiểm tra trùng và gọi `.count()` trong vòng lặp; chấp nhận được ở quy mô nhỏ hoặc nâng cấp lên `dict` ($O(n)$) khi ngoài ràng buộc `C-03`. |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

- **Trường hợp phát hiện khi kiểm tra biên của `TramSac.xe_den` và `main.py`:**
  - Nếu dùng thẳng `int(pin_text)` để kiểm tra phần trăm pin trong `xe_den` (hoặc `int(kwh_text)` trong `main.py`), Python chấp nhận các chuỗi có dấu gạch dưới như `"1_5"` (trả về `15`) hoặc số có ký tự Unicode dạng chữ số khác (`"²"`), đồng thời nếu kiểm tra trùng trong `hang_uu_tien`/`hang_thuong` bằng `to_list()` thì sẽ cấp phát thêm mảng phụ $O(n)$ không cần thiết.
  - **Dữ liệu thử kiểm chứng:** Thử nhập `"1_5"`, `"-1"`, `"101"`, `"15.5"`, `""` cho pin; thử gọi `goi_xe()` với 5 xe ưu tiên `U1..U5` và 2 xe thường `T1, T2` (đối chiếu đúng chuỗi `U1, U2, U3, T1, U4, U5, T2` và `gan_day` chỉ giữ 5 xe gần nhất); thử chức năng 5–8 trong `main.py` với biển số sai định dạng (`"ABC"`) để chắc chắn không in thừa dòng `Lịch sạc:`.
  - **Cách xử lý:** Ràng buộc kiểm tra từng ký tự ASCII `"0" <= ch <= "9"` trên chuỗi đã `strip()`, duyệt trực tiếp con trỏ `Node` ở `_co_trong_hang` với $O(1)$ bộ nhớ phụ, và tách rõ nhánh `try/except ValueError` trong `main.py`.
