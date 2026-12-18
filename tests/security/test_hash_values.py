from pypebbles.security.hashing import Bcrypt, Hash, Hmac, NoHash


def test_should_round_trip_text() -> None:
    assert Hash.from_text("héllo").text() == "héllo"


def test_should_round_trip_hex() -> None:
    hashed = Hash.from_hex("00ff10")

    assert hashed.raw == b"\x00\xff\x10"
    assert hashed.hex() == "00ff10"


def test_should_round_trip_base64() -> None:
    hashed = Hash(b"\x01\x02\x03")

    assert Hash.from_b64(hashed.b64()) == hashed


def test_should_hash_by_calling_the_hasher() -> None:
    assert NoHash()("abc") == Hash(b"abc")


def test_should_verify_with_the_default_comparison() -> None:
    hasher = Hmac("secret")

    assert hasher.verify("value", hasher.hash("value"))
    assert not hasher.verify("other", hasher.hash("value"))


def test_should_depend_on_the_secret_and_algorithm() -> None:
    assert Hmac("a").hash("v") != Hmac("b").hash("v")
    assert Hmac("a", algorithm="sha1").hash("v") != Hmac("a").hash("v")


def test_should_verify_bcrypt_hashes_with_a_fresh_salt() -> None:
    bcrypt = Bcrypt()
    first, second = bcrypt.hash("pw"), bcrypt.hash("pw")

    assert first != second
    assert bcrypt.verify("pw", first)
    assert not bcrypt.verify("nope", first)
