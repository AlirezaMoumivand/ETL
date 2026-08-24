import time

from etl_framework.core.execution_context import ExecutionContext


def test_execution_context_lifecycle() -> None:
    context = ExecutionContext(job_id="TEST_JOB", run_id="RUN-123")
    assert context.status == "PENDING"

    stage = context.get_stage("EXTRACT")
    assert stage.stage_name == "EXTRACT"
    assert stage.status == "PENDING"

    stage.start()
    assert stage.status == "RUNNING"

    time.sleep(0.01)
    stage.complete(records_in=100, records_out=90, records_rejected=10)

    assert stage.status == "SUCCESS"
    assert stage.records_in == 100
    assert stage.records_rejected == 10
    assert stage.duration_ms > 0
