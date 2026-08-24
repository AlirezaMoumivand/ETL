# etl_project/etl_framework/core/execution_context.py
import time
from dataclasses import dataclass, field
from typing import Dict

@dataclass
class StageMetadata:
    stage_name: str
    run_id: str
    status: str = "PENDING"
    records_in: int = 0
    records_out: int = 0
    records_rejected: int = 0
    duration_ms: int = 0
    _start_time: float = field(init=False, repr=False, default=0.0)

    def start(self) -> None:
        self.status = "RUNNING"
        self._start_time = time.time()

    def complete(self, records_in: int, records_out: int, records_rejected: int = 0, status: str = "SUCCESS") -> None:
        self.records_in = records_in
        self.records_out = records_out
        self.records_rejected = records_rejected
        self.status = status
        self.duration_ms = int((time.time() - self._start_time) * 1000)

@dataclass
class ExecutionContext:
    job_id: str
    run_id: str
    status: str = "PENDING"
    error_count: int = 0
    stages: Dict[str, StageMetadata] = field(default_factory=dict)

    def get_stage(self, stage_name: str) -> StageMetadata:
        if stage_name not in self.stages:
            self.stages[stage_name] = StageMetadata(stage_name=stage_name, run_id=self.run_id)
        return self.stages[stage_name]