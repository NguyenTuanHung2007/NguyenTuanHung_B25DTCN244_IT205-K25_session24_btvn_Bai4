class MenuItem:
    service_charge = 0.0

    def __init__(self, item_id, item_name, base_price):
        self.item_id = item_id
        self.item_name = item_name.title()
        self.__base_price = base_price    # Private attribute
        self.__is_available = True         # Private attribute


    @property
    def base_price(self):
        return self.__base_price

    @base_price.setter
    def base_price(self, new_price):
        """Setter kiểm tra tính hợp lệ của giá tiền (Bẫy 2)"""
        if new_price > 0:
            self.__base_price = new_price
        else:
            print("Giá đồ uống phải lớn hơn 0")
            print("Giá cũ được giữ nguyên")

    @property
    def is_available(self):
        return self.__is_available

    def calculate_final_price(self):
        """Tính giá niêm yết dựa trên phụ phí dịch vụ hệ thống"""
        return self.__base_price * (1 + MenuItem.service_charge)

    def toggle_availability(self):
        """Đảo ngược trạng thái bán (Bẫy 1)"""
        self.__is_available = not self.__is_available
        status_text = "ĐANG BÁN" if self.__is_available else "HẾT HÀNG"
        return status_text
    
    @staticmethod
    def is_valid_item_id(item_code):
        if len(item_code) == 4 and item_code[:2].isupper() and item_code[2:].isdigit():
            return True
        return False

    @classmethod
    def update_service_charge(cls, new_rate):
        """Cập nhật phụ phí dịch vụ cho toàn bộ các đối tượng"""
        cls.service_charge = new_rate

def find_item_by_id(db, item_id):
    """Tìm đối tượng trong danh sách theo mã"""
    return next((item for item in db if item.item_id == item_id.upper()), None)

def show_menu(db):
    print("\n--- THỰC ĐƠN RIKKEI COFFEE ---")
    if not db:
        print("Thực đơn hiện đang trống")
        return
    for i, item in enumerate(db, 1):
        price = item.calculate_final_price()
        status = "Đang bán" if item.is_available else "Hết hàng"
        print(f"{i}. Mã: {item.item_id} | Tên: {item.item_name:<20} | Trạng thái: {status:<10} | Giá niêm yết: {price:,.0f} VNĐ")

def add_new_item(db):
    print("\n--- THÊM MÓN MỚI VÀO MENU ---")
    item_id = input("Nhập mã món (Ví dụ: CF03): ").strip().upper()
    
    if not MenuItem.is_valid_item_id(item_id):
        print("Mã món không hợp lệ")
        print("Mã món phải gồm 2 chữ cái in hoa và 2 chữ số. Ví dụ: CF01")
        return

    if find_item_by_id(db, item_id):
        print("Mã món này đã tồn tại trong thực đơn")
        return

    name = input("Nhập tên món: ")
    try:
        price = float(input("Nhập giá gốc: "))
        if price <= 0:
            print("Giá gốc phải là số dương")
            return
        
        new_item = MenuItem(item_id, name, price)
        db.append(new_item)
        print("Thêm món mới thành công")
    except ValueError:
        print("Giá tiền phải là định dạng số")

def update_item_status(db):
    print("\n--- CẬP NHẬT TRẠNG THÁI MÓN ---")
    item_id = input("Nhập mã món cần cập nhật: ")
    item = find_item_by_id(db, item_id)
    if item:
        new_status = item.toggle_availability()
        print(f"Đã cập nhật {item.item_name} thành {new_status}")
    else:
        print("Không tìm thấy mã món yêu cầu")

def adjust_item_price(db):
    print("\n--- ĐIỀU CHỈNH GIÁ GỐC CỦA MÓN ---")
    item_id = input("Nhập mã món cần đổi giá: ")
    item = find_item_by_id(db, item_id)
    if item:
        try:
            new_price = float(input("Nhập giá tiền mới: "))
            # Gán qua setter để kiểm tra logic
            item.base_price = new_price
            if new_price > 0:
                print("Cập nhật giá gốc thành công")
        except ValueError:
            print("Giá tiền phải là định dạng số")
    else:
        print("Không tìm thấy mã món yêu cầu")

def update_global_service():
    print("\n--- CẬP NHẬT PHỤ PHÍ DỊCH VỤ TOÀN HỆ THỐNG ---")
    print(f"Phụ phí hiện tại: {MenuItem.service_charge * 100}%")
    try:
        rate = float(input("Nhập phụ phí mới (Ví dụ 0.1 tương ứng 10%): "))
        MenuItem.update_service_charge(rate)
        print("Cập nhật phụ phí dịch vụ thành công")
    except ValueError:
        print("Giá trị nhập vào không hợp lệ")


def main():
    menu_db = [
        MenuItem("CF01", "Cà Phê Đen", 30000),
        MenuItem("CF02", "Bạc Xỉu", 45000),
        MenuItem("TE01", "Trà Đào Cam Sả", 50000)
    ]

    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ THỰC ĐƠN RIKKEI COFFEE =====")
        print("1. Xem thực đơn & Giá niêm yết")
        print("2. Thêm món mới vào menu")
        print("3. Cập nhật trạng thái (Hết hàng/Còn hàng)")
        print("4. Điều chỉnh giá gốc của món")
        print("5. Cập nhật phụ phí dịch vụ toàn hệ thống")
        print("6. Thoát chương trình")
        print("======================================================")
        
        choice = input("Chọn chức năng (1-6): ")

        if choice == '1':
            show_menu(menu_db)
        elif choice == '2':
            add_new_item(menu_db)
        elif choice == '3':
            update_item_status(menu_db)
        elif choice == '4':
            adjust_item_price(menu_db)
        elif choice == '5':
            update_global_service()
        elif choice == '6':
            print("Cảm ơn bạn đã sử dụng hệ thống Rikkei Coffee")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập từ 1 đến 6")

if __name__ == "__main__":
    main()