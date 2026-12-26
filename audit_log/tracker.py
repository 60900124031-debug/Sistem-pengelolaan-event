from collections import Counter, defaultdict

from audit_log.interfaces import ILogTracker, LogEntry


class MemoryLogTracker(ILogTracker):
    def __init__(self):
        self._status_counter = Counter({200: 0, 404: 0, 500: 0})
        self._endpoints = defaultdict(list)
        self._unique_ips = set()

    def record_log(self, entry: LogEntry):
        self._status_counter[entry.status_code] += 1
        self._endpoints[entry.status_code].append(entry.endpoint)
        self._unique_ips.add(entry.ip_address)

    def get_frequency_by_status(self):
        return dict(self._status_counter)

    def get_summary(self):
        return {
            "total_request": sum(self._status_counter.values()),
            "jumlah_per_status": self.get_frequency_by_status(),
            "endpoint_per_status": dict(self._endpoints),
            "jumlah_ip_unik": len(self._unique_ips),
        }