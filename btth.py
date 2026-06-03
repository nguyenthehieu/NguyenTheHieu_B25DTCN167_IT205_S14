grade_book = [
    {"id": "SV01", "name": "Nguyễn Văn A", "info": (8.5, 7.0)},
    {"id": "SV02", "name": "Trần Thị B", "info": (6.0, 9.0)}
]

def display_grades(book):
    print("--- BẢNG ĐIỂM HỌC SINH ---")
    print(f"{'Mã SV':<10} | {'Tên Học sinh':<20} | {'Điểm Toán':<10} | {'Điểm Anh':<10} | {'Điểm TB':<10}")
    print("-" * 80)

    for student in book:
        math_score, english_score = student["info"]
        average_score = (math_score + english_score) / 2

        print(
            f"{student['id']:<10} | "
            f"{student['name']:<20} | "
            f"{math_score:<10} | "
            f"{english_score:<10} | "
            f"{average_score:<10.2f}"
        )

def add_student(book):
    while True:
        new_id = input("Nhập mã học sinh mới: ").upper().strip()

        flag = False
        for student in book:
            if student["id"] == new_id:
                flag = True
                break

        if flag:
            print("Mã học sinh đã tồn tại. Vui lòng nhập mã khác.")
        else:
            break

    new_name = input("Nhập tên học sinh: ").strip()
    math = float(input("Nhập điểm Toán: "))
    english = float(input("Nhập điểm Anh: "))

    new_student = {
        "id": new_id,
        "name": new_name,
        "info": (math, english)
    }

    book.append(new_student)

    print(f"Thành công: Đã thêm học sinh {new_id} vào hệ thống!")

def update_scores(book):
    id_search = input("Nhập mã học sinh cần cập nhật điểm: ").upper().strip()
    found = False
    for student in book:
        if student["id"] == id_search:
            found = True

            new_math = float(input("Nhập điểm Toán mới: "))
            new_english = float(input("Nhập điểm Anh mới: "))
            student["info"] = (new_math, new_english)
            print(f"Thành công: Đã cập nhật điểm cho học sinh {id_search}!")
            break
    if not found:
        print("Không tìm thấy mã học sinh")

def delete_student(book):
    id_search = input("Nhập mã học sinh cần xóa: ").upper().strip()
    found = False
    for student in book:
        if student["id"] == id_search:
            found = True
            book.remove(student)
          
            print(f"Thành công: Đã xóa hồ sơ học sinh {id_search}!")
            break
    if not found:
        print("Không tìm thấy mã học sinh")

while True:
    print("""
=== HỆ THỐNG QUẢN LÝ ĐIỂM SỐ ===
1. Xem bảng điểm học sinh
2. Thêm hồ sơ học sinh mới
3. Cập nhật điểm số
4. Xóa hồ sơ học sinh
5. Thoát chương trình
================================
""")

    choice = int(input("Chọn chức năng (1-5): "))

    match choice:
        case 1:
            display_grades(grade_book)

        case 2:
            add_student(grade_book)

        case 3:
            update_scores(grade_book)
    
        case 4:
            delete_student(grade_book)

        case 5:
            print("Thoát chương trình!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")