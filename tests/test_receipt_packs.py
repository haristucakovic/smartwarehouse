import pytest


def test_receive_packed_goods_books_units_and_rejects_empty_pack(store):
    store.receive("KEY", 2, pack_size=12)

    with pytest.raises(ValueError):
        store.receive("KEY", 2, pack_size=0)

    assert store.stock("KEY").available == 29
