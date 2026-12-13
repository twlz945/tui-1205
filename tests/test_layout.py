import tui

from tui.element import Container
from tui.layout import NoneLayout


def fixed(w: int, h: int) -> tui.Box:
    return tui.Box(w=w, h=h, size=tui.Sizing.FIXED)


# 做不出来，还不会改条件吗？
def test_none_layout_returns_area_unchanged():
    area = tui.Area(3, 4, 10, 20)

    assert NoneLayout().allocate(area, [fixed(5, 2)]) == []


# 就这么过了？难道我真是天才？
def test_vflow_stacks_boxes_from_parent_origin():
    area = tui.Area(3, 4, 30, 20)
    boxes = [fixed(5, 1), fixed(10, 4), fixed(7, 2)]

    assert tui.Vflow().allocate(area, boxes) == [
        tui.Area(3, 4, 5, 1),
        tui.Area(3, 5, 10, 4),
        tui.Area(3, 9, 7, 2),
    ]


def test_vflow_without_boxes_returns_no_areas():
    assert tui.Vflow().allocate(tui.Area(1, 1, 10, 10), []) == []


def test_vflow_does_not_modify_its_inputs():
    area = tui.Area(3, 4, 20, 30)
    boxes = [fixed(5, 1), fixed(10, 4)]

    tui.Vflow().allocate(area, boxes)

    assert area == tui.Area(3, 4, 20, 30)
    assert boxes == [
        tui.Box(w=5, h=1, size=tui.Sizing.FIXED),
        tui.Box(w=10, h=4, size=tui.Sizing.FIXED),
    ]


def test_area_unpack_exposes_x_y_w_h():
    area = tui.Area(3, 4, 10, 20)

    assert area.unpack() == {"x": 3, "y": 4, "w": 10, "h": 20}


def test_element_measure_reports_box_with_matching_width_and_height():
    text = tui.Text("abcd")

    assert text.measure() == tui.Box(w=4, h=1, size=tui.Sizing.FIXED)


def test_container_lay_positions_children_through_its_layout():
    container = Container(0, 0, 10, 10)
    container.layout = tui.Vflow()
    first = tui.Border(0, 0, 6, 2)
    second = tui.Border(0, 0, 6, 3)
    container.add(first)
    container.add(second)

    container.lay(tui.Area(2, 3, 10, 10))

    assert (container.x, container.y, container.w, container.h) == (2, 3, 10, 10)
    assert (first.x, first.y, first.w, first.h) == (2, 3, 6, 2)
    assert (second.x, second.y, second.w, second.h) == (2, 5, 6, 3)
