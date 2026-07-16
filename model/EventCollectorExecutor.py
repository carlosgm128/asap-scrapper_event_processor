from collections.abc import Callable

from model import EventExecutorABC
from model import Event

class EventCollectorExecutor:
    @staticmethod
    def _find_handler_class(event_type: str) -> Callable:
        """return the handler class by its name to process events"""
        sub_classes = EventExecutorABC.__subclasses__()
        print(f"subclasses found: {len(sub_classes)}")
        for _sub in sub_classes:
            if _sub.who_am_i(_sub) == event_type:
                return _sub

        raise ValueError(f"Event type {event_type} not found")

    def dispatch_event(self, event: Event):
        etype = event.event_type
        # data = event.event_message
        try:
            print(f"event type: {etype}")
            handler_class = self._find_handler_class(etype)
            handler_instance = handler_class()
            handler_instance.process_event({})
        except ValueError as e:
            print(f"Event type {etype} not found")
