import json

import etl_framework.core.transformers

# Ensure modules are loaded so the decorators execute and register themselves
import etl_framework.sources.singer_api_source
import etl_framework.targets.protocol_csv_target  # noqa: F401
from etl_framework.core.interfaces import ComponentFactory
from etl_framework.core.pipeline import ETLPipeline


def main() -> None:
    with open("config/config_integration.json", "r") as config_file:
        config = json.load(config_file)

    # Instantiate using the factory!
    source = ComponentFactory.get_source("protocol_api_source", config)
    transformer = ComponentFactory.get_transformer("schema_enforcer")
    target = ComponentFactory.get_target("protocol_csv_target", output_directory="./output")

    pipeline = ETLPipeline(source=source, transformers=[transformer], target=target)

    pipeline.run(query="10")


if __name__ == "__main__":
    main()
