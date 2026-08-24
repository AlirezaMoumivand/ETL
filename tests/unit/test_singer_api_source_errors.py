from unittest.mock import MagicMock, patch

import pytest
import requests

from etl_framework.core.exceptions import ExtractionError, SourceConnectionError
from etl_framework.sources.singer_api_source import ProtocolAPISource


def test_protocol_api_source_invalid_query() -> None:
    source = ProtocolAPISource({"url": "http://mock", "schema": {}})
    with pytest.raises(ExtractionError, match="Query must be an integer."):
        list(source.read("invalid_string"))


@patch("requests.get")
def test_protocol_api_source_connection_error(mock_get: MagicMock) -> None:
    mock_get.side_effect = requests.RequestException("Timeout")
    source = ProtocolAPISource({"url": "http://mock", "schema": {}})
    with pytest.raises(SourceConnectionError):
        list(source.read("1"))


@patch("requests.get")
def test_protocol_api_source_invalid_payload(mock_get: MagicMock) -> None:
    mock_get.return_value.json.return_value = {"results": "not_a_list"}
    mock_get.return_value.raise_for_status.return_value = None

    source = ProtocolAPISource({"url": "http://mock", "schema": {}, "data_path": "results"})
    with pytest.raises(ExtractionError, match="Payload data path must resolve to a list."):
        list(source.read("1"))
