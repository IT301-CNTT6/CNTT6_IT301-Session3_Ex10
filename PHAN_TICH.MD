
# PHÂN TÍCH VÀ THIẾT KẾ: ĐỊNH DẠNG TIỀN

## 1. Phân tích Input/Output

| Hàm | Đầu vào | Đầu ra thông thường | Đầu ra trong các bẫy |
| --- | --- | --- | --- |
| format_money(amount) | amount: int | Chuỗi số tiền có dấu chấm phân cách | Giữ nguyên số dưới 1000, giữ đủ ba chữ số mỗi nhóm, xử lý số âm và số lớn |
| receipt_line(name, amount) | name: str, amount: int | Chuỗi biên lai chuyển tiền | Loại bỏ khoảng trắng thừa, thay tên trống bằng "Không rõ người nhận" |

Các trường hợp đặc biệt của format_money:

- Số dưới 1000: 950 trả về "950".
- Nhóm có số 0 ở đầu: 1005 trả về "1.005".
- Số âm: -1500000 trả về "-1.500.000".
- Số lớn: 2500000000 trả về "2.500.000.000".

Các trường hợp đặc biệt của receipt_line:

- Tên có khoảng trắng thừa: chuẩn hóa về một dấu cách
  giữa các từ.
- Tên trống: sử dụng "Không rõ người nhận".
- Số tiền được định dạng bằng hàm format_money.

## 2. Ba câu hỏi kiểm tra đệ quy

### Câu 1: Trường hợp cơ sở là gì?

Khi amount nhỏ hơn 1000 và không âm,
trả về str(amount).

Ví dụ:
- format_money(0) = "0"
- format_money(7) = "7"
- format_money(950) = "950"

### Câu 2: Phần ghép từ kết quả nhỏ hơn ra sao?

Tách số tiền thành hai phần:

- first_part = amount // 1000
- last_part = amount % 1000

Gọi đệ quy để định dạng first_part, sau đó ghép
dấu chấm và ba chữ số cuối.

Công thức:

format_money(first_part) + "." + str(last_part).zfill(3)

Sử dụng zfill(3) để đảm bảo nhóm cuối luôn đủ
ba chữ số.

### Câu 3: Mỗi lần gọi tiến về cơ sở thế nào?

Mỗi lần gọi đệ quy, số tiền được chia nguyên cho 1000.

Giá trị amount giảm dần cho đến khi nhỏ hơn 1000.
Khi đó hàm trả về kết quả và kết thúc đệ quy.

Hàm receipt_line không sử dụng đệ quy trực tiếp.
Hàm này chỉ gọi format_money để định dạng số tiền.

## 3. Chạy tay format_money(1005000)

### Quá trình gọi đệ quy

| Lời gọi | amount | Phần đầu | Ba chữ số cuối |
| --- | --- | --- | --- |
| 1 | 1005000 | 1005 | 000 |
| 2 | 1005 | 1 | 005 |
| 3 | 1 | Không chia | Không chia |

### Quá trình trả kết quả

| Lời gọi | Cách ghép | Kết quả |
| --- | --- | --- |
| format_money(1) | str(1) | "1" |
| format_money(1005) | "1" + "." + "005" | "1.005" |
| format_money(1005000) | "1.005" + "." + "000" | "1.005.000" |

Kết quả cuối cùng: "1.005.000".

### Nguyên nhân xuất hiện kết quả sai 1.5.0

Nếu sử dụng str(last_part) mà không dùng zfill(3):

- 1005 % 1000 = 5, chuyển thành chuỗi "5".
- 1005000 % 1000 = 0, chuyển thành chuỗi "0".

Khi ghép kết quả:

- format_money(1) = "1"
- format_money(1005) = "1.5"
- format_money(1005000) = "1.5.0"

Kết quả sai vì các nhóm phía sau không đủ ba chữ số.

Cách khắc phục: sử dụng str(last_part).zfill(3).

## 4. Xử lý số âm

Số âm nên được xử lý trước khi thực hiện phần
đệ quy chia cho 1000.

Nếu amount < 0:

return "-" + format_money(-amount)

Lý do:

- Chuyển số âm thành số dương để dễ xử lý.
- Dấu trừ chỉ xuất hiện một lần ở đầu kết quả.
- Tránh sai kết quả khi chia nguyên và chia lấy dư
  với số âm.

Ví dụ:

format_money(-1500000)
= "-" + format_money(1500000)
= "-" + "1.500.000"
= "-1.500.000"

## 5. Số lời gọi đệ quy

Gọi d là số chữ số của số tiền, không tính dấu âm.

Mỗi lần gọi đệ quy loại bỏ ba chữ số cuối.

Số lời gọi đối với số không âm là ceil(d / 3).
Trong đó ceil là phép làm tròn lên.

Nếu số tiền âm thì có thêm một lời gọi để
chuyển số âm thành số dương.

| Số tiền | Số chữ số | Số lời gọi |
| --- | --- | --- |
| 950 | 3 | 1 |
| 1005 | 4 | 2 |
| 1005000 | 7 | 3 |
| 2500000000 | 10 | 4 |
| -1500000 | 7 | 4 |

Không cần lo RecursionError đối với các số tiền
thông thường vì số lời gọi đệ quy rất ít.

Tuy nhiên, nếu số nguyên có hàng nghìn chữ số,
hàm vẫn có thể vượt giới hạn đệ quy của Python.

## 6. So sánh với cách xử lý chuỗi

Có thể chuyển số tiền sang chuỗi bằng str(amount),
sau đó chèn dấu chấm vào mỗi nhóm ba chữ số
tính từ phải sang trái.

Cách này không bắt buộc sử dụng đệ quy.
Có thể sử dụng vòng lặp và thao tác cắt chuỗi.

Ưu điểm:
- Không bị giới hạn độ sâu đệ quy khi dùng vòng lặp.

Nhược điểm:
- Phải xử lý vị trí cắt chuỗi và dấu âm riêng,
  dễ sai vị trí chèn dấu chấm.

Trong bài này, sử dụng phương pháp chia cho 1000
để đáp ứng yêu cầu luyện tập đệ quy.

## 7. Bộ dữ liệu kiểm thử

| Hàm | Đầu vào | Kết quả mong đợi | Kết quả chạy thật | Trạng thái |
| --- | --- | --- | --- | --- |
| format_money | 0 | "0" | "0" | Đạt |
| format_money | 7 | "7" | "7" | Đạt |
| format_money | 950 | "950" | "950" | Đạt |
| format_money | 1000 | "1.000" | "1.000" | Đạt |
| format_money | 1005 | "1.005" | "1.005" | Đạt |
| format_money | 45000 | "45.000" | "45.000" | Đạt |
| format_money | 1234567 | "1.234.567" | "1.234.567" | Đạt |
| format_money | 1000005 | "1.000.005" | "1.000.005" | Đạt |
| format_money | -1500000 | "-1.500.000" | "-1.500.000" | Đạt |
| format_money | -999 | "-999" | "-999" | Đạt |
| format_money | 2500000000 | "2.500.000.000" | "2.500.000.000" | Đạt |

Kiểm thử hàm receipt_line:

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật | Trạng thái |
| --- | --- | --- | --- |
| ("  Nguyễn   Văn  An  ", 1005000) | Chuyển tiền cho Nguyễn Văn An: 1.005.000đ | Chuyển tiền cho Nguyễn Văn An: 1.005.000đ | Đạt |
| ("   ", 20000) | Chuyển tiền cho Không rõ người nhận: 20.000đ | Chuyển tiền cho Không rõ người nhận: 20.000đ | Đạt |

## 8. Độ phức tạp

Gọi:
- d là số chữ số của số tiền.
- n là giá trị tuyệt đối của số tiền.

Mỗi lần đệ quy giảm ba chữ số.

Theo mô hình mỗi bước xử lý có chi phí O(1):

- Thời gian theo số chữ số: O(d).
- Thời gian theo giá trị số tiền: O(log n).
- Bộ nhớ ngăn xếp đệ quy: O(d), tương đương O(log n).

Hai cách ghi đều đúng trong mô hình đơn giản vì
số chữ số của một số nguyên dương được tính bằng:

d = floor(log10(n)) + 1

Do đó d tăng theo logarit của n.

Lưu ý: trong Python, phép nối chuỗi phải sao chép
các ký tự và phép chia số nguyên rất lớn không
có chi phí cố định.

Nếu tính đầy đủ chi phí này, cách triển khai trên
có thời gian O(d²), tương đương O((log n)²).

## 9. Kết luận

Chương trình sử dụng đệ quy để định dạng số tiền,
xử lý đầy đủ năm bẫy dữ liệu.

Hàm format_money có trường hợp cơ sở rõ ràng,
mỗi lần gọi đều tiến về trường hợp cơ sở và ghép
kết quả chính xác.

Hàm receipt_line chuẩn hóa tên người nhận,
xử lý tên trống và tạo biên lai đúng yêu cầu.
