from abc import ABC, abstractmethod
from model.Event import Event

class EventExecutorABC(ABC):

    @abstractmethod
    def process_event(self, event_payload: Event):
        """
        logic of how to process the event
        :return:
        """
        pass


    @property
    @abstractmethod
    def who_am_i(self):
        """
        you must defime a name for the process you are going to automate
        :return: str name of the event to process
        """
        pass