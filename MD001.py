class TutoringClass:
    def __init__(self, id, class_name, teacher_name, tuition_fee, student_count, operating_cost):
        self.id = id
        self.class_name = class_name
        self.teacher_name = teacher_name
        self.tuition_fee = tuition_fee
        self.student_count = student_count
        self.operating_cost = operating_cost
        self.total_revenue = 0
        self.revenue_type = ''

        self.calculate_revenue()
        self.classify_revenue()

    def calculate_revenue(self):
        self.total_revenue = self.tuition_fee * self.student_count - self.operating_cost

    def classify_revenue(self):
        if self.total_revenue < 0:
            self.revenue_type = 'Lỗ'
        elif self.total_revenue < 10000000:
            self.revenue_type = 'Thấp'
        elif self.total_revenue < 30000000:
            self.revenue_type = 'Ổn định'
        else:
            self.revenue_type = 'Tốt'


class TutoringClassManager:
    def __init__(self):
        self.classed = []

    def check_id(self, input_id):
        for index, c in enumerate(self.classed):
            if c.id == input_id:
                return index
        return -1

    def check_number(self, number):
        if number.isdigit():
            return int(number)
        return None

    def add_class(self):
        c_id = input("Nhập mã lớp học: ").strip().upper()
        if not c_id:
            print("Mã lớp học không được rỗng!")
            return

        if self.check_id(c_id) != -1:
            print("Mã lớp học đã tồn tại!")
            return

        c_name = input("Nhập tên lớp học: ").strip()
        if not c_name:
            print("Tên lớp học không được rỗng!")
            return

        c_teacher = input("Nhập tên giáo viên: ").strip().title()
        if not c_teacher:
            print("Tên giáo viên không được rỗng!")
            return

        c_tuition_fee = self.check_number(input("Nhập học phí mỗi học viên: "))
        if c_tuition_fee is None:
            print("Học phí không hợp lệ!")
            return

        c_total_student = self.check_number(input("Nhập số lượng học viên: "))
        if c_total_student is None or c_total_student > 100:
            print("Số lượng học viên phải từ 0 đến 100!")
            return

        c_cost = self.check_number(input("Nhập chi phí vận hành lớp: "))
        if c_cost is None:
            print("Chi phí vận hành không hợp lệ!")
            return

        new_class = TutoringClass(
            c_id,
            c_name,
            c_teacher,
            c_tuition_fee,
            c_total_student,
            c_cost
        )

        self.classed.append(new_class)
        print("Thông báo: Thêm lớp học thành công!")

    def show_all(self):
        if not self.classed:
            print("Danh sách lớp học hiện đang rỗng!")
            return

        print(
            f'{"MÃ LỚP":<10} | {"TÊN LỚP":<20} | {"GIÁO VIÊN":<25} | '
            f'{"HỌC PHÍ":<15} | {"HV":<5} | {"CHI PHÍ":<15} | '
            f'{"DOANH THU":<15} | {"XẾP LOẠI"}'
        )

        for c in self.classed:
            print(
                f'{c.id:<10} | {c.class_name:<20} | {c.teacher_name:<25} | '
                f'{c.tuition_fee:<15} | {c.student_count:<5} | '
                f'{c.operating_cost:<15} | {c.total_revenue:<15} | '
                f'{c.revenue_type}'
            )

    def update_class(self):
        c_id = input("Nhập mã lớp học cần cập nhật: ").strip().upper()

        index = self.check_id(c_id)
        if index == -1:
            print("Không tìm thấy lớp học!")
            return

        c_tuition_fee = self.check_number(input("Nhập học phí mới: "))
        if c_tuition_fee is None:
            print("Học phí không hợp lệ!")
            return

        c_total_student = self.check_number(input("Nhập số lượng học viên mới: "))
        if c_total_student is None or c_total_student > 100:
            print("Số lượng học viên phải từ 0 đến 100!")
            return

        c_cost = self.check_number(input("Nhập chi phí vận hành mới: "))
        if c_cost is None:
            print("Chi phí không hợp lệ!")
            return

        self.classed[index].tuition_fee = c_tuition_fee
        self.classed[index].student_count = c_total_student
        self.classed[index].operating_cost = c_cost

        self.classed[index].calculate_revenue()
        self.classed[index].classify_revenue()

        print("Thông báo: Cập nhật thành công!")

    def delete_class(self):
        c_id = input("Nhập mã lớp học cần xóa: ").strip().upper()

        index = self.check_id(c_id)
        if index == -1:
            print("Không tìm thấy lớp học!")
            return

        choice = input("Bạn có chắc muốn xóa? (Y/N): ").strip().upper()

        if choice == "Y":
            self.classed.pop(index)
            print("Đã xóa lớp học!")
        elif choice == "N":
            print("Hủy thao tác!")
        else:
            print("Lựa chọn không hợp lệ!")

    def search_class(self):
        keyword = input(
            "Nhập tên lớp học hoặc tên giáo viên cần tìm: "
        ).strip().lower()

        if not keyword:
            self.show_all()
            return

        found = False

        for c in self.classed:
            if keyword in c.class_name.lower() or keyword in c.teacher_name.lower():
                found = True
                print(
                    f'{c.id:<10} | {c.class_name:<20} | {c.teacher_name:<25} | '
                    f'{c.tuition_fee:<15} | {c.student_count:<5} | '
                    f'{c.operating_cost:<15} | {c.total_revenue:<15} | '
                    f'{c.revenue_type}'
                )

        if not found:
            print("Không tìm thấy lớp học phù hợp!")


def main():
    tutoring_class = TutoringClassManager()

    while True:
        choice = input("""
================ MENU ================
1. Hiển thị danh sách lớp học
2. Thêm lớp học mới
3. Cập nhật lớp học
4. Xóa lớp học
5. Tìm kiếm lớp học
6. Thoát
======================================
Nhập lựa chọn của bạn:
""")

        match choice:
            case '1':
                tutoring_class.show_all()
            case '2':
                tutoring_class.add_class()
            case '3':
                tutoring_class.update_class()
            case '4':
                tutoring_class.delete_class()
            case '5':
                tutoring_class.search_class()
            case '6':
                break
            case _:
                print("Lựa chọn không hợp lệ!")


if __name__ == '__main__':
    main()