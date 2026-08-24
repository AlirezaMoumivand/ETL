from collections.abc import Iterator

import pytest

from etl_framework.core.interfaces import ComponentFactory, Source, Target, Transformer


def test_factory_registration() -> None:
    @ComponentFactory.register_source("mock_source")
    class MockSource(Source):
        def read(self, query: str) -> Iterator[str]:
            yield ""

    @ComponentFactory.register_target("mock_target")
    class MockTarget(Target):
        def write(self, stream_data: Iterator[str]) -> None:
            pass

    @ComponentFactory.register_transformer("mock_transformer")
    class MockTransformer(Transformer):
        def transform(self, stream_data: Iterator[str]) -> Iterator[str]:
            yield ""

    assert isinstance(ComponentFactory.get_source("mock_source"), MockSource)
    assert isinstance(ComponentFactory.get_target("mock_target"), MockTarget)
    assert isinstance(ComponentFactory.get_transformer("mock_transformer"), MockTransformer)


def test_factory_missing_components() -> None:
    with pytest.raises(ValueError, match="is not registered"):
        ComponentFactory.get_source("unregistered_source")
    with pytest.raises(ValueError, match="is not registered"):
        ComponentFactory.get_target("unregistered_target")
    with pytest.raises(ValueError, match="is not registered"):
        ComponentFactory.get_transformer("unregistered_transformer")
