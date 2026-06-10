def menu():
    print("="*60)
    print("=======Quản lý kho hàng=======\n" \
    "1. Xem danh sách sản phẩm\n" \
    "2. Nhập thêm hàng hóa mới\n" \
    "3. Cập nhập số lượng tồn kho theo ID\n" \
    "4. THoát chương trình")
    print("="*60)

def validate_input(promt: str, input_type: str = "str"):
    while True:
        user_input = input(promt)

        if not user_input:
            print("Dữ liệu không dc để trống")
            continue

        if input_type == "int":
            try:
                value = int(user_input)
                if value <= 0:
                    print("Số lượng phải lớn hơn 0, vui lòng nhập lai !")
                    continue

                return value
            except ValueError:
                print("chỉ dc nhập số, không nhập chữ và kí tự đặc biệt")
                continue
                
        return user_input

'''        if input_type == "words":
            try:
                value = str(user_input)
                if value.isalpha:
                    print("chữ không dc nhập vào số bên trong")
                    continue

                return value
            except ValueError:
                print("chỉ dc nhập số, không nhập chữ và kí tự đặc biệt")'''

def input_new_item(inventorys):
    while True:
        new_id = validate_input("Nhập vào id của mặt hàng mới: ")
        for item in inventorys:
            if (item.get("id").lower() == new_id.lower()):
                print("Id đã bị trùng vui lòng nhập lại !")
                break
        else:
            new_name = validate_input("Nhập vào tên của sản phẩm: ")
            new_quantity = validate_input("Nhập vào số lượng của sản phẩm", "int")
            new_inventory ={"id": new_id,"name":new_name,"quantity":new_quantity}
            inventorys.append(new_inventory)
            break


def show_inventory(inventorys):
    print("--- DANH SÁCH TỒN KHO ---")
    print(f"{'ID':<20}| {'TÊN HÀNG HÓA':<20}| {'SỐ LƯỢNG TỒN KHO'}")
    for item in inventorys:
        print(f"{item.get("id"):<20}| {item.get("name"):<20}| {item.get("quantity")}")

def update_quantity(inventorys):
    find_id = validate_input("Nhập vào id muốn tìm kiếm trong kho: ")
    for item in inventorys:
        if (item.get("id").lower() != find_id):
            print("Hàng hóa không tồn tại trong kho hàng, vui lòng nhập lại")
            break
    else:
        print(f"Tìm thấy hàng háng: {item.get("name")} Số lượng hiện tại: {item.get("quantity")}")
        update_quantity = validate_input("Nhập số lượng mới: ", "int")
        inventorys[item]['quantity'] = update_quantity

def main():
    inventorys = [
    {'id': 'G01', 'name': 'Gạo tẻ', 'quantity': 50},
    {'id': 'G02', 'name': 'Mì tôm', 'quantity': 120}
]

    while True:
        menu()

        choice = input("Nhập vào lựa chọn của bạn: ")

        match choice:
            case "1":
                show_inventory(inventorys)
            case "2":
                input_new_item(inventorys)
            case "3":
                update_quantity(inventorys)
            case "4":
                print("Thoát !")
                break
            case _:
                print("Dữ liệu không hợp lệ, vui lòng nhập lại")

main()