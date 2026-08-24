# tests/unit/test_source.py
import json
from unittest.mock import MagicMock, patch

from etl_framework.sources.singer_api_source import ProtocolAPISource


@patch("requests.get")
def test_protocol_api_source_yields_schema_records_and_state(mock_get: MagicMock) -> None:
    # Arrange
    mock_get.return_value.json.return_value = {"results": [{"email": "test@domain.com", "phone": "12345"}]}
    mock_get.return_value.raise_for_status.return_value = None

    config = {
        "url": "http://mock.api",
        "stream_name": "users",
        "schema": {"properties": {"email": {"type": "string"}, "phone": {"type": "string"}}},
        "data_path": "results",
    }
    source = ProtocolAPISource(config)

    # Act
    stream = list(source.read(query="1"))

    # Assert
    assert len(stream) == 3

    schema_msg = json.loads(stream[0])
    assert schema_msg["type"] == "SCHEMA"
    assert schema_msg["stream"] == "users"

    record_msg = json.loads(stream[1])
    assert record_msg["type"] == "RECORD"
    assert record_msg["record"]["email"] == "test@domain.com"

    state_msg = json.loads(stream[2])
    assert state_msg["type"] == "STATE"
    assert state_msg["value"]["bookmarks"]["users"]["records_fetched"] == 1
