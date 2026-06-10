def menu():
    print("="*60)
    print("========Menu======")
    print("1. Hiển thị danh sách \n" +
          "2. Khai báo chuyến xe mới \n" +
          "3. Cập nhật đặt vé\n" +
          "4. Hủy chuyến xe khỏi lịch trình\n" +
          "5. Tìm kiếm chuyến xe\n" +
          "6. Thống kê trạng thái xe\n" +
          "0. Thoát chương trình\n"  # Đổi thành số 0 hoặc số 7 tùy bạn, ở đây để 0 cho phổ biến
          )
    print("="*60)

def status(none_sit, total):
    """Hàm phân loại trạng thái tự động dựa trên số ghế trống và tổng số ghế"""
    if none_sit == 0:
        return "Hết vé"
    
    ratio = none_sit / total
    if ratio < 0.15:
        return "Hút khách"
    elif ratio <= 0.80:
        return "Bình thường"
    else:
        return "Ế khách"

def show_buses(bus_list):
    if not bus_list:
        print("(!) Danh sách chuyến xe hiện đang trống.")
        return
    print("\n" + "="*95)
    print(f"{'ID':<10} | {'Tuyến đường':<20} | {'Giá vé':<10} | {'Ghế trống':<10} | {'Tổng ghế':<10} | {'Doanh thu':<12} | {'Trạng thái'}")
    print("-" * 95)
    for bus in bus_list:
        print(f"{bus['id']:<10} | {bus['route']:<20} | {bus['cost']:<10} | {bus['none_sit']:<10} | {bus['total']:<10} | {bus['revenue']:<12} | {bus['status']}")
    print("=" * 95)

def add_bus(bus_list):
    print("\n--- KHAI BÁO CHUYẾN XE MỚI ---")
    while True:
        id_bus = input("nhập vào id chuyến xe: ").strip()
        if id_bus == "":
            print("id không đc để trống ")
            continue
        
        for bus in bus_list:
            if bus.get("id").lower() == id_bus.lower():
                print("đã tồn tại")
                break
        else:
            break
            
    while True:
        route = input("nhập tuyến đường của bạn: ").strip()
        if not route:
            print("tuyến đường không được để trống")
            continue
        break
        
    while True:
        cost_ticket = input("nhập số tiền sản phẩm: ").strip()
        if not cost_ticket:
            print("không được để trống")
            continue
        if cost_ticket.isdigit() and int(cost_ticket) > 0:
            cost = int(cost_ticket)
            break
        print("giá vé phải là số nguyên và lớn hơn 0")
        
    while True:
        total_sit = input("nhập tổng số ghế: ").strip()
        if not total_sit:
            print("số ghế không đc trống")
            continue
        if total_sit.isdigit() and int(total_sit) > 0:
            total = int(total_sit)
            break
        print("số ghế phải là số dương và không được là chữ cái ")
        
    none_sit = total
    revenue = 0
    current_status = status(none_sit, total)
    
    new_bus = {
        "id": id_bus,
        "route": route,
        "cost": cost,
        "none_sit": none_sit,
        "total": total,
        "revenue": revenue,
        "status": current_status
    }
    bus_list.append(new_bus)
    print(f"(v) Thêm thành công chuyến xe {id_bus}!")

def update_ticket(bus_list):
    if not bus_list:
        print("(!) Danh sách trống, không thể đặt vé.")
        return
        
    print("\n--- CẬP NHẬT ĐẶT VÉ ---")
    id_bus = input("Nhập ID chuyến xe muốn đặt vé: ").strip()
    
    # Áp dụng cấu trúc for...else để tìm kiếm chuyến xe
    for bus in bus_list:
        if bus["id"].lower() == id_bus.lower():
            if bus["none_sit"] == 0:
                print("(!) Chuyến xe này đã hết vé bán!")
                break
                
            while True:
                ticket_buy_str = input(f"Nhập số lượng vé cần đặt (Còn trống {bus['none_sit']} ghế): ").strip()
                if ticket_buy_str.isdigit() and int(ticket_buy_str) > 0:
                    ticket_buy = int(ticket_buy_str)
                    if ticket_buy <= bus["none_sit"]:
                        # Cập nhật số ghế trống, doanh thu và trạng thái mới
                        bus["none_sit"] -= ticket_buy
                        sold_seats = bus["total"] - bus["none_sit"]
                        bus["revenue"] = bus["cost"] * sold_seats
                        bus["status"] = status(bus["none_sit"], bus["total"])
                        print("(v) Đặt vé thành công!")
                        break
                    else:
                        print("(!) Số ghế đặt vượt quá số ghế còn trống!")
                else:
                    print("(!) Số lượng vé phải là số nguyên dương!")
            break
    else:
        print("(!) Không tìm thấy ID chuyến xe này trong hệ thống!")

def remove_bus(bus_list):
    if not bus_list:
        print("(!) Danh sách trống.")
        return
        
    print("\n--- HỦY CHUYẾN XE KHỎI LỊCH TRÌNH ---")
    id_bus = input("Nhập ID chuyến xe cần hủy: ").strip()

    for i in range(len(bus_list)):
        if bus_list[i]["id"].lower() == id_bus.lower():
            confirm = input(f"Bạn chắc chắn muốn xóa chuyến xe {id_bus}? (Y/N): ").strip().upper()
            if confirm == "Y":
                del bus_list[i]
                print("(v) Đã xóa chuyến xe thành công!")
            else:
                print("(!) Đã hủy thao tác xóa.")
            break
    else:
        print("(!) Không tìm thấy ID chuyến xe cần xóa!")

def search_bus(bus_list):
    if not bus_list:
        print("(!) Danh sách trống.")
        return
        
    print("\n--- TÌM KIẾM CHUYẾN XE ---")
    keyword = input("Nhập ID hoặc Tuyến đường cần tìm: ").strip().lower()
    
    results = []
    for bus in bus_list:
        if bus["id"].lower() == keyword or keyword in bus["route"].lower():
            results.append(bus)
            
    if results:
        show_buses(results)
    else:
        print("(!) Không tìm thấy kết quả nào phù hợp.")

def statistic_bus(bus_list):
    if not bus_list:
        print("(!) Danh sách trống.")
        return
    stats = {"Hết vé": 0, "Hút khách": 0, "Bình thường": 0, "Ế khách": 0}
    for bus in bus_list:
        stats[bus["status"]] += 1
        
    print("\n--- THỐNG KÊ TRẠNG THÁI XE ---")
    for current_status, count in stats.items():
        print(f"- Trạng thái [{current_status}]: {count} chuyến")

def main():

    bus_list = []
    
    while True:
        menu()
        choice = input("Nhập lựa chọn của bạn (0-6): ").strip()
        
        if choice == '1':
            show_buses(bus_list)
        elif choice == '2':
            add_bus(bus_list)
        elif choice == '3':
            update_ticket(bus_list)
        elif choice == '4':
            remove_bus(bus_list)
        elif choice == '5':
            search_bus(bus_list)
        elif choice == '6':
            statistic_bus(bus_list)
        elif choice == '0':
            print("Cảm ơn bạn đã sử dụng chương trình!")
            break
        else:
            print("(!) Lựa chọn không hợp lệ, vui lòng chọn lại.")

if __name__ == "__main__":
    main()