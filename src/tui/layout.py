from .data import Area, Box, Sizing
from enum import Enum



class Layout:
    # 不管了，传什么参不管了
    def allocate(self, area:Area, args:list) -> list[Area]:...


# 不做排列，直接传回原值
# None只有一个，检测就行了，则么检测先不管
class NoneLayout(Layout):

    def allocate(self, area: Area, args: list) -> list[Area]:...

class Vflow(Layout):
    def allocate(self, area: Area, args: list[Box]) -> list[Area]:
        out = []
        r = Area.row
        for box in args:
            out.append(Area(
                row=r,
                col=Area.col,
                h=box.h,
                w=box.w
            ))
            r += box.h
        return out
