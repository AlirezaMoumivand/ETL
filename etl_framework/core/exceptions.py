class ETLException(Exception):
    pass


class ConfigurationError(ETLException):
    pass


class ConnectionError(ETLException):
    pass


class SourceConnectionError(ConnectionError):
    pass


class TargetConnectionError(ConnectionError):
    pass


class ExtractionError(ETLException):
    pass


class TransformationError(ETLException):
    pass


class CleaningError(ETLException):
    pass


class DataQualityError(ETLException):
    pass


class EncryptionError(ETLException):
    pass


class SchemaError(ETLException):
    pass


class LoadError(ETLException):
    pass
