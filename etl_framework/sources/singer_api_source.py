# etl_project/etl_framework/sources/singer_api_source.py
import requests
from typing import Iterator, Dict, Any
from etl_framework.core.interfaces import Source
from etl_framework.core.singer_protocol import format_schema_message, format_record_message, format_state_message
from etl_framework.core.exceptions import ExtractionError, SourceConnectionError

class ProtocolAPISource(Source):
    def __init__(self, config: Dict[str, Any]):
        self.url = config["url"]
        self.stream_name = config.get("stream_name", "api_stream")
        self.schema = config["schema"]
        self.key_properties = config.get("key_properties", [])
        self.data_path = config.get("data_path")

    def read(self, query: str) -> Iterator[str]:
        yield format_schema_message(self.stream_name, self.schema, self.key_properties)

        try:
            total_records = int(query)
        except ValueError:
            raise ExtractionError("Query must be an integer.")

        records_fetched = 0
        while records_fetched < total_records:
            try:
                response = requests.get(self.url, params={"results": 5000}, timeout=10)
                response.raise_for_status()
            except requests.RequestException as exc:
                raise SourceConnectionError(f"API connection failed: {self.url}") from exc

            data = response.json()
            if self.data_path:
                for key in self.data_path.split("."):
                    data = data.get(key, {})

            if not isinstance(data, list):
                raise ExtractionError("Payload data path must resolve to a list.")

            for row in data:
                if records_fetched >= total_records:
                    break
                yield format_record_message(self.stream_name, row)
                records_fetched += 1
                
        yield format_state_message({"bookmarks": {self.stream_name: {"records_fetched": records_fetched}}})