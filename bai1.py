print('--- Phần mềm tính tổng quỹ lương ---')

# Cho biến tổng ra ngoài vòng for
total_budget = 0

for employee_number in range(1, 4):
    print(f'Đang xử lý sinh viên số: {employee_number}')
    salary = int(input('Nhập mức lương (VND): '))
    total_budget = total_budget + salary
print(f'Kết quả: Tổng ngân sách cần chuẩn bị là: {total_budget} VND')