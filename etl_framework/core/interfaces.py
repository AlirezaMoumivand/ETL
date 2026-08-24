from abc import ABC, abstractmethod
from collections.abc import Callable, Iterator
from typing import Any, ClassVar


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

class ComponentFactory:
    """Registry and Factory for all ETL components."""

    _sources: ClassVar[dict[str, type[Source]]] = {}
    _targets: ClassVar[dict[str, type[Target]]] = {}
    _transformers: ClassVar[dict[str, type[Transformer]]] = {}

    @classmethod
    def register_source(cls, name: str) -> Callable[[type[Source]], type[Source]]:
        def wrapper(source_class: type[Source]) -> type[Source]:
            cls._sources[name] = source_class
            return source_class
        return wrapper

    @classmethod
    def register_target(cls, name: str) -> Callable[[type[Target]], type[Target]]:
        def wrapper(target_class: type[Target]) -> type[Target]:
            cls._targets[name] = target_class
            return target_class
        return wrapper

    @classmethod
    def register_transformer(cls, name: str) -> Callable[[type[Transformer]], type[Transformer]]:
        def wrapper(transformer_class: type[Transformer]) -> type[Transformer]:
            cls._transformers[name] = transformer_class
            return transformer_class
        return wrapper

    @classmethod
    def get_source(cls, name: str, *args: Any, **kwargs: Any) -> Source:
        if name not in cls._sources:
            raise ValueError(f"Source '{name}' is not registered.")
        return cls._sources[name](*args, **kwargs)

    @classmethod
    def get_target(cls, name: str, *args: Any, **kwargs: Any) -> Target:
        if name not in cls._targets:
            raise ValueError(f"Target '{name}' is not registered.")
        return cls._targets[name](*args, **kwargs)

    @classmethod
    def get_transformer(cls, name: str, *args: Any, **kwargs: Any) -> Transformer:
        if name not in cls._transformers:
            raise ValueError(f"Transformer '{name}' is not registered.")
        return cls._transformers[name](*args, **kwargs)
