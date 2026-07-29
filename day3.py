print("Bài 1:")
# Dataset inventory & students:
inventory = [
    {"id": "SP1", "ten": "Tai nghe Sony", "gia": 1200000, "danh_muc": "Phụ kiện"},
    {"id": "SP2", "ten": "Chuột không dây", "gia": 450000, "danh_muc": "Phụ kiện"},
    {"id": "SP3", "ten": "Bàn phím Cơ", "gia": 950000, "danh_muc": "Phụ kiện"},
    {"id": "SP4", "ten": "Màn hình Dell 27 inch", "gia": 4500000, "danh_muc": "Thiết bị"},
    {"id": "SP5", "ten": "Sạc dự phòng 20000mAh", "gia": 350000, "danh_muc": "Phụ kiện"}
]

students = [
    {"name": "An", "gpa": 7.2},
    {"name": "Bình", "gpa": 9.5},
    {"name": "Cường", "gpa": 6.8},
    {"name": "Dũng", "gpa": 8.4}
]

def linear_search_filter(cart, target_category, max_price):
    result = []
    for item in cart:
        if item["danh_muc"] == target_category and item["gia"] <= max_price:
            result.append(item)
    return result

target_category = "Phụ kiện"
max_price = 1000000
filtered_items = linear_search_filter(inventory, target_category, max_price)

print("KẾT QUẢ LỌC SẢN PHẨM (LINEAR SEARCH MULTI-CRITERIA)")
print(f"Danh mục tìm kiếm: {target_category} | Giá tối đa: {max_price:,} VNĐ")
print(f"Tìm thấy {len(filtered_items)} sản phẩm phù hợp:")

for item in filtered_items:
    print(f"  -> [{item['id']}] {item['ten']} | Giá: {item['gia']:,} VNĐ")
    
print("Bài 2:")
def bubble_sort_students_desc(student_list):
    n = len(student_list)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if student_list[j]["gpa"] < student_list[j + 1]["gpa"]:
                student_list[j], student_list[j + 1] = student_list[j + 1], student_list[j]
                swapped = True
        if not swapped:
            break
    return student_list

students = []
num_students = int(input("Nhập số lượng sinh viên: "))

for k in range(num_students):
    print(f"\n--- Sinh viên {k + 1} ---")
    name = input("Nhập tên sinh viên: ").strip()
    gpa = float(input("Nhập điểm GPA: "))
    students.append({"name": name, "gpa": gpa})

sorted_students = bubble_sort_students_desc(students)

print("\nBẢNG XẾP HẠNG SINH VIÊN (BUBBLE SORT - GPA GIẢM DẦN)")
for rank, st in enumerate(sorted_students, start=1):
    print(f"Top {rank}: {st['name']} - {st['gpa']} điểm")
