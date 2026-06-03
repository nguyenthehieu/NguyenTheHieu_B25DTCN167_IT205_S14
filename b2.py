#Biến total_points được khai báo ở dòng 2 là biến cục bộ nên gây lỗi


total_points = 100

def add_reward_points(points_earned):
    global total_points
    total_points = total_points + points_earned
    print("Đã cộng thêm", points_earned, "điểm.")

add_reward_points(50)
print("Tổng điểm hiện tại của khách hàng:", total_points)