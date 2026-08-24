# Python ETL Engineering Framework

## Architecture Overview

The framework operates on a stream-based data integration model derived from the Singer JSON protocol. The system passes data continuously through memory using Python generators, eliminating batch-processing memory constraints. Component communication is strictly typed using three JSON message formats: `SCHEMA` (defines data structure), `RECORD` (contains row data), and `STATE` (persists extraction checkpoints).

## Directory Structure

```text
.
├── config/
│   └── config_integration.json
├── etl_framework/
│   ├── __init__.py
│   ├── core/
│   │   ├── __init__.py
│   │   ├── exceptions.py
│   │   ├── execution_context.pyInterfaces (etl_framework/core/interfaces.py)
│   │   ├── interfaces.py
│   │   ├── logger.py
│   │   ├── pipeline.py
│   │   ├── singer_protocol.py
│   │   └── transformers.py
│   ├── security/
│   │   └── __init__.py
│   ├── sources/
│   │   ├── __init__.py
│   │   └── singer_api_source.py
│   └── targets/
│       ├── __init__.py
│       └── protocol_csv_target.py
├── tests/
│   ├── __init__.py
│   └── unit/
│       ├── __init__.py
│       ├── test_execution_context.py
│       ├── test_logger.py
│       ├── test_pipeline.py
│       ├── test_singer_api_source_errors.py
│       ├── test_source.py
│       ├── test_target.py
│       └── test_transformInterfaces (etl_framework/core/interfaces.py)er.py
├── pyproject.toml
└── run_integration.py
```

## Core Components

### Interfaces (`etl_framework/core/interfaces.py`)
* `Source`: Abstract base class requiring the `read(query: str) -> Iterator[str]` method.
* `Transformer`: Abstract base class requiring the `transform(stream_data: Iterator[str]) -> Iterator[str]` method.
* `Target`: Abstract base class requiring the `write(stream_data: Iterator[str]) -> None` method.

### Protocol Formatting (`etl_framework/core/singer_protocol.py`)
* Provides static functions (`format_schema_message`, `format_record_message`, `format_state_message`) to enforce strict JSON serialization according to the stream architecture.

### Pipeline Orchestration (`etl_framework/core/pipeline.py`)
* `ETLPipeline`: Connects the input, transformation, and output streams. Links the `Source` generator to the `Target` consumer, sequentially piping data through the provided `Transformer` array. Enforces execution context tracking.

### Error Handling (`etl_framework/core/exceptions.py`)
* Implements a dedicated hierarchical exception structure rooted in `ETLException`.
* Categorizes errors into connection, extraction, transformation, and load failures to isolate failure tracing and distinguish retryable from non-retryable events.

### Source Integration (`etl_framework/sources/singer_api_source.py`)
* `ProtocolAPISource`: Implements REST API pagination. Yields a `SCHEMA` message upon initialization, queries the endpoint, parses designated JSON paths, yields sequential `RECORD` messages, and concludes with a `STATE` message containing the bookmark of fetched records.

### Transformation (`etl_framework/core/transformers.py`)
* `ProtocolSchemaEnforcer`: Consumes the generator stream. Passes `SCHEMA` and `STATE` messages unmodified. Intercepts `RECORD` messages to apply schema enforcement and type checking logic before yielding the mutated string.

### Target Loader (`etl_framework/targets/protocol_csv_target.py`)
* `ProtocolCSVTarget`: Consumes the final stream. Dynamically maps physical file handles upon receiving `SCHEMA` messages. Appends data directly to disk upon receiving `RECORD` messages. Writes pagination bookmarks to `state.json` upon receiving `STATE` messages.

## Usage Guide

### 1. Define Execution Configuration
Create a JSON configuration file in the `config/` directory mapping the target API parameters and the expected schema representation.

File: `config/config_integration.json`
```json
{
  "url": "[https://randomuser.me/api/](https://randomuser.me/api/)",
  "stream_name": "random_users",
  "data_path": "results",
  "schema": {
    "properties": {
      "gender": {"type": "string"},
      "email": {"type": "string"},
      "phone": {"type": "string"},
      "nat": {"type": "string"}
    }
  }
}
```

### 2. Implement Execution Script
Create a script in the root directory to instantiate and run the pipeline logic.

File: `run_integration.py`
```python
import json
from etl_framework.core.pipeline import ETLPipeline
from etl_framework.sources.singer_api_source import ProtocolAPISource
from etl_framework.core.transformers import ProtocolSchemaEnforcer
from etl_framework.targets.protocol_csv_target import ProtocolCSVTarget

def main() -> None:
    # Load configuration parameters
    with open("config/config_integration.json", "r") as config_file:
        config = json.load(config_file)

    # Instantiate framework components
    source = ProtocolAPISource(config)
    transformer = ProtocolSchemaEnforcer()
    target = ProtocolCSVTarget(output_directory="./output")

    # Orchestrate pipeline
    pipeline = ETLPipeline(
        source=source,
        transformers=[transformer],
        target=target
    )

    # Execute stream (query parameter defines total records to fetch)
    pipeline.run(query="10")

if __name__ == "__main__":
    main()
```

### 3. Execute Quality Gates
Run the validation toolchain prior to executing integration logic to ensure compliance with engineering standards.

```bash
# Format codebase
ruff format .

# Execute static analysis and auto-fix linting violations
ruff check . --fix

# Execute strict type checking
python -m mypy etl_framework/ tests/

# Execute unit test suite and calculate coverage
python -m pytest --cov=etl_framework tests/unit/
```

### 4. Execute Pipeline
Execute the root script to initiate the stream and verify output.

```bash
python run_integration.py
cat output/random_users.csv
```
