import os

from banal.filesystem import decode_path


def test_decode_path_none():
    assert decode_path(None) is None


def test_decode_path_string():
    assert decode_path("/tmp/test.txt") == "/tmp/test.txt"


def test_decode_path_unicode():
    assert decode_path("/tmp/café.txt") == "/tmp/café.txt"


def test_decode_path_undecodable_bytes():
    raw = b"/tmp/\xed\xa0\x80.txt"
    decoded = decode_path(raw)
    assert decoded == os.fsdecode(raw)
    assert os.fsencode(decoded) == raw
