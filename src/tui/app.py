from .out import Drawer
from .element import Element, Container
from .layout import NoneLayout

class App:
    def __init__(self) -> None:
        self.out = Drawer()
        self.root = Container(**self.out.area.unpack())
        self.root.layout = NoneLayout()
        

    def __enter__(self) -> App:
        self.out.enter()
        return self

    def __exit__(self, exc_type, exc, tb):
        self.out.exit()

    def add(self, element:Element) -> None:
        self.root.add(element)

    def flush(self) -> None:
        self.root.lay(self.out.area)
        self.out.clean()
        self.root.draw(self.out)
        self.out.flush()
    
    
     
    
    
