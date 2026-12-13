from .data import Area

from .out import displayWidth_ch, displayWidth_str, rowing, Drawer
from .layout import Layout, NoneLayout

class Element:
    def __init__(self, area:Area) -> None:
        self.area = area

    def draw(self, out:Drawer) -> None:
        pass

    def lay(self, area:Area) -> None:
        self.area = area

    def setSize(self, h:int, w:int) -> None:
        self.area.h = h
        self.area.w = w

class  Container(Element):
    def __init__(self, area: Area) -> None:
        super().__init__(area)
        self.elements: list[Element] = []
        self.layout = NoneLayout()

    def add(self, element:Element) -> None:
        self.elements.append(element)

    def draw(self, out: Drawer) -> None:
        for element in self.elements:
            with out.enterArea(element.area):
                element.draw(out)

    def lay(self, area: Area) -> None:
        return super().lay(area)
        for element in self.elements:...
            
    
# 估计还要做对齐标志，但管不了这么多了
class Text(Element):
    def __init__(self, text:str):
        self.area = Area(0, 0, 0, 0)
        self.setText(text)

    def setText(self, text:str) -> None:
        self.texts = rowing(text)
        self.setSize(len(self.texts), max(displayWidth_str(arow) for arow in self.texts))

    def draw(self, out: Drawer) -> None:
        for r, arow in enumerate(self.texts):
            out.draw(Area(self.area.row + r, self.area.col, 1, self.area.w), arow)