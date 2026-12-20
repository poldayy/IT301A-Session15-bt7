def group_by_district(trips, districts):
    groups = {district: [] for district in districts}
    for code, district in trips:
        if district in groups:
            groups[district].append(code)
        else:
            groups.setdefault("Khác", []).append(code)
    return groups


def busiest(groups):
    best = None
    max_count = -1
    for district, codes in groups.items():
        if len(codes) > max_count:
            best = district
            max_count = len(codes)
    return best


if __name__ == "__main__":
    trips = [
        ("CX101", "Ba Đình"), ("CX102", "Cầu Giấy"), ("CX103", "Ba Đình"),
        ("CX104", "Long Biên"), ("CX105", "Cầu Giấy"), ("CX106", "Ba Đình"),
        ("CX107", "Gia Lâm"),
    ]
    groups = group_by_district(trips, ["Ba Đình", "Cầu Giấy", "Hai Bà Trưng"])
    for district in groups:
        print(district, "->", groups[district])
    print("Đông nhất:", busiest(groups))
