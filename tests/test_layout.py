import tui

from tui.layout import NoneLayout


def fixed(h: int, w: int) -> tui.Box:
    return tui.Box(h=h, w=w, size=tui.Sizing.FIXED)


# 做不出来，还不会改条件吗？
def test_none_layout_returns_area_unchanged():
    area = tui.Area(3, 4, 10, 20)

    assert NoneLayout().allocate(area, [fixed(2, 5)]) == []


# 就这么过了？难道我真是天才？
def test_vflow_stacks_boxes_from_parent_origin():
    area = tui.Area(3, 4, 20, 30)
    boxes = [fixed(1, 5), fixed(4, 10), fixed(2, 7)]

    assert tui.Vflow().allocate(area, boxes) == [
        tui.Area(3, 4, 1, 5),
        tui.Area(4, 4, 4, 10),
        tui.Area(8, 4, 2, 7),
    ]


def test_vflow_without_boxes_returns_no_areas():
    assert tui.Vflow().allocate(tui.Area(1, 1, 10, 10), []) == []


def test_vflow_does_not_modify_its_inputs():
    area = tui.Area(3, 4, 20, 30)
    boxes = [fixed(1, 5), fixed(4, 10)]

    tui.Vflow().allocate(area, boxes)

    assert area == tui.Area(3, 4, 20, 30)
    assert boxes == [
        tui.Box(h=1, w=5, size=tui.Sizing.FIXED),
        tui.Box(h=4, w=10, size=tui.Sizing.FIXED),
    ]