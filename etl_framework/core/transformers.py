# etl_project/etl_framework/core/transformers.py
import json
from collections.abc import Iterator

from etl_framework.core.interfaces import ComponentFactory, Transformer


@ComponentFactory.register_transformer("schema_enforcer")
class ProtocolSchemaEnforcer(Transformer):
    def transform(self, stream_data: Iterator[str]) -> Iterator[str]:
        for line in stream_data:
            msg = json.loads(line)
            if msg.get("type") == "RECORD":
                # Execute schema enforcement or encryption on msg["record"]
                yield json.dumps(msg)
            else:
                yield line
