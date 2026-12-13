from .data import Area, Box, Sizing
from enum import Enum



class Layout:
    # 不管了，传什么参不管了
    def allocate(self, area:Area, args:list) -> list[Area]:...


# 不做排列，直接传回原值
class NoneLayout(Layout):

    def allocate(self, area: Area, args: list) -> list[Area]:
        return []


class Vflow(Layout):
    def allocate(self, area: Area, args: list[Box]) -> list[Area]:
        out = []
        r = area.row
        for box in args:
            out.append(Area(
                row=r,
                col=area.col,
                h=box.h,
                w=box.w
            ))
            r += box.h
        return out
