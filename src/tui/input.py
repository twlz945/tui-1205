import msvcrt
from .event import Event, EventSource

class KeyEvent(Event):
    arg: str



class KeyMonitor(EventSource):
   
    def getch(self) -> str:
       match msvcrt.getch():
           case 0b10: