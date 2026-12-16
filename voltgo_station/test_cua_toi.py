"""Phần 1 (AI-0): bộ kiểm thử đơn vị tự viết cho ctdl.py và lich_sac.py (FR-04)."""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def _assert_index_error(fn, expected_msg):
    try:
        fn()
    except IndexError as error:
        assert str(error) == expected_msg
        return
    assert False, f"Phải báo IndexError({expected_msg!r})"


def _assert_value_error(fn, expected_msg):
    try:
        fn()
    except ValueError as error:
        assert str(error) == expected_msg
        return
    assert False, f"Phải báo ValueError({expected_msg!r})"


def test_queue_rong_va_lay_het_roi_them_lai():
    q = LinkedQueue()
    assert q.is_empty() is True and q.size() == 0 and q.to_list() == []
    _assert_index_error(q.dequeue, "hàng đợi rỗng")

    q.enqueue("X1")
    assert q.is_empty() is False and q.size() == 1 and q.peek() == "X1"
    assert q.dequeue() == "X1"
    assert q.is_empty() is True and q.size() == 0
    assert q.head is None and q.tail is None
    _assert_index_error(q.dequeue, "hàng đợi rỗng")

    q.enqueue("X2")
    q.enqueue("X3")
    assert q.to_list() == ["X2", "X3"] and q.size() == 2
    assert q.head.value == "X2" and q.tail.value == "X3"


def test_queue_roi_hang_cac_vi_tri_va_trung():
    q = LinkedQueue()
    assert q.roi_hang("KHONG_CO") is False

    # Trường hợp một phần tử duy nhất
    q.enqueue("A")
    assert q.roi_hang("A") is True
    assert q.is_empty() is True and q.size() == 0 and q.head is None and q.tail is None
    q.enqueue("B")
    assert q.to_list() == ["B"] and q.tail.value == "B"

    # Trường hợp đầu, giữa, cuối và có phần tử trùng
    q.enqueue("C")
    q.enqueue("B")
    q.enqueue("D")
    assert q.roi_hang("B") is True
    assert q.to_list() == ["C", "B", "D"] and q.size() == 3
    assert q.head.value == "C" and q.tail.value == "D"

    assert q.roi_hang("D") is True
    assert q.to_list() == ["C", "B"] and q.size() == 2
    assert q.tail.value == "B" and q.tail.next is None

    # Thêm lại sau khi bỏ phần tử cuối để chắc chắn tail đúng
    q.enqueue("E")
    assert q.to_list() == ["C", "B", "E"] and q.tail.value == "E"
    assert q.roi_hang("KHONG_TON_TAI") is False and q.size() == 3


def test_stack_rong_peek_clear_va_them_lai():
    s = LinkedStack()
    assert s.is_empty() is True and s.size() == 0
    _assert_index_error(s.pop, "ngăn xếp rỗng")
    _assert_index_error(s.peek, "ngăn xếp rỗng")

    s.push(10)
    assert s.peek() == 10 and s.size() == 1 and s.pop() == 10
    assert s.is_empty() is True and s.size() == 0

    s.push(1)
    s.push(2)
    s.push(3)
    assert s.size() == 3 and s.peek() == 3
    s.clear()
    assert s.is_empty() is True and s.size() == 0 and s.head is None
    _assert_index_error(s.pop, "ngăn xếp rỗng")

    s.push(99)
    assert s.size() == 1 and s.peek() == 99 and s.pop() == 99


def test_lich_rong_va_huy_khong_ton_tai():
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None
    assert lich.huy_lich("51K-999.99") is False
    assert lich.ds_lich == []


def test_lich_trung_khong_doi_lich_su_va_lam_lai():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    assert lich.hoan_tac() == "51K-222.22"

    # Thao tác thất bại (đặt trùng hoặc huỷ không có) không được xoá ngăn xếp làm lại
    _assert_value_error(lambda: lich.dat_lich("51K-111.11"), "Xe đã có lịch sạc")
    assert lich.huy_lich("51K-999.99") is False
    assert lich.ds_lich == ["51K-111.11"]
    assert lich.lam_lai() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]


def test_lich_huy_giu_vi_tri_khi_hoan_tac_va_lam_lai():
    lich = LichSac()
    for bs in ["51K-100.01", "51K-200.02", "51K-300.03"]:
        lich.dat_lich(bs)

    # Huỷ ở giữa và ở cuối
    assert lich.huy_lich("51K-200.02") is True
    assert lich.huy_lich("51K-300.03") is True
    assert lich.ds_lich == ["51K-100.01"]

    assert lich.hoan_tac() == "51K-300.03"
    assert lich.ds_lich == ["51K-100.01", "51K-300.03"]
    assert lich.hoan_tac() == "51K-200.02"
    assert lich.ds_lich == ["51K-100.01", "51K-200.02", "51K-300.03"]

    assert lich.lam_lai() == "51K-200.02"
    assert lich.lam_lai() == "51K-300.03"
    assert lich.ds_lich == ["51K-100.01"]


def test_lich_thao_tac_moi_xoa_lam_lai():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    assert lich.hoan_tac() == "51K-222.22"

    # Thao tác mới thành công phải xoá nhánh làm lại cũ
    lich.dat_lich("51K-333.33")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]

    # Tương tự khi thao tác mới là huỷ thành công
    assert lich.hoan_tac() == "51K-333.33"
    assert lich.huy_lich("51K-111.11") is True
    assert lich.lam_lai() is None
    assert lich.ds_lich == []
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.ds_lich == ["51K-111.11"]
