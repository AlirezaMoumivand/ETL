# etl_framework/targets/protocol_csv_target.py
import csv
import json
import os
from collections.abc import Iterator
from typing import IO, Any

from etl_framework.core.exceptions import LoadError
from etl_framework.core.interfaces import ComponentFactory, Target


@ComponentFactory.register_target("protocol_csv_target")
class ProtocolCSVTarget(Target):
    def __init__(self, output_directory: str) -> None:
        self.output_directory = output_directory
        os.makedirs(self.output_directory, exist_ok=True)
        self.file_handles: dict[str, IO[Any]] = {}
        self.writers: dict[str, Any] = {}

    def write(self, stream_data: Iterator[str]) -> None:
        try:
            for line in stream_data:
                msg = json.loads(line)
                msg_type = msg.get("type")

                if msg_type == "SCHEMA":
                    self._handle_schema(msg)
                elif msg_type == "RECORD":
                    self._handle_record(msg)
                elif msg_type == "STATE":
                    self._handle_state(msg)
        finally:
            for f in self.file_handles.values():
                f.close()

    def _handle_schema(self, msg: dict[str, Any]) -> None:
        stream = msg["stream"]
        schema = msg["schema"]
        file_path = os.path.join(self.output_directory, f"{stream}.csv")

        if stream not in self.file_handles:
            self.file_handles[stream] = open(file_path, "a", newline="", encoding="utf-8")  # noqa: SIM115
            headers = list(schema.get("properties", {}).keys())
            self.writers[stream] = csv.DictWriter(self.file_handles[stream], fieldnames=headers, extrasaction="ignore")
            if os.path.getsize(file_path) == 0:
                self.writers[stream].writeheader()

    def _handle_record(self, msg: dict[str, Any]) -> None:
        stream = msg["stream"]
        if stream in self.writers:
            try:
                self.writers[stream].writerow(msg["record"])
            except Exception as exc:
                raise LoadError(f"Row insertion failed for stream {stream}") from exc

    def _handle_state(self, msg: dict[str, Any]) -> None:
        state_file = os.path.join(self.output_directory, "state.json")
        with open(state_file, "w") as f:
            json.dump(msg["value"], f)
