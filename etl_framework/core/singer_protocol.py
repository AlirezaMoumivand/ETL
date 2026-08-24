# etl_project/etl_framework/core/singer_protocol.py
import json
from typing import Any, Dict, List

def format_schema_message(stream: str, schema: Dict[str, Any], key_properties: List[str]) -> str:
    return json.dumps({
        "type": "SCHEMA",
        "stream": stream,
        "schema": schema,
        "key_properties": key_properties
    })

def format_record_message(stream: str, record: Dict[str, Any]) -> str:
    return json.dumps({
        "type": "RECORD",
        "stream": stream,
        "record": record
    })

def format_state_message(value: Dict[str, Any]) -> str:
    return json.dumps({
        "type": "STATE",
        "value": value
    })