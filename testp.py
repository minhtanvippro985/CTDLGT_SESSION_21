class Student:
    def __init__(self, code, full_name, class_name):
        self.code = code
        self.full_name = full_name
        self.class_name = class_name

    def get_name(self):
        return self.full_name.split()[-1].lower()

    def __str__(self):
        return f"{self.code} - {self.full_name} - {self.class_name}"


def binary_search(students, name):
    name = name.strip().lower()

    left = 0
    right = len(students) - 1

    index_left = None
    index_right = None

    while left <= right:
        mid = (left + right) // 2

        current_name = students[mid].get_name()

        if current_name == name:
            index_left = mid
            right = mid - 1

        elif current_name < name:
            left = mid + 1

        else:
            right = mid - 1

    if index_left is None:
        print("Không tìm thấy sinh viên")
        return

    left = index_left
    right = len(students) - 1

    while left <= right:
        mid = (left + right) // 2

        current_name = students[mid].get_name()

        if current_name == name:
            index_right = mid
            left = mid + 1

        elif current_name < name:
            left = mid + 1

        else:
            right = mid - 1

    print("===== DANH SÁCH SINH VIÊN TÌM THẤY =====")

    for i in range(index_left, index_right + 1):
        print(students[i])
    print(f"Số sinh viên tìm thấy: {index_right - index_left + 1}")


students = [
    Student("SV01", "Nguyễn Văn Cường", "CNTT1"),
    Student("SV02", "Nguyễn Tiến Cường", "CNTT2"),
    Student("SV03", "Ngô Văn Bình", "CNTT3"),
    Student("SV04", "Lê Thanh Bình", "CNTT1"),
    Student("SV07", "Phạm Duy Cường", "CNTT2")
]

students.sort(key=lambda student: student.get_name())

name = input("Nhập tên sinh viên cần tìm: ")

binary_search(students, name)