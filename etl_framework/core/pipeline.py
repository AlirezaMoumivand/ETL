# etl_project/etl_framework/core/pipeline.py
from typing import List
from etl_framework.core.interfaces import Source, Target, Transformer

class ETLPipeline:
    def __init__(self, source: Source, transformers: List[Transformer], target: Target):
        self.source = source
        self.transformers = transformers
        self.target = target

    def run(self, query: str) -> None:
        stream = self.source.read(query)
        for transformer in self.transformers:
            stream = transformer.transform(stream)
        self.target.write(stream)