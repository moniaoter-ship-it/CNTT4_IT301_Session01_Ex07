"""Báo cáo khách hàng chi tiêu cao của gian hàng trên Shopee (để gửi mã giảm giá tri ân)."""


def above_average(customers):
    result = []
    additions = 0

    if len(customers) == 0:
        return [], 0

    total = 0

    # Tinh tong chi tieu
    for c in customers:
        total += c["spent"]
        additions += 1

    average = total / len(customers)

    # Tim khach chi tieu cao hon trung binh
    for c in customers:
        if c["spent"] > average:
            result.append(c["code"])

    return result, additions


if __name__ == "__main__":
    customers = [
        {"code": "KH01", "spent": 1000000},
        {"code": "KH02", "spent": 2000000},
        {"code": "KH03", "spent": 1500000},
        {"code": "KH04", "spent": 1500001},
    ]
    print("4 khách:", above_average(customers))
    same = [{"code": "KH05", "spent": 500000}, {"code": "KH06", "spent": 500000}]
    print("2 khách chi bằng nhau:", above_average(same))
    print("Chưa có khách:", above_average([]))
    for n in [100, 1000]:
        many = [{"code": f"KH{i}", "spent": i * 1000} for i in range(n)]
        print(f"{n} khách:", above_average(many)[1], "lần cộng")
