from .data import Area, Box, Sizing
from .style import BorderStyle, SINGLE
from .out import displayWidth_ch, displayWidth_str, rowing, Drawer
from .layout import Layout, NoneLayout, Vflow
from .event import Event, EventSource, EventListener, EventBroadcast


class Element(EventListener):
    def __init__(self, x:int, y:int, w:int, h:int):
        self.x = x
        self.y = y 
        self.w = w
        self.h = h
        self.size = Sizing.FIXED

    @property
    def area(self) -> Area:
        return Area(self.x, self.y, self.w, self.h)

    @area.setter
    def area(self, value:Area):
        self.x = value.x
        self.y = value.y
        self.w = value.w
        self.h = value.h

    def draw(self, out:Drawer):
        pass

    def lay(self, area:Area):
        self.area = area

    def setSize(self, w:int, h:int):
        self.w = w
        self.h = h

    def measure(self) -> Box:
        return Box(w=self.w, h=self.h, size=self.size)


class  Container(Element):
    def __init__(self, x: int, y: int, w: int, h: int):
        super().__init__(x, y, w, h)
        self.elements: list[Element] = []
        self.layout:Layout = Vflow()

    def add(self, element:Element):
        self.elements.append(element)

    def draw(self, out: Drawer):
        for element in self.elements:
            with out.enterArea(element.area):   # 由父件进入子件区域
                element.draw(out)

    def lay(self, area: Area):
        super().lay(area)
        if isinstance(self.layout, NoneLayout):
            areas = [element.area for element in self.elements]
        else:
            boxes = [element.measure() for element in self.elements]
            areas = self.layout.allocate(self.area, boxes)
        for element, child in zip(self.elements, areas):
            element.lay(child)
    

# 估计还要做对齐标志，但管不了这么多了
class Text(Element):
    def __init__(self, text=""):
        super().__init__(0, 0, 0, 0)
        self.setText(text)

    def setText(self, text:str):
        self.texts = rowing(text)
        self.setSize(max((displayWidth_str(arow) for arow in self.texts), default=0), len(self.texts))

    def draw(self, out: Drawer):
        out.draws(self.area, self.texts)


# 为窗口设计的边框
class Border(Element):

    def __init__(self, x: int, y: int, w: int, h: int):
        super().__init__(x, y, w, h)
        self.setStyle(SINGLE)

    def setStyle(self, style:BorderStyle):
        self.style = style
        self.setSize(self.w, self.h)


    def setSize(self, w: int, h: int):
        super().setSize(w, h)
        b = self.style
        self.border = [b.tl + b.h * (self.w - 2) + b.tr]
        self.border.extend([b.v + " " * (self.w - 2) + b.v] * (self.h - 2))
        self.border.append(b.bl + b.h * (self.w - 2) + b.br)

    def lay(self, area: Area):
        self.setSize(area.w, area.h)
        return super().lay(area)

    def draw(self, out: Drawer):
        out.draws(self.area, self.border)


class Window(Element):
    def __init__(self, x: int=1, y: int=1, w: int=32, h: int=16, name:str="New window"):
        super().__init__(x, y, w, h)
        self.border = Border(x, y, w, h)
        self.titel = Text(name)
        self.titel.lay(Area(self.x + 1, self.y, self.w - 2, 1))
        self.panel = Container(**self.panelArea.unpack())

    def setLayout(self, layout:Layout):
        self.panel.layout = layout

    @property
    def panelArea(self) -> Area:
        return Area(self.x + 1, self.y + 1, self.w - 2, self.h - 2)

    def draw(self, out: Drawer):
        self.border.draw(out)
        self.titel.draw(out)
        with out.enterArea(self.panelArea):
            self.panel.draw(out)

    def add(self, element:Element):
        self.panel.add(element)

    def lay(self, area: Area):
        self.area = area
        self.border.lay(Area(**self.area.unpack()))
        self.titel.lay(Area(self.x + 1, self.y, self.w - 2, 1))
        self.panel.lay(self.panelArea)

    def setTitel(self, text):
        self.titel.setText(text)
