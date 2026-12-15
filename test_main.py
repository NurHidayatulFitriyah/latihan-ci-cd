from main import kurang, tambah


def test_tambah():
    assert tambah(1, 2) == 3


def test_tambah_negatif():
    assert tambah(-2, -3) == -5


def test_tambah_nol():
    assert tambah(5, 0) == 5


def test_kurang():
    assert kurang(5, 3) == 2


def test_kurang_negatif():
    assert kurang(3, 5) == -2


def test_kurang_nol():
    assert kurang(5, 0) == 5
