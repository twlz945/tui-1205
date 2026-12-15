from dataclasses import dataclass
from enum import Enum

@dataclass
class Area:
    x:int
    y:int
    w:int
    h:int

    def isEmpty(self) -> bool:
        return True if (self.h <= 0 or self.w <= 0) else False

    def unpack(self) -> dict:
        return {"x":self.x, "y":self.y, "w":self.w, "h":self.h}
         
    def clip(self, area:Area) -> Area:
        top = max(self.y, area.y)
        left = max(self.x, area.x)
        bottom = min(self.y + self.h, area.y + area.h)
        right = min(self.x + self.w, area.x + area.w)
        return Area(x=left, y=top, w=right - left, h=bottom - top)

@dataclass
class Point:
    row:int
    col:int

    def isin(self, area:Area) -> bool:
        return (self.row >= area.y
                and self.col >= area.x
                and self.row < area.y + area.h
                and self.col < area.x + area.w)

class Sizing(Enum):
    SUSPEND = 0     # 悬浮，不改变位置，目前无用
    CONTENT = 1     # 留着总比删了好 
    FIXED = 2       # 定宽/高
    FLEX = 3     

# Layout传值用
@dataclass
class Box:
    w: int
    h: int
    size: Sizing
    wight: int = 1

@dataclass
class Size:
    w:int
    h:int
   