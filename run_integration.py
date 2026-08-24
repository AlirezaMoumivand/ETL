import json
from etl_framework.core.pipeline import ETLPipeline
from etl_framework.sources.singer_api_source import ProtocolAPISource
from etl_framework.core.transformers import ProtocolSchemaEnforcer
from etl_framework.targets.protocol_csv_target import ProtocolCSVTarget

def main() -> None:
    with open("config/config_integration.json", "r") as config_file:
        config = json.load(config_file)

    source = ProtocolAPISource(config)
    transformer = ProtocolSchemaEnforcer()
    target = ProtocolCSVTarget(output_directory="./output")

    pipeline = ETLPipeline(
        source=source,
        transformers=[transformer],
        target=target
    )

    pipeline.run(query="10")

if __name__ == "__main__":
    main()
