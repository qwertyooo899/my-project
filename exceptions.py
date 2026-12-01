class LibraryError(Exception): pass
class BookNotAvailableError(LibraryError): pass
class ReaderLimitError(LibraryError): pass
class BookNotFoundError(LibraryError): pass
class ReaderNotFoundError(LibraryError): pass
class LoanNotFoundError(LibraryError): pass
