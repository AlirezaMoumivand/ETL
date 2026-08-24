# tests/unit/test_logger.py
import json
import logging
from typing import Any
from etl_framework.core.logger import ETLJSONFormatter, get_logger, log_event

def test_etl_json_formatter() -> None:
    formatter = ETLJSONFormatter()
    record = logging.LogRecord(
        name="test", level=logging.INFO, pathname="", lineno=0,
        msg="test message", args=(), exc_info=None
    )
    record.custom_fields = {"run_id": "RUN-1", "event": "TEST_EVENT"}
    
    formatted = formatter.format(record)
    log_dict = json.loads(formatted)
    
    assert log_dict["level"] == "INFO"
    assert log_dict["message"] == "test message"
    assert log_dict["run_id"] == "RUN-1"
    assert log_dict["event"] == "TEST_EVENT"
    assert "timestamp" in log_dict

def test_log_event_execution(caplog: Any) -> None:
    logger = get_logger("test-service")
    with caplog.at_level(logging.INFO):
        log_event(logger, logging.INFO, "TEST_EVENT", "RUN-1", extra_param="value")
    
    assert "TEST_EVENT" in caplog.text