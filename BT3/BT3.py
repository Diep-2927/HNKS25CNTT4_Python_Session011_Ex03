product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

while True:
    print('''
===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY ===
1. Hiển thị danh sách sản phẩm
2. Thêm sản phẩm mới
3. Cập nhật thông tin sản phẩm
4. Xóa sản phẩm theo mã
5. Thoát chương trình
''')
    
    choice = input('Nhập vào lựa chọn của bạn từ 1 đến 5: ').strip()

    if choice == '1':
        if product_list  == []:
            print('Danh sách sản phẩm hiện đang trống.')
        else:
            print('Danh sách sản phẩm hiện tại:')
            for index, product in enumerate(product_list, start = 1):
                print(f"{index}. Mã SP: {product['product_id']:<7} | Tên: {product['product_name']:<16} | Giá: {product['price']:<8} | Số lượng: {product['quantity']}")
    
    elif choice == '2':
        id = input('Nhập mã sản phẩm: ').strip().upper()
        if not id:
            print('Mã sản phẩm không được để trống!')
            continue

        check = False
        for product in product_list:
            if product['product_id'] == id:
                check = True
                break
        if check:
            print('Mã sản phẩm bị trùng')
            continue

        name = input('Nhập tên sản phẩm: ').strip()
        money = input('Nhập giá sản phẩm: ').strip()
        quanti = input('Nhập số lượng sản phẩm: ').strip()
        if not (money.isdigit() and quanti.isdigit()):
            print('Giá/Số lượng không hợp lệ')
            continue

        money = int(money)
        quanti = int(quanti)

        if money <= 0 or quanti <= 0:
            print("Giá/Số lượng phải lớn hơn 0")
            continue

        new_product = {
            "product_id": id,
            "product_name": name,
            "price": money,
            "quantity": quanti
        }
        product_list.append(new_product)
        print('Thêm sản phẩm thành công')

    elif choice == '3':
        id_inp = input('Nhập mã sản phẩm cần cập nhật: ').strip().upper()
        found = None
        for product in product_list:
            if product['product_id'] == id_inp:
                found = product
                break
        
        if not found:
            print('Không tìm thấy mã sản phẩm cần cập nhật!')
        else:
            new_name = input("Nhập tên sản phẩm mới: ").strip()
            new_price = input("Nhập giá sản phẩm mới: ").strip()
            new_quantity = input("Nhập số lượng tồn kho mới: ").strip()

            if not (new_price.isdigit() and new_quantity.isdigit()):
                print("Giá/Số lượng không hợp lệ")
                continue

            new_price = int(new_price)
            new_quantity = int(new_quantity)

            if new_price <= 0 or new_quantity <= 0:
                print("Giá/Số lượng phải lớn hơn 0")
                continue

            found['product_name'] = new_name
            found["price"] = new_price
            found["quantity"] = new_quantity
            print("Cập nhật sản phẩm thành công")

    elif choice == '4':
        id_del = input('Nhập mã sản phẩm cần xóa: ').strip().upper()
        
        search_index = -1
        for index, product in enumerate(product_list):
            if product['product_id'] == id_del:
                search_index = index
                break
        
        if search_index == -1:
            print("Không tìm thấy mã sản phẩm cần xoá!")
        else:
            product_list.pop(search_index)
            print("Xóa sản phẩm thành công")

    elif choice == '5':
        print('Thoát chương trình.')
        break
    
    else:
        print('Lựa chọn không hợp lệ, vui lòng nhập lại (1->5)!')