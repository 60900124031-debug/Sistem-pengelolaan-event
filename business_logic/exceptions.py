class DomainError(Exception):
    status_code = 400


class InvalidEventError(DomainError):
    pass


class NotFoundError(DomainError):
    status_code = 404


class QuotaExceededError(DomainError):
    status_code = 409


class DuplicateRegistrationError(DomainError):
    status_code = 409


class EventInUseError(DomainError):
    status_code = 409


class CheckInError(DomainError):
    status_code = 409


class PriceError(DomainError):
    status_code = 503


class ScheduleConflictError(DomainError):
    status_code = 409
