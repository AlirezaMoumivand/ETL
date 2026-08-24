# etl_project/etl_framework/core/interfaces.py
from abc import ABC, abstractmethod
from typing import Iterator

class Source(ABC):
    @abstractmethod
    def read(self, query: str) -> Iterator[str]:
        pass

class Target(ABC):
    @abstractmethod
    def write(self, stream_data: Iterator[str]) -> None:
        pass

class Transformer(ABC):
    @abstractmethod
    def transform(self, stream_data: Iterator[str]) -> Iterator[str]:
        pass