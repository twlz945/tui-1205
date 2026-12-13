from .data import Area, Box, Sizing
from .style import BorderStyle, SINGLE
from .out import displayWidth_ch, displayWidth_str, rowing, Drawer
from .layout import Layout, NoneLayout

class Element:
    def __init__(self, area:Area):
        self.area = area
        self.size = Sizing.FIXED

    def draw(self, out:Drawer):
        pass

    def lay(self, area:Area):
        self.area = area

    def setSize(self, h:int, w:int):
        self.area.h = h
        self.area.w = w

    def measure(self) -> Box:
        return Box(self.area.h, self.area.w, self.size)

class  Container(Element):
    def __init__(self, area: Area):
        super().__init__(area)
        self.elements: list[Element] = []
        self.layout = NoneLayout()

    def add(self, element:Element):
        self.elements.append(element)

    def draw(self, out: Drawer):
        for element in self.elements:
            with out.enterArea(element.area):
                element.draw(out)

    def lay(self, area: Area):
        return super().lay(area)
        for element in self.elements:...
            
    
# 估计还要做对齐标志，但管不了这么多了
class Text(Element):
    def __init__(self, text:str):
        self.area = Area(0, 0, 0, 0)
        self.setText(text)

    def setText(self, text:str):
        self.texts = rowing(text)
        self.setSize(len(self.texts), max(displayWidth_str(arow) for arow in self.texts))

    def draw(self, out: Drawer):
        out.draws(self.area, self.texts)


# 为窗口设计的边框
class Border(Element):

    def __init__(self, area: Area):
        super().__init__(area)
        self.setStyle(SINGLE)

    def setStyle(self, style:BorderStyle):
        self.style = style
        self.setSize(self.area.h, self.area.w)


    def setSize(self, h: int, w: int):
        super().setSize(h, w)
        b = self.style
        self.border = [b.tl + b.h * (self.area.w - 2) + b.tr]
        self.border.extend([b.v + " " * (self.area.w - 2) + b.v] * (self.area.h - 2))
        self.border.append(b.bl + b.h * (self.area.w - 2) + b.br)

    def draw(self, out: Drawer):
        r = self.area.row
        out.draws(self.area, self.border)

