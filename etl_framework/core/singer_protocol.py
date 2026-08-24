# etl_project/etl_framework/core/singer_protocol.py
import json
from typing import Any


def format_schema_message(stream: str, schema: dict[str, Any], key_properties: list[str]) -> str:
    return json.dumps({"type": "SCHEMA", "stream": stream, "schema": schema, "key_properties": key_properties})


def format_record_message(stream: str, record: dict[str, Any]) -> str:
    return json.dumps({"type": "RECORD", "stream": stream, "record": record})


def format_state_message(value: dict[str, Any]) -> str:
    return json.dumps({"type": "STATE", "value": value})
