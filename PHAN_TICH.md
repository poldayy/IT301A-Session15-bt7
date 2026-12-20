# Bài 7 · Gom chuyến theo quận trên bảng điều phối Xanh SM

## 1. Chạy tay mã cũ

Mỗi cột là một khóa của `groups`. Để bảng gọn, 101 viết tắt cho mã chuỗi `CX101`, tương tự với các mã còn lại. Dấu — nghĩa là khóa chưa tồn tại, còn `[]` là khóa đã có nhưng chưa có chuyến.

| Sau chuyến | Ba Đình | Cầu Giấy | Hai Bà Trưng | Khác | Số list riêng biệt |
|---|---|---|---|---|---|
| CX101 | [101] | [101] | [101] | — | 1 |
| CX102 | [101, 102] | [101, 102] | [101, 102] | — | 1 |
| CX103 | [101, 102, 103] | [101, 102, 103] | [101, 102, 103] | — | 1 |
| CX104 | [101, 102, 103] | [101, 102, 103] | [101, 102, 103] | [104] | 2 |
| CX105 | [101, 102, 103, 105] | [101, 102, 103, 105] | [101, 102, 103, 105] | [104] | 2 |
| CX106 | [101, 102, 103, 105, 106] | [101, 102, 103, 105, 106] | [101, 102, 103, 105, 106] | [104] | 2 |
| CX107 | [101, 102, 103, 105, 106] | [101, 102, 103, 105, 106] | [101, 102, 103, 105, 106] | [107] | 2 |

Dùng `trips` của đề và `districts = ["Ba Đình", "Cầu Giấy", "Hai Bà Trưng"]` để kiểm chứng.

```python
groups = dict.fromkeys(districts, [])
for code, district in trips:
    if district in groups:
        groups[district].append(code)
    else:
        groups["Khác"] = [code]
    print(code, [id(v) for v in groups.values()], len({id(v) for v in groups.values()}))
```

Kết quả một lần chạy, theo thứ tự cột trong bảng. Các số ID có thể thay đổi giữa các lần chạy.

```text
CX101 [140195811554368, 140195811554368, 140195811554368] 1
CX102 [140195811554368, 140195811554368, 140195811554368] 1
CX103 [140195811554368, 140195811554368, 140195811554368] 1
CX104 [140195811554368, 140195811554368, 140195811554368, 140195811553536] 2
CX105 [140195811554368, 140195811554368, 140195811554368, 140195811553536] 2
CX106 [140195811554368, 140195811554368, 140195811554368, 140195811553536] 2
CX107 [140195811554368, 140195811554368, 140195811554368, 140195809674752] 2
```

Ba ID đầu luôn trùng nhau. Từ CX104 có thêm một list cho nhóm Khác. CX107 thay thế list chứa CX104 nên cuối cùng bốn khóa chỉ trỏ đến hai list.

## 2. Tách list cho từng quận

Python tạo `[]` một lần trước khi gọi `dict.fromkeys(districts, [])`. Hàm gán cùng tham chiếu đó cho mọi khóa. Khi `append` sửa list tại chỗ, cả ba quận đều thấy thay đổi. Cách sau tạo một list mới ở mỗi lượt lặp.

```python
groups = {district: [] for district in districts}
```

## 3. Giữ đủ chuyến ngoài danh sách

Dòng `groups["Khác"] = [code]` gán lại giá trị mỗi lần gặp quận ngoài danh sách, khiến CX107 ghi đè CX104. Trong nhánh `else`, có thể dùng một trong hai cách sau.

```python
groups.setdefault("Khác", []).append(code)
```

```python
if "Khác" not in groups:
    groups["Khác"] = []
groups["Khác"].append(code)
```

Cả hai chỉ thêm khóa khi cần và đều tốn O(1) trung bình cho mỗi chuyến, tính cả chi phí thêm vào list theo kiểu khấu hao. Với `setdefault`, Python vẫn tạo đối số `[]` mỗi lần gọi nhưng bỏ qua list mới nếu khóa đã tồn tại.

## 4. Tìm quận đông nhất

`max(groups, key=len)` duyệt khóa. Độ dài của Ba Đình, Cầu Giấy, Hai Bà Trưng và Khác lần lượt là 7, 8, 12 và 4 ký tự, tính cả khoảng trắng. Vì vậy mã cũ chọn Hai Bà Trưng. Cần so độ dài list chuyến của từng khóa.

```python
def busiest(groups):
    best = None
    max_count = -1
    for district, codes in groups.items():
        if len(codes) > max_count:
            best = district
            max_count = len(codes)
    return best
```

Khởi tạo mức lớn nhất bằng -1 giúp quận đầu tiên được chọn ngay cả khi mọi list đều rỗng. Nếu dict rỗng, vòng lặp không chạy và hàm trả về `None`.

## 5. Xử lý hòa

Điều kiện `>` giữ quận đầu tiên đạt số chuyến cao nhất. Dùng `>=` sẽ thay kết quả mỗi khi hòa, nên quận cuối cùng trong nhóm đồng hạng cao nhất thắng. Ví dụ B đứng trước A và mỗi quận có một chuyến thì `>` chọn B, còn `>=` chọn A. Quy tắc rõ ràng giúp các ca trực điều xe nhất quán theo thứ tự ưu tiên trên bảng.

## 6. Độ phức tạp

Khởi tạo k quận tốn O(k). Với khóa tên quận có độ dài giới hạn, `district in groups` tra cứu bằng bảng băm mất O(1) trung bình. Mỗi chuyến được thêm đúng một lần, nên tổng thời gian trung bình là **O(k + n)**. Kết quả chiếm O(k + n) bộ nhớ, phần phụ ngoài kết quả là O(1).

Nếu dùng `district in districts`, Python phải dò tuần tự tối đa k phần tử mỗi chuyến. Khi k ≥ 1, tổng thời gian có thể lên tới O(k + nk).

## 7. Năm bộ dữ liệu thử

| Trường hợp | trips | districts | groups mong đợi | busiest |
|---|---|---|---|---|
| Không có chuyến | `[]` | `["B", "A"]` | `{"B": [], "A": []}` | `"B"` |
| Toàn bộ ngoài danh sách | `[("X","C"), ("Y","D")]` | `["B","A"]` | `{"B": [], "A": [], "Khác": ["X","Y"]}` | `"Khác"` |
| Không theo dõi quận nào | `[("X","A")]` | `[]` | `{"Khác": ["X"]}` | `"Khác"` |
| Hai quận hòa | `[("X","A"), ("Y","B")]` | `["B","A"]` | `{"B": ["Y"], "A": ["X"]}` | `"B"` |
| Tên dài nhất có ít chuyến nhất | Bảy chuyến bên dưới | `["Ba Đình","Cầu Giấy","Hai Bà Trưng"]` | Theo kết quả bên dưới | `"Ba Đình"` |

Dữ liệu và kết quả cho trường hợp thứ năm

```python
trips = [('CX101', 'Ba Đình'), ('CX102', 'Cầu Giấy'), ('CX103', 'Ba Đình'), ('CX104', 'Long Biên'), ('CX105', 'Cầu Giấy'), ('CX106', 'Ba Đình'), ('CX107', 'Gia Lâm')]
groups = {
    "Ba Đình": ["CX101", "CX103", "CX106"],
    "Cầu Giấy": ["CX102", "CX105"],
    "Hai Bà Trưng": [],
    "Khác": ["CX104", "CX107"],
}
```

Nếu cả hai đầu vào đều rỗng, kết quả là `{}` và `busiest({})` trả về `None`.

## 8. Thứ tự khóa

Python 3.7 trở lên bảo toàn thứ tự chèn khóa trong dict. Hàm tạo đủ quận theo thứ tự của `districts` trước khi đọc chuyến. Khóa dự phòng Khác chỉ được thêm khi gặp chuyến ngoài danh sách đầu tiên. Các lần thêm mã sau chỉ sửa list nên khóa này luôn ở cuối mà không cần sắp xếp. Trong ví dụ, thứ tự là Ba Đình → Cầu Giấy → Hai Bà Trưng → Khác.
