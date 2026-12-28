# Phân tích lỗi: máy gom đơn đứng yên khi tra mã tuyến

## 1. Chạy tay find_route(routes, "TD-11"), giới hạn 5 vòng

| Vòng | lo | hi | mid | routes[mid] | Quyết định | Độ dài đoạn |
|---|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | "Q1-07" | nhỏ hơn `"TD-11"` nên `lo = mid = 2` | 6 |
| 2 | 2 | 5 | 3 | "Q3-02" | nhỏ hơn `"TD-11"` nên `lo = mid = 3` | 4 |
| 3 | 3 | 5 | 4 | "TD-05" | nhỏ hơn `"TD-11"` nên `lo = mid = 4` | 3 |
| 4 | 4 | 5 | 4 | "TD-05" | nhỏ hơn `"TD-11"` nên `lo = mid = 4` | 2 |
| 5 | 4 | 5 | 4 | "TD-05" | nhỏ hơn `"TD-11"` nên `lo = mid = 4` | 2 |

Từ vòng 4 trở đi, khoảng tìm kiếm không còn thu hẹp.

## 2. Câu hỏi soát lỗi trả lời "không"

Câu hỏi 3 — **đoạn có ngắn đi ít nhất một phần tử sau mỗi vòng không?** — trả lời là không.
Nguyên nhân bắt đầu từ vòng 4: lệnh `lo = mid` không bỏ phần tử `mid` đã xét.

## 3. Lỗi thứ hai (tra AA-00)

Chỉ sửa `lo = mid + 1` nhưng để nguyên `hi = mid` thì `"AA-00"` chạy như sau:

| Vòng | lo | hi | mid | routes[mid] | Quyết định | Độ dài đoạn |
|---|---|---|---|---|---|---|
| 1 | 0 | 5 | 2 | "Q1-07" | lớn hơn `"AA-00"` nên `hi = mid = 2` | 3 |
| 2 | 0 | 2 | 1 | "Q1-01" | lớn hơn `"AA-00"` nên `hi = mid = 1` | 2 |
| 3 | 0 | 1 | 0 | "BT-02" | lớn hơn `"AA-00"` nên `hi = mid = 0` | 1 |
| 4 | 0 | 0 | 0 | "BT-02" | lớn hơn `"AA-00"` nên `hi = mid = 0` | 1 |

Dòng lỗi thứ hai là `hi = mid`. Phần tử `mid` đã xét và khác mã cần tìm, nên phải dùng `hi = mid - 1`.

## 4. Vì sao Q1-07, BT-02 và Q1-01 không bị treo

`"Q1-07"` trúng ngay `mid = 2` ở vòng đầu. `"BT-02"` và `"Q1-01"` cũng trúng phần tử trước khi thuật toán rơi vào trạng thái hai phần tử kẹt. Vì vậy các kiểm thử chỉ tra ba mã này không bộc lộ đủ cả hai lỗi.

## 5. Vì sao hàm sau khi sửa luôn dừng

Nếu trúng mã thì hàm trả ngay.

- Nếu `routes[mid] < route`, đoạn mới là `[mid + 1, hi]`, bỏ `mid` khỏi đầu.
- Nếu `routes[mid] > route`, đoạn mới là `[lo, mid - 1]`, bỏ `mid` khỏi cuối.

Độ dài mới `hi - lo + 1` giảm ít nhất 1 sau mỗi vòng không trúng. Khi `lo > hi`, vòng kết thúc và hàm trả `None`. Do đó hàm luôn dừng.

## 6. Số vòng nhiều nhất với 500 tuyến

Với 500 phần tử, số lần chia đoạn không vượt quá `ceil(log2(500)) = 9` lần lặp kiểm tra (số vòng thực tế phụ thuộc vị trí tìm kiếm).

## 7. Độ phức tạp

Thời gian: `O(log n)` cho cả tìm thấy lẫn không tìm thấy.

Bộ nhớ phụ: `O(1)` vì chỉ dùng các biến `lo`, `hi`, `mid`.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| `[]`, tìm `"Q1-01"` | `None` | `None` |
| `["Q1-01"]`, tìm `"AA-00"` (nhỏ hơn) | `None` | `None` |
| `["Q1-01"]`, tìm `"ZZ-99"` (lớn hơn) | `None` | `None` |
| `["Q1-01", "Q1-07"]`, tìm từng tuyến | `0`, `1` | `0`, `1` |
| `["BT-02", "Q1-01", "Q1-07", "Q3-02", "TD-05", "TD-11"]`, tìm `"BT-02"` | `0` | `0` |
| Cùng list trên, tìm `"TD-11"` | `5` | `5` |
| Cùng list trên, tìm `"Q2-04"` | `None` | `None` |

Đã chạy `pytest -q`; 4 test đều xanh, gồm kịch bản 500 tuyến ngẫu nhiên.
