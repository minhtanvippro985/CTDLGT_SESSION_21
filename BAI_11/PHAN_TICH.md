# Phân tích và thiết kế: cước theo vùng và khối lượng

## 1. Input / Output

| Hàm | Đầu vào | Trường hợp thường | Bẫy |
|---|---|---|---|
| `normalize(text)` | `text: str`; có sẵn, bỏ khoảng trắng hai đầu và đổi chữ thường | Chuỗi đã chuẩn hóa | Không định nghĩa riêng lỗi; `quote` xử lý tên vùng |
| `table_error(limits, fees)` | `limits: list[int]`, `fees: list[int]` | `None` | Thiếu/thừa mức cước: `"số mức cước phải nhiều hơn số ngưỡng một"`; ngưỡng `<= 0` hoặc không tăng ngặt: `"ngưỡng phải dương và tăng dần"` |
| `quote(zone, weight, tables)` | `zone: str`, `weight: int/float`, `tables: dict` | Trả cước `int` | Vùng lạ: `Vùng không hợp lệ: <zone>`; khối lượng `<= 0`: `Khối lượng không hợp lệ: <weight>`; bảng lỗi: `Bảng cước lỗi (<zone>): <lý do>` |
| `quote_many(orders, tables)` | `orders: list[(ma_don, zone, weight)]`, `tables: dict` | Mỗi dòng đơn có vùng chuẩn hóa và cước; dòng cuối là tổng | Đơn lỗi được ghi ra riêng; không cộng vào tổng; list rỗng chỉ có `"Tổng cước: 0"` |

## 2. Chọn `bisect_left`

Vùng liên tỉnh có ngưỡng `[500, 1000, 2000, 3000, 5000]` và mức `[32000, 37000, 45000, 52000, 68000, 90000]`. Quy tắc `"đến"` gồm cả ngưỡng, nên đúng ngưỡng phải dùng mức ngay tại chỉ số đó: `bisect_left`.

| Gam | `bisect_left` -> mức | `bisect_right` -> mức | Cước đúng |
|---|---|---|---|
| 500 | `0 -> 32000` | `1 -> 37000` | `32000` |
| 501 | `1 -> 37000` | `1 -> 37000` | `37000` |
| 3000 | `3 -> 52000` | `4 -> 68000` | `52000` |
| 3001 | `4 -> 68000` | `4 -> 68000` | `68000` |

## 3. Chạy tay bảng lỗi `[500, 500, 2000]`

- `bisect_left([500, 500, 2000], 500) = 0`; với trọng lượng 500, thư viện trả số nhưng ngưỡng trùng làm mức có ý nghĩa không xác định.
- `bisect_left([500, 500, 2000], 700) = 2`; cước phụ thuộc vị trí trùng thứ hai thay vì bảng tăng ngặt hợp lệ.

Vì `bisect_left` chỉ dựa trên thứ tự sắp xếp, hai ngưỡng trùng vẫn được coi là vị trí hợp lệ kỹ thuật. Do đó bắt buộc gọi `table_error` trước khi tra; bảng `[500, 500, 2000]` phải trả lỗi và không trả cước.

## 4. Thiết kế `quote` và lưu đồ

1. Chuẩn hóa tên vùng bằng `normalize(zone)`.
2. Nếu vùng không có trong `tables`, trả `Vùng không hợp lệ: <zone>` trước.
3. Nếu `weight <= 0`, trả `Khối lượng không hợp lệ: <weight>`.
4. Lấy `(limits, fees)` của vùng.
5. Gọi `table_error(limits, fees)` để kiểm tra bảng.
6. Nếu bảng lỗi, trả `Bảng cước lỗi (<norm_zone>): <lý do>`.
7. Dùng `bisect_left(limits, weight)` và trả `fees[idx]`.

Luồng: `chuẩn hóa -> kiểm tra vùng -> kiểm tra khối lượng -> kiểm tra bảng -> bisect_left -> cước`.

## 5. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi tính tay | Kết quả chạy thật |
|---|---|---|
| `quote(" nội thành ", 500, TABLES)` | `22000` | `22000` |
| `quote("LIÊN TỈNH", 3001, TABLES)` | `68000` | `68000` |
| `quote("hải đảo", 800, TABLES)` | `"Vùng không hợp lệ: hải đảo"` | đúng thông báo |
| `quote("nội thành", 0, TABLES)` | `"Khối lượng không hợp lệ: 0"` | đúng thông báo |
| `quote("nội thành", 700, bảng [500,500,2000])` | `"Bảng cước lỗi (nội thành): ngưỡng phải dương và tăng dần"` | đúng thông báo |
| `quote("nội thành", 700, bảng [500,1000] + [22000,27000])` | `"Bảng cước lỗi (nội thành): số mức cước phải nhiều hơn số ngưỡng một"` | đúng thông báo |
| `quote_many([], TABLES)` | `["Tổng cước: 0"]` | đúng |

`pytest -q`: 5 test đều xanh.

## 6. Độ phức tạp và đề xuất tối ưu

Mỗi đơn gọi `quote` mất `O(k)` để kiểm tra bảng và `O(log k)` để tra bằng `bisect_left`. Với `m` đơn: `O(m(k + log k))`.

Kiểm tra trong mỗi `quote` không làm sai nghiệp vụ nhưng lặp lại công việc. Nên kiểm tra và cache trạng thái từng bảng một lần khi khởi động hoặc lần đầu dùng, sau đó `quote` chỉ tra vùng, khối lượng và `bisect_left`. Phương án này giảm chi phí từ `m*k` xuống `O(v*k + m*log k)`, với `v` là số vùng đã dùng.
