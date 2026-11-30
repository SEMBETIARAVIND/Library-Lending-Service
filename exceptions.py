
class NoCopyAvailableError(Exception):
    """Raised when no copies of a book are available."""
    pass


class LoanNotFoundError(Exception):
    """Raised when the requested loan does not exist."""
    pass


class LoanAlreadyReturnedError(Exception):
    """Raised when someone tries to return an already returned loan."""
    pass
