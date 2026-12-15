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
        r = area.y
        for box in args:
            out.append(Area(
                x=area.x,
                y=r,
                w=box.w,
                h=box.h
            ))
            r += box.h
        return out



# 分配固定大小 -> 分配剩余大小
class Vfill(Layout):
    def _allocate(self, total:int, args:list[tuple[int, Sizing]])-> list[int]:
        out = [0] * len(args)
        

        return out


    def allocate(self, area: Area, args: list[Box]) -> list[Area]:
        total = area.h
        lens = [0] * len(args)
        flexs = []

        for n, arg in enumerate(args):
            match arg.size:
                case Sizing.FIXED:
                   l = min(total, arg.h)
                   lens[n] = l
                   total -= l
                case Sizing.FLEX:
                    flexs.append((n, arg.wight))

        wight_sum = sum(arg[1] for arg in flexs)
        for n, wight in flexs:
            if wight_sum <= 0:
                break
            l = total * wight // wight_sum
            lens[n] = l
            total -= l
            wight_sum -= wight

        out = []
        h = area.y
        for l in lens:
            out.append(Area(area.x, h, area.w, l))
            h += l

        return out