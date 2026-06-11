inventory = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]

def show_inventory(inventory):
        print("--- DANH SÁCH HÀNG TỒN KHO ---")
        print(f'{"ID":<5} | {"Tên hàng hóa":<14} | {"Số lượng tồn kho"}')
        print("-"*44)
        for i in inventory:
            if inventory == "":
                print("Kho hàng hiện đang trống!")
            else:
                print(f'{i["id"]:<5} | {i["name"]:<14} | {i["quantity"]}')
        print("-"*44)

def add_item(inventory):
    print("--- NHẬP HÀNG HÓA MỚI ---")
    id = input("Nhập ID mới: ")
    if id == "":
        print("Mã hàng hóa không được để trống!")
        id = input("Nhập lại: ")
    name = input("Nhập tên hàng hóa mới: ")
    quantity = int(input("Nhập số lượng hàng hóa: "))
    if quantity <= 0:
        print("Số lượng phải lớn hơn 0!")
        quantity = int(input("Nhập lại: "))
    inventory.append(
        {
            'id': id,
            'name': name,
            'quantity': quantity
        }
    )
    print("Thêm hàng hóa vào kho thành công!")
def update_quantity(inventory):
    print("--- CẬP NHẬT SỐ LƯỢNG TỒN KHO ---")
    id = input("Nhập mã hàng hóa cần sửa: ")
    for i in inventory:
        if id == i["id"]:
            print(f'Tìm thấy hàng hóa: {i["name"]} (Số lượng hiện tại: {i["quantity"]})')
            quantity = int(input("Nhập số lượng mới: "))
while True:
    choice = input('''
========================================
    QUẢN LÝ KHO HÀNG - GROCERY STORE
========================================
1. Xem danh sách hàng tồn kho
2 Nhập thêm hàng hóa mới
3. Cập nhật số lượng tồn kho theo ID
4. Thoát chương trình
========================================
Nhập lựa chọn: ''')
    match choice:
        case '1':
            show_inventory(inventory)
        case '2':
            add_item(inventory)
        case '3':
            update_quantity(inventory)
        case '4':
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ")