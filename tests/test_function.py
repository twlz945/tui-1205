import pytest

from tui.out import displayWidth_ch, displayWidth_str, rowing


@pytest.mark.parametrize(
    ("ch", "width"),
    [
        ("a", 1),
        ("A", 1),
        ("0", 1),
        (" ", 1),
        (".", 1),
        ("中", 2),
        ("日", 2),
        ("Ａ", 2),          # 全角字符
        ("\u0301", 0),      # 组合附加符号，不占宽度
    ],
)
def test_displayWidth_ch(ch: str, width: int):
    assert displayWidth_ch(ch) == width


@pytest.mark.parametrize(
    ("string", "width"),
    [
        ("", 0),
        ("abcd-,.`", 8),
        ("中文English", 11),
        ("中", 2),
        ("中文", 4),
        ("e\u0301", 1),     # e + 组合重音
    ],
)
def test_displayWidth_str(string: str, width: int):
    assert displayWidth_str(string) == width


@pytest.mark.parametrize(
    ("text", "limit", "expected"),
    [
        ("", 100, []),
        ("abc\n", 100, ["abc"]),
        ("\n\n", 100, ["", ""]),
        ("abcd\n1234\n甲乙丙丁", 100, ["abcd", "1234", "甲乙丙丁"]),
        ("abc", 3, ["abc"]),
        ("abcd", 3, ["abc", "d"]),
        ("中文", 4, ["中文"]),
        ("甲乙丙", 5, ["甲乙", "丙"]),
        ("中a", 2, ["中", "a"]),
        (
            "1234567890\nabcdefghijklmn\n甲乙丙丁戊己庚辛壬癸",
            9,
            ["123456789", "0", "abcdefghi", "jklmn", "甲乙丙丁", "戊己庚辛", "壬癸"],
        ),
    ],
)
def test_rowing(text: str, limit: int, expected: list[str]):
    assert rowing(text, limit=limit) == expected


def test_rowing_default_limit_is_100():
    assert [len(row) for row in rowing("a" * 101)] == [100, 1]


