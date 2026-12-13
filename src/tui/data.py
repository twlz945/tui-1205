from dataclasses import dataclass
from enum import Enum

@dataclass
class Area:
    row:int
    col:int
    h:int
    w:int

    def isEmpty(self) -> bool:
        return True if (self.h <= 0 or self.w <= 0) else False
         
    def clip(self, area:Area) -> Area:
        top = max(self.row, area.row)
        left = max(self.col, area.col)
        botton = min(self.row + self.h, area.row + area.h)
        right = min(self.col + self.w, area.col + area.w)
        return Area(top, left, botton - top, right - left)

@dataclass
class Point:
    row:int
    col:int

    def isin(self, area:Area) -> bool:
        return (self.row >= area.row
                and self.col >= area.col
                and self.row < area.row + area.h
                and self.col < area.col + area.w)

class Sizing(Enum):
    SUSPEND = 0     # 悬浮，不改变位置，目前无用
    CONTENT = 1     # 留着总比删了好 
    FIXED = 2       # 定宽/高
    FLEX = 3     

# Layout传值用
@dataclass
class Box:
    h: int
    w: int
    size: Sizing

@dataclass
class Size:
    h:int
    w:int
   