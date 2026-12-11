import pytest


def test_receive_limit_accepts_250_and_rejects_larger_receipt(store):
    store.receive("MON", 250)

    with pytest.raises(ValueError, match="250"):
        store.receive("MON", 251)

    assert store.stock("MON").available == 350
