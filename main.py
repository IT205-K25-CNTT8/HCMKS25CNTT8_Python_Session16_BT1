inventory_stock = 100
total_revenue = 0.0

def add_stock(amount):
    global inventory_stock
    inventory_stock += amount
    print(f"Đã nhập thành công {amount} sản phẩm.")
    print(f"Tồn kho hiện tại: {inventory_stock}")

def process_sale(quantity):
    global inventory_stock
    if quantity > inventory_stock:
        print(f"Lỗi: Không đủ hàng trong kho. Tồn kho hiện tại chỉ còn {inventory_stock}.")
        return False
    return True

def calculate_final_price(quantity, price):
    """
    Tính tổng tiền cuối cùng của hóa đơn.

    Parameters:
    quantity (int): số lượng sản phẩm
    price (float): đơn giá

    Returns:
    float: tổng tiền sau giảm giá và VAT
    """
    subtotal = quantity * price
    discount = 0
    if subtotal >= 1000:
        discount = subtotal * 0.10
    after_discount = subtotal - discount
    vat = after_discount * 0.08
    final_total = after_discount + vat

    print("-> Hóa đơn chi tiết:")
    print(f"Số lượng: {quantity} | Đơn giá: ${price}")
    print(f"Tạm tính: ${subtotal}")
    print(f"Giảm giá (10%): ${discount}")
    print(f"Thuế VAT (8%): ${vat}")
    print(f"Tổng thanh toán: ${final_total}")

    return final_total

def print_report():
    """
    Hiển thị báo cáo tổng quan:
    - Tồn kho hiện tại
    - Tổng doanh thu
    """
    print("--- BÁO CÁO KINH DOANH ---")
    print(f"Tồn kho hiện tại: {inventory_stock} sản phẩm")
    print(f"Tổng doanh thu: ${total_revenue}")

def main():
    global inventory_stock, total_revenue

    while True:
        print("\n========== TECHSTORE MANAGEMENT SYSTEM ==========")
        print("1. Nhập thêm hàng vào kho")
        print("2. Bán hàng")
        print("3. Xem báo cáo tổng quan")
        print("4. Thoát chương trình")
        print("=================================================")

        choice = input("Chọn chức năng (1-4): ")

        if choice == "1":
            print("--- NHẬP HÀNG ---")
            amount = input("Nhập số lượng sản phẩm muốn thêm: ")

            if not amount.isdigit() or int(amount) <= 0:
                print("Dữ liệu nhập vào phải lớn hơn 0.")
                continue

            add_stock(int(amount))

        elif choice == "2":
            print("--- BÁN HÀNG ---")

            quantity = input("Nhập số lượng mua: ")
            price = input("Nhập đơn giá ($): ")

            if (not quantity.isdigit() or int(quantity) <= 0 or
                not price.isdigit() or float(price) <= 0):
                print("Dữ liệu nhập vào phải lớn hơn 0.")
                continue

            quantity = int(quantity)
            price = float(price)

            if not process_sale(quantity):
                continue

            final_total = calculate_final_price(quantity, price)

            inventory_stock -= quantity
            total_revenue += final_total

            print("Đã bán thành công!")

        elif choice == "3":
            print_report()

        elif choice == "4":
            print("Thoát chương trình...")
            break

        else:
            print("Lựa chọn không hợp lệ!")

main()