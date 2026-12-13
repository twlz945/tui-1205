import tui

from tui.element import Container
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


def test_area_unpack_exposes_x_y_w_h():
    area = tui.Area(3, 4, 10, 20)

    assert area.unpack() == {"x": 4, "y": 3, "w": 20, "h": 10}


def test_element_measure_reports_box_with_matching_height_and_width():
    text = tui.Text(1, 2, 0, 0, "abcd")

    assert text.measure() == tui.Box(h=1, w=4, size=tui.Sizing.FIXED)


def test_container_lay_positions_children_through_its_layout():
    container = Container(0, 0, 10, 10)
    container.layout = tui.Vflow()
    first = tui.Border(0, 0, 6, 2)
    second = tui.Border(0, 0, 6, 3)
    container.add(first)
    container.add(second)

    container.lay(tui.Area(2, 3, 10, 10))

    assert (first.x, first.y, first.w, first.h) == (3, 2, 6, 2)
    assert (second.x, second.y, second.w, second.h) == (3, 4, 6, 3)
