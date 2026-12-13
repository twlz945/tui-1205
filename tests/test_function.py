from tui.out import displayWidth_ch, displayWidth_str, rowing
import pytest

def test_displayWidth():
    assert displayWidth_ch("a") == 1

    assert displayWidth_str("abcd-,.`") == 8

    assert displayWidth_str("中文English") == 11

def test_rowing():
    rows = rowing("abcd\n1234\n甲乙丙丁")
    assert rows == ["abcd", "1234", "甲乙丙丁"]
    
    rows = rowing("1234567890\nabcdefghijklmn\n甲乙丙丁戊己庚辛壬癸", limit=9)
    assert rows == ["123456789", "0", "abcdefghi", "jklmn", "甲乙丙丁", "戊己庚辛", "壬癸"]


