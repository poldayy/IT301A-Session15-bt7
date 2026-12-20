from gom_chuyen import busiest, group_by_district


def test_khong_co_chuyen():
    groups = group_by_district([], ["B", "A"])
    assert list(groups.items()) == [("B", []), ("A", [])]
    assert busiest(groups) == "B"
    groups["B"].append("X")
    assert groups["A"] == []


def test_tat_ca_ngoai_danh_sach():
    groups = group_by_district([("X", "C"), ("Y", "D")], ["B", "A"])
    assert list(groups.items()) == [("B", []), ("A", []), ("Khác", ["X", "Y"])]
    assert busiest(groups) == "Khác"


def test_khong_theo_doi_quan_nao():
    groups = group_by_district([("X", "A")], [])
    assert groups == {"Khác": ["X"]}
    assert busiest(groups) == "Khác"
    assert group_by_district([], []) == {}
    assert busiest({}) is None


def test_bang_so_chuyen():
    groups = group_by_district([("X", "A"), ("Y", "B")], ["B", "A"])
    assert list(groups.items()) == [("B", ["Y"]), ("A", ["X"])]
    assert busiest(groups) == "B"


def test_ten_dai_nhat_it_chuyen_nhat():
    trips = [
        ("CX101", "Ba Đình"), ("CX102", "Cầu Giấy"), ("CX103", "Ba Đình"),
        ("CX104", "Long Biên"), ("CX105", "Cầu Giấy"), ("CX106", "Ba Đình"),
        ("CX107", "Gia Lâm"),
    ]
    groups = group_by_district(trips, ["Ba Đình", "Cầu Giấy", "Hai Bà Trưng"])
    assert list(groups.items()) == [
        ("Ba Đình", ["CX101", "CX103", "CX106"]),
        ("Cầu Giấy", ["CX102", "CX105"]),
        ("Hai Bà Trưng", []),
        ("Khác", ["CX104", "CX107"]),
    ]
    assert busiest(groups) == "Ba Đình"
