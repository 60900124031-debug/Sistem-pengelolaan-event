from abc import ABC, abstractmethod
from collections import namedtuple

LogEntry = namedtuple("LogEntry", ["ip_address", "endpoint", "status_code"])


class ILogTracker(ABC):
    @abstractmethod
    def record_log(self, entry: LogEntry):
        pass

    @abstractmethod
    def get_frequency_by_status(self):
        pass