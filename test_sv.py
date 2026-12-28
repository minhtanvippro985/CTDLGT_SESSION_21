class Student:
    def __init__(self, code, full_name, class_name):
        self.code = code
        self.full_name = full_name
        self.class_name = class_name

    def get_name(self):
        return self.full_name.split()[-1].casefold()

    def __str__(self):
        return f"{self.code} - {self.full_name} - {self.class_name}"

def find_left(students, name, left, right):

    if left > right:
        return None

    mid = (left + right) // 2
    current_name = students[mid].get_name()

    if current_name == name:
        if mid == 0 or students[mid - 1].get_name() != name:
            return mid

        return find_left(students, name, left, mid - 1)

    elif current_name < name:
        return find_left(students, name, mid + 1, right)

    else:
        return find_left(students, name, left, mid - 1)

def find_right(students, name, left, right):

    if left > right:
        return None

    mid = (left + right) // 2
    current_name = students[mid].get_name()

    if current_name == name:
        if mid == len(students) - 1 or students[mid + 1].get_name() != name:
            return mid

        return find_right(students, name, mid + 1, right)

    elif current_name < name:
        return find_right(students, name, mid + 1, right)

    else:
        return find_right(students, name, left, mid - 1)


def binary_search(students, name):
    name = name.strip().casefold()

    left = 0
    right = len(students) - 1

    index_left = find_left(students, name, left, right)

    if index_left is None:
        print("Không tìm thấy sinh viên")
        return

    index_right = find_right(students, name, index_left, right)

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