# tests/unit/test_target.py
import json
import os
import pathlib

from etl_framework.targets.protocol_csv_target import ProtocolCSVTarget


def test_protocol_csv_target_writes_to_disk(tmp_path: pathlib.Path) -> None:
    target = ProtocolCSVTarget(output_directory=str(tmp_path))
    input_stream = iter(
        [
            json.dumps({"type": "SCHEMA", "stream": "users", "schema": {"properties": {"id": {}}}}),
            json.dumps({"type": "RECORD", "stream": "users", "record": {"id": 1}}),
            json.dumps({"type": "RECORD", "stream": "users", "record": {"id": 2}}),
            json.dumps({"type": "STATE", "value": {"bookmarks": {"users": 2}}}),
        ]
    )

    target.write(input_stream)

    csv_file = os.path.join(tmp_path, "users.csv")
    state_file = os.path.join(tmp_path, "state.json")

    assert os.path.exists(csv_file)
    assert os.path.exists(state_file)

    with open(csv_file, "r") as f:
        lines = f.readlines()
        assert len(lines) == 3
        assert lines[0].strip() == "id"
        assert lines[1].strip() == "1"
