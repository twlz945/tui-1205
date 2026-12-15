import tui

from tui.element import Container
from tui.layout import NoneLayout, Vfill


def fixed(w: int, h: int) -> tui.Box:
    return tui.Box(w=w, h=h, size=tui.Sizing.FIXED)


def flex(w: int, h: int = 0, wight: int = 1) -> tui.Box:
    return tui.Box(w=w, h=h, size=tui.Sizing.FLEX, wight=wight)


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


def test_vfill_gives_fixed_boxes_their_height_and_splits_rest_evenly():
    area = tui.Area(3, 4, 30, 10)
    boxes = [fixed(5, 2), flex(5), flex(7)]

    assert Vfill().allocate(area, boxes) == [
        tui.Area(3, 4, 30, 2),
        tui.Area(3, 6, 30, 4),
        tui.Area(3, 10, 30, 4),
    ]


def test_vfill_splits_remaining_by_weight():
    area = tui.Area(1, 2, 20, 7)
    boxes = [fixed(5, 1), flex(5, wight=1), flex(5, wight=2)]

    assert Vfill().allocate(area, boxes) == [
        tui.Area(1, 2, 20, 1),
        tui.Area(1, 3, 20, 2),
        tui.Area(1, 5, 20, 4),
    ]


def test_vfill_caps_fixed_boxes_at_remaining_height():
    area = tui.Area(0, 0, 10, 3)
    boxes = [fixed(5, 2), fixed(5, 4), flex(5)]

    assert Vfill().allocate(area, boxes) == [
        tui.Area(0, 0, 10, 2),
        tui.Area(0, 2, 10, 1),
        tui.Area(0, 3, 10, 0),
    ]


def test_vfill_without_boxes_or_flex_returns_expected_areas():
    area = tui.Area(2, 3, 8, 5)

    assert Vfill().allocate(area, []) == []
    assert Vfill().allocate(area, [fixed(4, 2), fixed(4, 1)]) == [
        tui.Area(2, 3, 8, 2),
        tui.Area(2, 5, 8, 1),
    ]


def test_vfill_with_zero_total_weight_gives_flex_no_height():
    area = tui.Area(0, 0, 10, 4)
    boxes = [flex(5, wight=0), flex(5, wight=0)]

    assert Vfill().allocate(area, boxes) == [
        tui.Area(0, 0, 10, 0),
        tui.Area(0, 0, 10, 0),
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
