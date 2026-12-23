from dataclasses import dataclass
import queue


event_queue = queue.Queue(1000)


@dataclass(frozen=True)
class Event:
    source: "EventSource"
    arg: object



# 十分简单的点对点传递，但通过组合与合适的设计，仍然可用
class EventSource:
    def __init__(self) -> None:
        self.listeners:list[EventListener] = []

    def addListener(self, listener:EventListener):
        if listener not in self.listeners:
            self.listeners.append(listener)

    
    def push(self, arg):
        e = Event(self, arg)
        for listener in self.listeners:
            listener.handle(e)



#但是补一个全局广播还是很有学习意义的
class EventBroadcast(EventSource):
    def push(self, arg):
        e = Event(self, arg)
        for listener in self.listeners:
            listener.handle(e)
        event_queue.put(e)



class EventListener:
    def handle(self, event:Event):
        pass