student_records = [
    {
        "student_id": "RA01",
        "name": "Nguyễn Văn Code",
        "current_points": 1500,
        "spent_points": 500,
        "refunded_points": 0,
        "multiplier": 1.0
    },
    {
        "student_id": "RA02",
        "name": "Trần Thị Bug",
        "current_points": 800,
        "spent_points": 1200,
        "refunded_points": 100,
        "multiplier": 1.5
    },
    {
        "student_id": "RA03",
        "name": "Lê Văn Fix",
        "current_points": 300,
        "spent_points": 0,
        "refunded_points": 0,
        "multiplier": 2.0
    }
]


# Tìm học viên theo mã
def find_student(records, student_id):
    for i in range(len(records)):
        if records[i]["student_id"] == student_id:
            return i
    return -1


# Hiển thị sao kê
def display_statements(records):
    print("\n--- SAO KÊ ĐIỂM SỐ ---")

    for i in range(len(records)):
        student = records[i]

        if student["current_points"] < 500:
            status = "Cần tích lũy thêm"
        elif student["current_points"] <= 1500:
            status = "Thành viên tiềm năng"
        else:
            status = "Thành viên ưu tú"

        print(
            f"{i + 1}. Mã: {student['student_id']} | "
            f"Tên: {student['name']} | "
            f"Hiện có: {student['current_points']} | "
            f"Đã tiêu: {student['spent_points']} | "
            f"Hoàn trả: {student['refunded_points']} | "
            f"Hệ số: x{student['multiplier']} | "
            f"Trạng thái: {status}"
        )

    print("----------------------")


# Đổi quà
def redeem_rewards(records):
    student_id = input("Nhập mã học viên: ").strip().upper()

    index = find_student(records, student_id)

    if index == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return

    try:
        points = int(input("Nhập số điểm cần tiêu: "))

        if points <= 0:
            print("Điểm phải là số nguyên dương!")
            return

        if points > records[index]["current_points"]:
            print("Số dư điểm không đủ để thực hiện giao dịch!")
            return

        records[index]["current_points"] -= points
        records[index]["spent_points"] += points

        print(
            f"Giao dịch thành công! "
            f"'{records[index]['name']}' đã tiêu {points} điểm."
        )
        print(
            f"Số dư còn lại: {records[index]['current_points']} điểm."
        )

    except ValueError:
        print("Điểm phải là số nguyên dương!")


# Phúc khảo
def appeal_score(records):
    student_id = input("Nhập mã học viên: ").strip().upper()

    index = find_student(records, student_id)

    if index == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return

    try:
        refund = int(input("Nhập số điểm hoàn lại: "))

        if refund <= 0:
            print("Điểm phải là số nguyên dương!")
            return

        if refund > records[index]["spent_points"]:
            print("Không thể hoàn số điểm lớn hơn tổng điểm đã tiêu!")
            return

        records[index]["current_points"] += refund
        records[index]["spent_points"] -= refund
        records[index]["refunded_points"] += refund

        print(
            f"Hoàn điểm thành công! "
            f"'{records[index]['name']}' được cộng lại {refund} điểm."
        )

    except ValueError:
        print("Điểm phải là số nguyên dương!")


# Kích hoạt hệ số
def activate_multiplier(records):
    student_id = input("Nhập mã học viên: ").strip().upper()

    index = find_student(records, student_id)

    if index == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return

    try:
        multiplier = float(
            input("Nhập hệ số nhân mới (1.0 - 3.0): ")
        )

        if multiplier < 1.0 or multiplier > 3.0:
            print(
                "Hệ số nhân không hợp lệ. "
                "Chỉ chấp nhận số từ 1.0 đến 3.0"
            )
            return

        records[index]["multiplier"] = multiplier

        print(
            f"Đã kích hoạt hệ số x{multiplier} "
            f"cho học viên '{records[index]['name']}'."
        )

    except ValueError:
        print(
            "Hệ số nhân không hợp lệ. "
            "Chỉ chấp nhận số từ 1.0 đến 3.0"
        )


# Chấm bài
def grade_assignment(records):
    student_id = input(
        "Nhập mã học viên vừa nộp bài: "
    ).strip().upper()

    index = find_student(records, student_id)

    if index == -1:
        print("Không tìm thấy hồ sơ học viên!")
        return

    try:
        base_points = int(
            input("Nhập số điểm gốc đạt được: ")
        )

        if base_points <= 0:
            print("Điểm phải là số nguyên dương!")
            return

        multiplier = records[index]["multiplier"]

        real_points = int(base_points * multiplier)

        records[index]["current_points"] += real_points

        print(
            f"Hệ số hiện tại của "
            f"'{records[index]['name']}' là x{multiplier}."
        )

        print(
            f"Điểm thực nhận: {real_points}"
        )

        print(
            f"Đã cộng {real_points} điểm vào tài khoản!"
        )

    except ValueError:
        print("Điểm phải là số nguyên dương!")


# Menu chính
while True:
    print("\n===== HỆ THỐNG NGÂN HÀNG ĐIỂM SỐ =====")
    print("1. Hiển thị sao kê điểm số")
    print("2. Đổi điểm lấy phần thưởng")
    print("3. Phúc khảo bài thi")
    print("4. Kích hoạt hệ số nhân điểm")
    print("5. Chấm bài")
    print("6. Thoát chương trình")

    choice = input("Chọn chức năng (1-6): ")

    match choice:
        case "1":
            display_statements(student_records)

        case "2":
            redeem_rewards(student_records)

        case "3":
            appeal_score(student_records)

        case "4":
            activate_multiplier(student_records)

        case "5":
            grade_assignment(student_records)

        case "6":
            print("Cảm ơn bạn đã sử dụng hệ thống!")
            break

        case _:
            print("Lựa chọn không hợp lệ!")