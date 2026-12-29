"""Tốc độ bốc dỡ nhỏ nhất ở cảng Gemadept:
hai giải pháp cùng kết quả (thử lần lượt, tìm nhị phân trên đáp án), đo so sánh."""

import random
import timeit


def make_ships():
    """Có sẵn. Dữ liệu mẫu: các tàu chờ cập bến theo thứ tự, mỗi tàu là (mã tàu, số container)."""
    return [
        ("GMD01", 340),
        ("GMD02", 125),
        ("GMD03", 610),
        ("GMD04", 90),
        ("GMD05", 455),
    ]


def hours_needed(ships, speed):
    """Có sẵn. Tổng số giờ khi bốc dỡ speed container mỗi giờ: mỗi tàu cần ceil(container / speed) giờ, các tàu làm lần lượt."""
    return sum((count + speed - 1) // speed for _, count in ships)


def check_hours(text):
    """Có sẵn. Số giờ là số nguyên từ 1 đến 10000; trả int."""
    t = text.strip()
    if not t.isdigit() or not 1 <= int(t) <= 10000:
        raise ValueError("Số giờ phải là số nguyên từ 1 đến 10000")
    return int(t)


def check_feasible(ships, hours):
    """Kiểm tra dữ liệu và xác nhận có thể hoàn thành trong số giờ cho phép."""

    # Không có tàu thì không thể tính tốc độ.
    if not ships:
        raise ValueError("Chưa có tàu nào")

    # Mỗi tàu cần ít nhất một giờ.
    if hours < len(ships):
        raise ValueError(f"Không thể xong {len(ships)} tàu trong {hours} giờ")


def min_speed_v1(ships, hours):
    """Giải pháp 1: thử speed = 1, 2, 3,... đến khi kịp.
    Trả về (tốc độ nhỏ nhất, số lần gọi hours_needed).
    """

    check_feasible(ships, hours)

    checks = 0
    speed = 1

    # Thử lần lượt từng tốc độ cho đến khi tổng thời gian không vượt quá hours.
    while True:
        total_hours = hours_needed(ships, speed)
        checks += 1

        if total_hours <= hours:
            return speed, checks

        speed += 1


def min_speed_v2(ships, hours):
    """Giải pháp 2: tìm nhị phân trên đoạn tốc độ [1, container lớn nhất].
    Trả về (tốc độ nhỏ nhất, số lần gọi hours_needed).
    """

    check_feasible(ships, hours)

    # Tìm container lớn nhất trong hàng chờ.
    # Tốc độ này bảo đảm mỗi tàu chỉ cần một giờ.
    low = 1
    high = max(count for _, count in ships)

    # best lưu tốc độ nhỏ nhất đã biết là có thể hoàn thành.
    best = high
    checks = 0

    while low <= high:
        mid = (low + high) // 2

        total_hours = hours_needed(ships, mid)
        checks += 1

        if total_hours <= hours:
            # mid đủ nhanh, lưu lại và thử tốc độ thấp hơn.
            best = mid
            high = mid - 1
        else:
            # mid chưa đủ nhanh, phải tăng tốc độ.
            low = mid + 1

    return best, checks


def choose(which):
    """Trả về hàm của giải pháp which ('1' hoặc '2')."""

    option = str(which).strip()

    if option == "1":
        return min_speed_v1

    if option == "2":
        return min_speed_v2

    raise ValueError("Giải pháp phải là 1 hoặc 2")


def add_ship(ships, code, count_text):
    """Thêm tàu vào cuối hàng chờ.
    Mã GMD + 2 chữ số, không trùng.
    Số container là số nguyên từ 1 đến 5000.
    Trả về mã tàu sau khi chuẩn hóa.
    """

    # Chuẩn hóa mã tàu thành chữ in hoa.
    ship_code = code.strip().upper()

    # Kiểm tra mã có đúng dạng GMD và hai chữ số không.
    if (
        len(ship_code) != 5
        or ship_code[:3] != "GMD"
        or not all(char in "0123456789" for char in ship_code[3:])
    ):
        raise ValueError("Mã tàu phải có dạng GMD và 2 chữ số")

    # Kiểm tra mã tàu đã tồn tại chưa.
    for existing_code, _ in ships:
        if existing_code == ship_code:
            raise ValueError(f"Mã tàu đã có: {ship_code}")

    # Kiểm tra số container.
    text = count_text.strip()

    if not text.isascii() or not text.isdigit():
        raise ValueError("Số container phải là số nguyên từ 1 đến 5000")

    count = int(text)

    if not 1 <= count <= 5000:
        raise ValueError("Số container phải là số nguyên từ 1 đến 5000")

    # Thêm tàu vào cuối hàng chờ.
    ships.append((ship_code, count))

    return ship_code


def fake_ships(rng, count):
    """Có sẵn. count tàu giả, mỗi tàu 1 đến 5000 container."""
    return [("T%05d" % k, rng.randint(1, 5000)) for k in range(count)]


def benchmark(sizes=(100, 200, 400)):
    """Mỗi n một dòng:
    (n, ms giải pháp 1, ms giải pháp 2, lần kiểm tra 1, lần kiểm tra 2).
    Số giờ = 3n; hạt giống 20.
    """

    results = []
    rng = random.Random(20)

    for n in sizes:
        # Tạo dữ liệu giả có n tàu.
        ships = fake_ships(rng, n)

        # Số giờ cho phép bằng ba lần số tàu.
        hours = 3 * n

        # Đo thời gian giải pháp 1.
        result_v1 = []

        time_v1 = (
            timeit.timeit(
                lambda: result_v1.append(min_speed_v1(ships, hours)), number=1
            )
            * 1000
        )

        speed_v1, checks_v1 = result_v1[0]

        # Đo thời gian giải pháp 2.
        result_v2 = []

        time_v2 = (
            timeit.timeit(
                lambda: result_v2.append(min_speed_v2(ships, hours)), number=1
            )
            * 1000
        )

        speed_v2, checks_v2 = result_v2[0]

        # Hai giải pháp phải cho cùng kết quả.
        assert speed_v1 == speed_v2

        results.append((n, time_v1, time_v2, checks_v1, checks_v2))

    return results
