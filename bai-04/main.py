"""Chương trình menu dòng lệnh lịch sử xem Galaxy Play. Chạy: python main.py"""
from lich_su_xem import make_history, watch, undo_last, import_old


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY PLAY - LỊCH SỬ XEM =====")
    print("1. Xem lịch sử")
    print("2. Xem một phim")
    print("3. Xóa mục vừa xem")
    print("4. Nhập mục cũ từ thiết bị khác")
    print("5. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
     # Khởi tạo lịch sử mẫu
    history = make_history()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ")

        # Kiểm tra lựa chọn menu chính
        try:
            choice = int(choice)
        except ValueError:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )
            continue
        if choice < 1 or choice > 5:
            print("Lựa chọn không hợp lệ.")
            continue

        # Chức năng 1: Xem lịch sử
        if choice == 1:
            print("1. Mới nhất trước  2. Cũ nhất trước")
            order = input("Chọn thứ tự: ")
            try:
                order = int(order)
            except ValueError:
                print("Lựa chọn không hợp lệ.")
                continue
            if order == 1:
                print(history.to_text_backward())
            elif order == 2:
                print(history.to_text())
            else:
                print("Lựa chọn không hợp lệ.")
                continue
            print(f"{history.size} mục")

        # Chức năng 2: Xem một phim
        elif choice == 2:
            title = input("Tên phim: ")
            try:
                title, removed = watch(history, title)
                print(f"Đã ghi {title} vào lịch sử.")
                if removed is not None:
                    print(f"Đã bỏ mục cũ nhất: {removed}.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 3: Xóa mục vừa xem
        elif choice == 3:
            try:
                title = undo_last(history)
                print(f"Đã xóa {title} khỏi lịch sử.")
            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 4: Nhập mục cũ
        elif choice == 4:
            title = input("Tên phim: ")
            try:
                title = import_old(history, title)
                print(
                    f"Đã nhập {title} vào đầu lịch sử."
                )
            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 5: Thoát
        elif choice == 5:
            print("Hẹn gặp lại trên Galaxy Play!")
            break


if __name__ == "__main__":
    main()