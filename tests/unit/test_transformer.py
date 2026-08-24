# tests/unit/test_transformer.py
import json

from etl_framework.core.transformers import ProtocolSchemaEnforcer


def test_transformer_preserves_protocol_and_processes_records() -> None:
    # Arrange
    transformer = ProtocolSchemaEnforcer()
    input_stream = iter(
        [
            json.dumps({"type": "SCHEMA", "stream": "test", "schema": {}}),
            json.dumps({"type": "RECORD", "stream": "test", "record": {"id": 1, "dirty": "  val  "}}),
            json.dumps({"type": "STATE", "value": {"progress": 1}}),
        ]
    )

    # Act
    output_stream = list(transformer.transform(input_stream))

    # Assert
    assert len(output_stream) == 3
    assert json.loads(output_stream[0])["type"] == "SCHEMA"
    assert json.loads(output_stream[2])["type"] == "STATE"

    record_msg = json.loads(output_stream[1])
    assert record_msg["type"] == "RECORD"
    assert record_msg["record"]["id"] == 1
