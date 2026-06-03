students = [
    {
        "student_id": "RA001",
        "name": "Nguyễn Văn A",
        "math_score": 8.5,
        "english_score": 7.0
    },
    {
        "student_id": "RA002",
        "name": "Trần Thị B",
        "math_score": 9.0,
        "english_score": 9.5
    }
]

def display_students(student_list):
    if not student_list:
        print("Danh sách học viên hiện đang rỗng")
    
    else:
        for student in student_list:
            print(f"Mã SV: {student['student_id']} | Tên: {student['name']} | Toán: {student['math_score']} | Anh: {student['english_score']}")

def add_student(student_list):
    new_student = {}
    while True:
        new_id = input("Nhập mã học sinh mới: ").upper().strip()

        flag = False
        for student in student_list:
            if student["student_id"] == new_id:
                flag = True
                break

        if flag:
            print("Mã học sinh đã tồn tại. Vui lòng nhập mã khác.")
        else:
            new_student["student_id"] = new_id
            break

    while True:
        new_name = input("Nhập tên học sinh: ").strip()
        
        if new_name == "":
            print("Tên học sinh không được để trống")
        else:
            new_student["name"] = new_name
            break

    while True:
        math_score = float(input("Nhập điểm Toán: "))
        if 0 <= math_score <= 10:
            new_student["math_score"] = math_score
            break
        else:
            print("Điểm phải nằm trong khoảng 0-10")
        

    while True:
        english_score = float(input("Nhập điểm Anh: "))
        if 0 <= english_score <= 10:
            new_student["english_score"] = english_score
            break
        else:
            print("Điểm phải nằm trong khoảng 0-10")

    student_list.append(new_student)
    print("Thêm học viên thành công.")


def find_student_by_id(student_list, student_id):
    for index, student in enumerate(student_list):
        if student["student_id"] == student_id:
            return index
    return None


def update_score(student_list):
    id_search = input("Nhập mã học viên cần cập nhật: ")
    find_index = find_student_by_id(student_list, id_search)
    if find_index is not None:
        student = student_list[find_index]
        print(f"Đã tìm thấy học viên: {student['name']}")

        while True:
            new_math_score = float(input("Nhập điểm Toán mới: "))
            if 0 <= new_math_score <= 10:
                student["math_score"] = new_math_score
                break
            else:
                print("Điểm phải nằm trong khoảng 0-10")

        while True:
            new_english_score = float(input("Nhập điểm Anh mới: "))
            if 0 <= new_english_score <= 10:
                student["english_score"] = new_english_score
                break
            else:
                print("Điểm phải nằm trong khoảng 0-10")

        print("Cập nhật điểm thành công.")
    else:
        print("Không tìm thấy học viên mang mã ", id_search)

def evaluate_students(student_list):
    for student in student_list:
        math = student['math_score']
        english = student['english_score']
        student['avg_score'] = (math + english) / 2

        if student['avg_score'] >= 8.0:
            student['evaluate'] = 'Giỏi'
        elif student['avg_score'] >= 6.5:
            student['evaluate'] = 'Khá'
        elif student['avg_score'] >= 5.0:
            student['evaluate'] = 'Trung bình'
        else:
            student['evaluate'] = 'Yếu'
        
        print(f"Mã: {student['student_id']} | Tên: {student['name']} | ĐTB: {student['avg_score']} | Xếp loại: {student['evaluate']}")



while True:
    print("""
    ===== HỆ THỐNG QUẢN LÝ ĐIỂM THI RIKKEI ACADEMY =====
    1. Hiển thị danh sách học viên
    2. Thêm học viên mới
    3. Cập nhật điểm thi theo mã học viên
    4. Đánh giá học lực của toàn bộ học viên
    5. Thoát chương trình
        """)
    
    choice = int(input("Chọn chức năng: "))

    match choice:
        case 1:
            display_students(students)

        case 2: 
            add_student(students)

        case 3:
            update_score(students)
        
        case 4:
            evaluate_students(students)
        case 5:
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break

        case _:
            print("Lựa chọn không hợp lệ")