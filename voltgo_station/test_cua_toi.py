"""Phần 1 (AI-0): bộ kiểm thử đơn vị (FR-04) cho ctdl.py và lich_sac.py.
Tuân thủ C-06: dùng assert và try/except (không dùng pytest.raises).
"""
from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac


def assert_raises(loai_loi, thong_bao, ham):
    """Kiểm tra hàm ném đúng loại ngoại lệ và đúng nội dung thông báo."""
    try:
        ham()
    except loai_loi as err:
        assert str(err) == thong_bao, f'Nhận "{err}", cần "{thong_bao}"'
        return
    raise AssertionError(f'Phải báo {loai_loi.__name__}("{thong_bao}")')


def test_queue_rong_mot_phan_tu_va_them_lai():
    q = LinkedQueue()
    assert q.is_empty() is True and q.size() == 0 and q.to_list() == []
    assert_raises(IndexError, "hàng đợi rỗng", q.dequeue)
    assert_raises(IndexError, "hàng đợi rỗng", q.peek)

    # Một phần tử rồi lấy hết phải đưa head, tail về None
    q.enqueue("51K-100.01")
    assert q.size() == 1 and q.peek() == "51K-100.01" and q.head is q.tail
    assert q.dequeue() == "51K-100.01"
    assert q.is_empty() is True and q.head is None and q.tail is None and q.size() == 0
    assert_raises(IndexError, "hàng đợi rỗng", q.dequeue)

    # Thêm lại sau khi hàng từng rỗng
    q.enqueue("51K-100.02")
    q.enqueue("51K-100.03")
    assert q.to_list() == ["51K-100.02", "51K-100.03"] and q.size() == 2
    assert q.dequeue() == "51K-100.02" and q.dequeue() == "51K-100.03"
    assert q.is_empty() is True


def test_queue_roi_hang_tat_ca_vi_tri():
    # Hàng rỗng và không tìm thấy
    empty_q = LinkedQueue()
    assert empty_q.roi_hang("X") is False and empty_q.size() == 0

    # Hàng một phần tử duy nhất
    q1 = LinkedQueue()
    q1.enqueue("A")
    assert q1.roi_hang("B") is False and q1.size() == 1
    assert q1.roi_hang("A") is True
    assert q1.is_empty() is True and q1.head is None and q1.tail is None and q1.size() == 0
    q1.enqueue("Z")
    assert q1.to_list() == ["Z"] and q1.head is q1.tail

    # Xóa đầu, giữa, cuối và trùng lặp
    q = LinkedQueue()
    for bs in ["A", "B", "C", "D", "B"]:
        q.enqueue(bs)
    assert q.roi_hang("X") is False and q.size() == 5

    # Xóa phần tử đầu
    assert q.roi_hang("A") is True and q.to_list() == ["B", "C", "D", "B"] and q.size() == 4
    # Xóa lần xuất hiện đầu của B (ở đầu hiện tại) nhưng giữ B cuối
    assert q.roi_hang("B") is True and q.to_list() == ["C", "D", "B"] and q.size() == 3
    # Xóa phần tử giữa
    assert q.roi_hang("D") is True and q.to_list() == ["C", "B"] and q.size() == 2
    # Xóa phần tử cuối (tail phải lùi về C để enqueue sau không bị mất)
    assert q.roi_hang("B") is True and q.to_list() == ["C"] and q.tail.value == "C" and q.size() == 1
    q.enqueue("E")
    assert q.to_list() == ["C", "E"] and q.tail.value == "E" and q.size() == 2


def test_stack_bien_rong_peek_clear():
    s = LinkedStack()
    assert s.is_empty() is True and s.size() == 0
    assert_raises(IndexError, "ngăn xếp rỗng", s.pop)
    assert_raises(IndexError, "ngăn xếp rỗng", s.peek)

    s.push("X")
    assert s.peek() == "X" and s.peek() == "X" and s.size() == 1 and s.is_empty() is False
    assert s.pop() == "X" and s.is_empty() is True and s.size() == 0
    assert_raises(IndexError, "ngăn xếp rỗng", s.pop)

    for v in ["1", "2", "3"]:
        s.push(v)
    assert s.size() == 3 and s.peek() == "3"
    s.clear()
    assert s.is_empty() is True and s.size() == 0 and s.head is None
    assert_raises(IndexError, "ngăn xếp rỗng", s.peek)
    s.push("4")
    assert s.size() == 1 and s.pop() == "4"


def test_lich_sac_rong_trung_va_khong_thay_doi_lich_su():
    lich = LichSac()
    assert lich.hoan_tac() is None
    assert lich.lam_lai() is None
    assert lich.huy_lich("51K-000.01") is False

    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    assert lich.hoan_tac() == "51K-222.22"
    # Lỗi đặt trùng không được xóa _lam_lai hoặc ghi thêm _lich_su
    assert_raises(ValueError, "Xe đã có lịch sạc", lambda: lich.dat_lich("51K-111.11"))
    assert lich.huy_lich("51K-999.99") is False
    assert lich.lam_lai() == "51K-222.22"
    assert lich.ds_lich == ["51K-111.11", "51K-222.22"]


def test_lich_sac_huy_dau_giua_cuoi_va_hoan_tac_dung_vi_tri():
    lich = LichSac()
    for bs in ["51K-101.01", "51K-102.02", "51K-103.03", "51K-104.04"]:
        lich.dat_lich(bs)

    # Huỷ giữa, đầu, rồi cuối
    assert lich.huy_lich("51K-103.03") is True
    assert lich.huy_lich("51K-101.01") is True
    assert lich.huy_lich("51K-104.04") is True
    assert lich.ds_lich == ["51K-102.02"]

    # Hoàn tác lần lượt trả đúng vị trí cũ
    assert lich.hoan_tac() == "51K-104.04"
    assert lich.ds_lich == ["51K-102.02", "51K-104.04"]
    assert lich.hoan_tac() == "51K-101.01"
    assert lich.ds_lich == ["51K-101.01", "51K-102.02", "51K-104.04"]
    assert lich.hoan_tac() == "51K-103.03"
    assert lich.ds_lich == ["51K-101.01", "51K-102.02", "51K-103.03", "51K-104.04"]

    # Làm lại huỷ đầu/giữa
    assert lich.lam_lai() == "51K-103.03"
    assert lich.ds_lich == ["51K-101.01", "51K-102.02", "51K-104.04"]
    assert lich.lam_lai() == "51K-101.01"
    assert lich.ds_lich == ["51K-102.02", "51K-104.04"]


def test_lich_sac_thao_tac_moi_xoa_lam_lai_va_hoan_tac_het():
    lich = LichSac()
    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    assert lich.hoan_tac() == "51K-222.22"
    # Đặt lịch mới -> mất khả năng làm lại cũ
    lich.dat_lich("51K-333.33")
    assert lich.lam_lai() is None
    assert lich.ds_lich == ["51K-111.11", "51K-333.33"]

    # Huỷ thành công sau hoàn tác -> cũng xóa nhánh làm lại
    assert lich.hoan_tac() == "51K-333.33"
    assert lich.huy_lich("51K-111.11") is True
    assert lich.lam_lai() is None
    assert lich.ds_lich == []

    # Hoàn tác hết mọi thao tác
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.hoan_tac() == "51K-111.11"
    assert lich.ds_lich == [] and lich.hoan_tac() is None
    assert lich.lam_lai() == "51K-111.11" and lich.ds_lich == ["51K-111.11"]


def test_queue_va_stack_xen_ke_nhieu_luot():
    q = LinkedQueue()
    for i in range(1, 6):
        q.enqueue(f"X{i}")
    assert q.dequeue() == "X1"
    assert q.roi_hang("X5") is True
    q.enqueue("X6")
    assert q.to_list() == ["X2", "X3", "X4", "X6"] and q.size() == 4
    assert [q.dequeue() for _ in range(4)] == ["X2", "X3", "X4", "X6"]
    assert q.head is None and q.tail is None and q.size() == 0

    s = LinkedStack()
    for i in range(50):
        s.push(i)
    assert s.size() == 50 and s.peek() == 49
    assert [s.pop() for _ in range(50)] == list(range(49, -1, -1))
    assert s.is_empty() is True and s.size() == 0
