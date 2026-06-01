cart_items = [
         {
         	"id": "P001", 
         	"name": "Dien thoai iPhone 15",
         	"number": 1,
         	"price": 25000000
         },
         {
         	"id": "P002",
         	"name": "Op lung Silicon", 
         	"number": 2, 
         	"price": 150000
         }
]

while True:
    print("""
    =========================================
           SHOPEE CART MANAGEMENT SYSTEM
    =========================================
    1. Xem chi tiêt giỏ hàng & Tính tổng tiên
    2. Thêm sản phẩm mới / Cộng dôn sô lượng
    3. Cập nhật sô lượng của một sản phẩm
    4. Xóa sản phẩm khỏi giỏ hàng
    5. Thoát chương trình
    =========================================
    Mời bạn chọn chức năng (1-5):
    """)
    choice = input("Mời bạn nhập chức năng: ")
    match choice:
        case "1":
            if len(cart_items) == 0:
                print("Không tồn tại danh sách")
                continue
            else:
                print("--- CHI TIẾT GIỎ NĂNG ---")
                total_product = 0
                total_quantity = 0
                for index, value in enumerate(cart_items, start=1):
                    total_price = (value["number"] * value["price"])
                    print(f"STT: {index} | Mã SP: {value["id"]} | Tên sản phẩm: {value["name"]} | SL: {value["number"]} | Đơn giá:{value["price"]:,}đ | Thành tiền: {total_price:,}đ")
                    total_product += total_price
                    total_quantity += value["number"]
                print(f"Tổng số lượng sản phẩm trong giỏ: {total_quantity}")
                print(f"TỔNG TIỀN THANH TOÁN: {total_product:,}đ")
        case "2":
            product_id = input("Nhập mã sản phẩm: ").strip().upper()
            while True:
                try: 
                    quantity = int(input("Nhập số lượng muốn thêm: "))
                    if quantity <=0:
                        print("Số lượng phải lớn hơn 0")
                        continue
                except:
                    print("Nhập sai định dạng")
                    continue
                break
            flag = False
            for index, value in enumerate(cart_items):
                if product_id == value["id"]:
                    value["number"] += quantity
                    flag = True
                    break
            if not flag:
                print("Mã sản phẩm không tồn tại")
                name = input("Mời bạn nhập tên: ").strip()
                while True:
                    try: 
                        price = int(input("Mời bạn nhập đơn giá: "))
                        if price < 0:
                            print("Đơn giá phải lớn hơn 0")
                            continue
                    except:
                        print("Nhập sai định dạng")
                        continue
                    break
                new_product = { "id": product_id,
         	                    "name": name, 
         	                    "number": quantity, 
         	                    "price": price}
                cart_items.append(new_product)
                print("Sản phẩm mới được thêm thành công")
        case "3":
            product_id = input("Nhập mã sản phẩm muốn thay đổi số lượng: ").strip().upper()
            while True:
                try: 
                    quantity = int(input("Nhập số lượng muốn thay đổi: "))
                    if quantity <=0:
                        print("Số lượng không được âm")
                        continue
                except:
                    print("Nhập sai định dạng")
                    continue
                break
            flag = False
            for index, value in enumerate(cart_items):
                if product_id == value["id"]:
                    value["number"] = quantity
                    flag = True
                    print("Cập nhật thành công số lượng sản phẩm")
                    break
            if not flag:
                print("Không tìm thấy mã sản phẩm")
        case "4":
            product_id = input("Nhập mã sản phẩm muốn xóa: ").strip().upper()
            flag = False
            for index, value in enumerate(cart_items):
                if product_id == value["id"]:
                    save_delete = cart_items.pop(index)
                    flag = True
                    print(f"Xóa sản phẩm {save_delete["name"]} thành công")
                    break
            if not flag:
                print("Không tìm thấy mã sản phẩm")
        case "5":
            print("Thoát chương trình")
            break
        case _:
            print("Mời bạn nhập lại, chức năng phải (1-5)")
            