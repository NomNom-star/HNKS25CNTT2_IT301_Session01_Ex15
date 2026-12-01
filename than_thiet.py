"""Báo cáo khách hàng thân thiết của gian hàng Shopee. Hàm loyal_customers do trợ lý AI viết."""


def loyal_customers(buyers, min_orders):
    """Trả về list mã khách có từ min_orders đơn trở lên, đã chuẩn hóa và xếp tăng dần theo mã."""
    # Chuẩn hóa mã khách trên danh sách mới (không làm thay đổi list đầu vào).
    normalized = [b.strip().upper() for b in buyers]
    result = []
    for b in normalized:
        if normalized.count(b) >= min_orders and b not in result:
            result.append(b)
    result.sort()
    return result


def loyal_customers_fast(buyers, min_orders):
    """Giải pháp thứ hai: chuẩn hóa, sắp xếp rồi đếm nhóm liên tiếp — O(n log n), không dùng set/dict."""
    if not buyers:
        return []
    normalized = [b.strip().upper() for b in buyers]
    normalized.sort()

    result = []
    current = normalized[0]
    count = 1
    for i in range(1, len(normalized)):
        if normalized[i] == current:
            count += 1
        else:
            if count >= min_orders:
                result.append(current)
            current = normalized[i]
            count = 1
    if count >= min_orders:
        result.append(current)
    return result


if __name__ == "__main__":
    test_cases = [
        (["KH01", "KH01"], 2),
        (["KH01", "kh01 ", " kh01"], 2),
        (["kh02 ", "kh02 ", "kh02 "], 2),
        (["KH09", "KH09", "KH02", "KH02"], 1),
        (["KH03", "KH01", "kh03 ", "KH02", " kh01", "KH03"], 2),
        ([" kh09", "KH02", "KH09 ", "kh02"], 2),
    ]
    for idx, (buyers, min_orders) in enumerate(test_cases, 1):
        res1 = loyal_customers(buyers, min_orders)
        res2 = loyal_customers_fast(buyers, min_orders)
        print(f"Bộ {idx}: buyers={buyers}, min_orders={min_orders}")
        print(f"  loyal_customers     : {res1}")
        print(f"  loyal_customers_fast: {res2}")
