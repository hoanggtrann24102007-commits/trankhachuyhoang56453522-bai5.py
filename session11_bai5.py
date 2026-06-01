product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5,
        "returned": 1,
        "discount": 0
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3,
        "returned": 0,
        "discount": 10
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7,
        "returned": 1,
        "discount": 15
    }
]


def normalize_product_id(product_id):
    return product_id.strip().upper()


def find_product(product_id):
    for product in product_list:
        if product["product_id"] == product_id:
            return product
    return None


def input_positive_integer(message):
    try:
        value = int(input(message))
        if value <= 0:
            return None
        return value
    except ValueError:
        return None


def show_products():
    if not product_list:
        print("Danh sách sản phẩm hiện đang trống.")
        return

    print("\nDanh sách sản phẩm hiện tại:")

    for index, product in enumerate(product_list, start=1):
        if product["quantity"] == 0:
            status = "Hết hàng"
        elif product["quantity"] <= 5:
            status = "Sắp hết hàng"
        else:
            status = "Còn hàng"

        print(
            f"{index}. Mã SP: {product['product_id']} | "
            f"Tên: {product['product_name']} | "
            f"Giá: {product['price']} | "
            f"Tồn kho: {product['quantity']} | "
            f"Đã bán: {product['sold']} | "
            f"Đổi trả: {product['returned']} | "
            f"Giảm giá: {product['discount']}% | "
            f"Trạng thái: {status}"
        )


def sell_product():
    product_id = normalize_product_id(
        input("Nhập mã sản phẩm khách muốn mua: ")
    )

    product = find_product(product_id)

    if product is None:
        print("Không tìm thấy sản phẩm cần bán")
        return

    quantity_buy = input_positive_integer(
        "Nhập số lượng khách mua: "
    )

    if quantity_buy is None:
        print("Số lượng mua không hợp lệ")
        return

    if quantity_buy > product["quantity"]:
        print("Số lượng trong kho không đủ để bán")
        return

    discounted_price = (
        product["price"] *
        (100 - product["discount"]) / 100
    )

    total_money = discounted_price * quantity_buy

    product["quantity"] -= quantity_buy
    product["sold"] += quantity_buy

    print(f"Tổng tiền khách cần thanh toán: {int(total_money)}")


def return_product():
    product_id = normalize_product_id(
        input("Nhập mã sản phẩm khách muốn đổi/trả: ")
    )

    product = find_product(product_id)

    if product is None:
        print("Không tìm thấy sản phẩm cần đổi trả")
        return

    quantity_return = input_positive_integer(
        "Nhập số lượng đổi/trả: "
    )

    if quantity_return is None:
        print("Số lượng đổi/trả không hợp lệ")
        return

    if quantity_return > product["sold"]:
        print("Số lượng đổi/trả không được vượt quá số lượng đã bán")
        return

    discounted_price = (
        product["price"] *
        (100 - product["discount"]) / 100
    )

    refund_money = discounted_price * quantity_return

    product["sold"] -= quantity_return
    product["quantity"] += quantity_return
    product["returned"] += quantity_return

    print(f"Số tiền hoàn lại cho khách: {int(refund_money)}")


def apply_discount():
    product_id = normalize_product_id(
        input("Nhập mã sản phẩm cần áp dụng giảm giá: ")
    )

    product = find_product(product_id)

    if product is None:
        print("Không tìm thấy sản phẩm")
        return

    try:
        discount = int(
            input("Nhập phần trăm giảm giá: ")
        )

        if discount < 0 or discount > 70:
            print("Phần trăm giảm giá không hợp lệ")
            return

    except ValueError:
        print("Phần trăm giảm giá không hợp lệ")
        return

    product["discount"] = discount

    print("Cập nhật giảm giá thành công")


def import_product():
    product_id = normalize_product_id(
        input("Nhập mã sản phẩm cần nhập thêm: ")
    )

    product = find_product(product_id)

    if product is None:
        print("Không tìm thấy sản phẩm cần nhập kho")
        return

    quantity_import = input_positive_integer(
        "Nhập số lượng nhập thêm: "
    )

    if quantity_import is None:
        print("Số lượng nhập kho không hợp lệ")
        return

    product["quantity"] += quantity_import

    print("Nhập kho thành công")


while True:
    print("\n===== HỆ THỐNG QUẢN LÝ GIAO DỊCH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Xử lý đổi trả sản phẩm")
    print("4. Áp dụng giảm giá cho sản phẩm")
    print("5. Nhập thêm hàng vào kho cửa hàng")
    print("6. Thoát chương trình")

    choice = input("Nhập lựa chọn: ").strip()

    if choice == "1":
        show_products()

    elif choice == "2":
        sell_product()

    elif choice == "3":
        return_product()

    elif choice == "4":
        apply_discount()

    elif choice == "5":
        import_product()

    elif choice == "6":
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")