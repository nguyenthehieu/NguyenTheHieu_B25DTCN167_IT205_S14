# Gây ra lỗi TypeError vì chưa ép kiểu dữ liệu đúng
#Biến order_total đang máng kiểu string nên gây ra lỗi khi cộng thêm
#Ban đầu 15000 được gán cho discount nên tính bị sai, 0.1 được gán cho shipping_fee

def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    print("Đã tính xong tổng tiền:", total)
    return total

# Đơn hàng mua áo thun: Giá 100000, giảm giá 10% (0.1), phí ship 15000
# Gọi hàm để tính tiền
order_total = float(calculate_final_price(100000, 0.1, 15000))

# Hệ thống cộng thêm 5000 phí đóng gói vào tổng tiền đơn hàng
final_payment = order_total + 5000

print("Khách hàng cần thanh toán:", final_payment)