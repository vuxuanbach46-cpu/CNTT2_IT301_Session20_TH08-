"""Chương trình menu dòng lệnh tính tốc độ bốc dỡ Gemadept.
Chạy: python main.py
"""

from toc_do_boc_do import (
    make_ships,
    hours_needed,
    check_hours,
    choose,
    add_ship,
    benchmark,
)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GEMADEPT - TỐC ĐỘ BỐC DỠ NHỎ NHẤT =====")
    print("1. Xem hàng chờ cập bến")
    print("2. Thêm tàu")
    print("3. Chọn giải pháp")
    print("4. Tìm tốc độ nhỏ nhất")
    print("5. Đo so sánh hai giải pháp")
    print("6. Thoát")


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in 'Lỗi: <thông báo>'."""

    # Khởi tạo hàng chờ bằng dữ liệu mẫu.
    ships = make_ships()

    # Mặc định sử dụng giải pháp 2.
    current_solution = choose("2")

    while True:
        show_menu()

        try:
            choice = input("Chọn chức năng (1-6): ").strip()
        except EOFError:
            print("Tạm biệt!")
            break

        # Chức năng 1: Xem hàng chờ cập bến.
        if choice == "1":
            if not ships:
                print("Lỗi: Chưa có tàu nào")
            else:
                for code, count in ships:
                    print(f"{code} | {count} container")

        # Chức năng 2: Thêm tàu.
        elif choice == "2":
            try:
                code = input("Mã tàu: ")
                count_text = input("Số container: ")

                added_code = add_ship(ships, code, count_text)

                print(f"Đã thêm {added_code}")

            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                print("Lỗi: Mã tàu phải có dạng GMD và 2 chữ số")

        # Chức năng 3: Chọn giải pháp.
        elif choice == "3":
            print("1. Thử lần lượt")
            print("2. Tìm nhị phân trên tốc độ")

            try:
                option = input("Chọn giải pháp (1-2): ")

                new_solution = choose(option)

                current_solution = new_solution

                if option.strip() == "1":
                    print("Đang dùng giải pháp 1")
                else:
                    print("Đang dùng giải pháp 2")

            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                print("Lỗi: Giải pháp phải là 1 hoặc 2")

        # Chức năng 4: Tìm tốc độ nhỏ nhất.
        elif choice == "4":
            try:
                hours_text = input("Số giờ cho phép: ")
                allowed_hours = check_hours(hours_text)

                # Kiểm tra hàng chờ trước khi tính.
                if not ships:
                    raise ValueError("Chưa có tàu nào")

                if allowed_hours < len(ships):
                    raise ValueError(
                        f"Không thể xong {len(ships)} tàu trong {allowed_hours} giờ"
                    )

                # Tìm tốc độ bằng giải pháp đang được chọn.
                speed, checks = current_solution(ships, allowed_hours)

                # In số giờ của từng tàu tại tốc độ tìm được.
                total_hours = 0

                for code, count in ships:
                    ship_hours = (count + speed - 1) // speed
                    total_hours += ship_hours

                    print(f"{code} | {count} container | {ship_hours} giờ")

                # In kết quả tổng.
                print(
                    f"Tốc độ nhỏ nhất: {speed} container/giờ, "
                    f"tổng {total_hours}/{allowed_hours} giờ"
                )

                # Xác định số hiệu giải pháp đang dùng.
                solution_number = (
                    "1" if current_solution.__name__ == "min_speed_v1" else "2"
                )

                print(f"Giải pháp {solution_number}: {checks} lần kiểm tra")

            except ValueError as error:
                print(f"Lỗi: {error}")
            except EOFError:
                print("Lỗi: Số giờ phải là số nguyên từ 1 đến 10000")

        # Chức năng 5: Đo so sánh hai giải pháp.
        elif choice == "5":
            print(
                "n | giải pháp 1 (ms) | giải pháp 2 (ms) | " "kiểm tra 1 | kiểm tra 2"
            )

            try:
                rows = benchmark()

                for n, time_v1, time_v2, checks_v1, checks_v2 in rows:
                    print(
                        f"{n} | {time_v1:.1f} | {time_v2:.1f} | "
                        f"{checks_v1} | {checks_v2}"
                    )

            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 6: Thoát chương trình.
        elif choice == "6":
            print("Tạm biệt!")
            break

        # Lựa chọn không hợp lệ.
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
