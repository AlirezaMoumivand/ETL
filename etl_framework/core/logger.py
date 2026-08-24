# etl_project/etl_framework/core/logger.py
import json
import logging
from datetime import datetime, timezone
from typing import Any, Dict

class ETLJSONFormatter(logging.Formatter):
    """Formatter for structured JSON logging."""
    def format(self, record: logging.LogRecord) -> str:
        log_obj: Dict[str, Any] = {
            "timestamp": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
            "level": record.levelname,
            "message": record.getMessage()
        }
        if hasattr(record, "custom_fields"):
            log_obj.update(record.custom_fields)
        return json.dumps(log_obj)

def get_logger(service_name: str = "etl-engine") -> logging.Logger:
    logger = logging.getLogger(service_name)
    if not logger.handlers:
        handler = logging.StreamHandler()
        handler.setFormatter(ETLJSONFormatter())
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
    return logger

def log_event(logger: logging.Logger, level: int, event: str, run_id: str, **kwargs: Any) -> None:
    """
    Log structured events ensuring required fields are present.
    Do not log raw PII, passwords, or secrets.
    """
    custom_fields = {"event": event, "run_id": run_id, **kwargs}
    logger.log(level, event, extra={"custom_fields": custom_fields})