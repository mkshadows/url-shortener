from app.utils.base62 import decode, encode


def test_base62_encode():
    assert encode(0) == "0"
    assert encode(1) == "1"
    assert encode(10) == "a"
    assert encode(61) == "Z"
    assert encode(62) == "10"
    assert encode(125) == "21"

def test_base62_decode():
    assert decode("0") == 0
    assert decode("1") == 1
    assert decode("a") == 10
    assert decode("Z") == 61
    assert decode("10") == 62
    assert decode("21") == 125

def test_round_trip():
    for i in [0, 1, 100, 9999, 123456789]:
        assert decode(encode(i)) == i
