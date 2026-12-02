def format_money(amount):
    # Xử lý số âm trước khi đệ quy.
    if amount < 0:
        return "-" + format_money(-amount)
    # Trường hợp cơ sở: số tiền dưới 1000.
    if amount < 1000:
        return str(amount)
    # Chia thành phần đầu và ba chữ số cuối.
    first_part = amount // 1000
    last_part = amount % 1000
    # Ghép kết quả đệ quy với nhóm đủ ba chữ số.
    return format_money(first_part) + "." + str(last_part).zfill(3)


def receipt_line(name, amount):
    # Loại bỏ khoảng trắng thừa trong tên.
    name = " ".join(name.split())
    # Xử lý trường hợp tên trống.
    if not name:
        name = "Không rõ người nhận"
    return f"Chuyển tiền cho {name}: {format_money(amount)}đ"

if __name__ == "__main__":
    print(format_money(0))
    print(format_money(950))
    print(format_money(1000))
    print(format_money(1005))
    print(format_money(45000))
    print(format_money(1234567))
    print(format_money(1000005))
    print(format_money(2500000000))
    print(format_money(-1500000))
    print(receipt_line("  Nguyễn   Văn  An  ", 1005000))
    print(receipt_line("   ", 20000))