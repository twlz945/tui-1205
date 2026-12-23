import msvcrt
from .event import EventSource, Event

class KeyEvent(Event):
    arg: str

class KeyMonitor(EventSource):
    