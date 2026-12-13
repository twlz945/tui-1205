from .data import Area, Point
import sys
import unicodedata
import shutil
from contextlib import contextmanager

def displayWidth_ch(ch:str) -> int:
    if unicodedata.combining(ch):
        return 0
    match unicodedata.east_asian_width(ch):
        case "W"|"F":
            return 2
        case _:         # 我发现我终端里“A”都算作1宽
            return 1

def displayWidth_str(string:str) -> int:
    return sum(displayWidth_ch(ch) for ch in string)

# 没做好
def cut(string:str, start, end) -> str:
    out = []
    w = 0
    for ch in string:
        w += displayWidth_ch(ch)
        if w >= end:
            return "".join(out)
    return string

def rowing(string, limit=100) -> list[str]:
    rows = []
    arow = []
    w = 0
    for ch in string:
        chw = displayWidth_ch(ch)
        if ch == "\n":
            rows.append("".join(arow))
            arow.clear()
            w = 0
        elif w + chw > limit:
            rows.append("".join(arow))
            arow.clear()
            arow.append(ch)
            w = chw
        else:
            arow.append(ch)
            w += chw
    if arow != []:
        rows.append("".join(arow))
    return rows

def TerminalArea() -> Area:
    w, h = shutil.get_terminal_size()
    return Area(1, 1, h, w)

class Drawer:
    def __init__(self, out=sys.stdout) -> None:
        self.out = out
        self.resetArea()
        self.buffer:list[str] = []
        self.limit = self.area

    def resetArea(self) -> None:
        self.area = TerminalArea()

    @contextmanager
    def enterArea(self, area:Area):
        prev = self.limit
        self.limit = self.limit.clip(area)
        try:
            yield
        finally:
            self.limit = prev

    # 缓冲输出
    def write(self, string:str) -> None:
        self.buffer.append(string)        

    def flush(self) -> None:
        self.out.write("".join(self.buffer))
        self.out.flush()
        self.buffer.clear()

    def enter(self) -> None:
        self.write("\x1b[?1049h")
        self.flush()

    def exit(self) -> None:
        self.write("\x1b[?1049l")
        self.flush()

    def move(self, row:int, col:int) -> None:
        self.write(f"\x1b[{row};{col}H")

    def put(self, row:int, col:int, ch:str) -> None:
        if Point(row, col).isin(self.limit):
            self.move(row, col)
            self.write(ch)

    def draw(self, row:int, col:int, string:str, limit:int=100) -> None:
        c = col
        for ch in string:
            self.put(row, c, ch)
            c += displayWidth_ch(ch)

    def draws(self, area:Area, rows:list[str]):
        for r, arow in enumerate(rows, start=area.row):
            self.draw(r, area.col, arow)

    def clean(self) -> None:
        self.write("\x1b[2J")
