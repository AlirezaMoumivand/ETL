# tests/unit/test_pipeline.py
from typing import Iterator, List
from etl_framework.core.pipeline import ETLPipeline
from etl_framework.core.interfaces import Source, Target, Transformer

class MockSource(Source):
    def read(self, query: str) -> Iterator[str]:
        yield "mock_data"

class MockTransformer(Transformer):
    def transform(self, stream_data: Iterator[str]) -> Iterator[str]:
        for item in stream_data:
            yield f"{item}_transformed"

class MockTarget(Target):
    def __init__(self) -> None:
        self.result: List[str] = []
        
    def write(self, stream_data: Iterator[str]) -> None:
        self.result.extend(list(stream_data))

def test_pipeline_execution() -> None:
    source = MockSource()
    transformer = MockTransformer()
    target = MockTarget()
    
    pipeline = ETLPipeline(source=source, transformers=[transformer], target=target)
    pipeline.run(query="1")
    
    assert target.result == ["mock_data_transformed"]