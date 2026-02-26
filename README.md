# Data Platform Foundation

> Shared Python library for AWS Glue Spark jobs across all Data Mesh domain repositories.

[![Python](https://img.shields.io/badge/python-3.11-blue.svg)](https://www.python.org/)
[![Spark](https://img.shields.io/badge/spark-3.5-orange.svg)](https://spark.apache.org/)
[![License](https://img.shields.io/badge/license-Proprietary-red.svg)](LICENSE)

---

## Overview

`data-platform-foundation` (import as `dp_foundation`) is the foundational library used by all
domain repositories in the AWS Data Mesh architecture. It provides environment-agnostic abstractions
for Spark session management, configuration resolution, I/O operations, Iceberg DDL, structured
logging, and data quality checks.

## Package Structure

```
dp_foundation/
├── __init__.py           # Package version, top-level convenience imports
├── config/
│   ├── args.py           # Bridges Glue --KEY value argv to env vars
│   └── settings.py       # Runtime config resolver (env vars → domain.json → defaults)
├── spark/
│   └── session.py        # SparkSession factory (local ↔ Glue)
├── io/
│   ├── readers.py        # Iceberg / Parquet / CSV / JSON readers
│   └── writers.py        # Iceberg / Parquet writers + MERGE INTO
├── iceberg/
│   └── catalog.py        # DDL helpers, compaction, snapshot management
├── logging/
│   └── logger.py         # Structured logging (JSON or text)
└── quality/
    └── checks.py         # Fluent data quality assertion framework
```

## Installation

### From GitHub Releases (recommended for domain repos)

```bash
pip install data-platform-foundation@https://github.com/ORG/org-data-platform-foundation/releases/download/v1.0.0/data_platform_foundation-1.0.0-py3-none-any.whl
```

### For development

```bash
git clone https://github.com/ORG/org-data-platform-foundation.git
cd org-data-platform-foundation
pip install -e ".[dev]"
```

## Usage in Glue Jobs

```python
from dp_foundation.spark.session import get_spark
from dp_foundation.config.settings import get_config
from dp_foundation.io.readers import read_iceberg
from dp_foundation.io.writers import write_iceberg
from dp_foundation.logging.logger import get_logger

spark = get_spark(app_name="my-domain-my-job")
cfg = get_config()
log = get_logger(__name__)

df = read_iceberg(spark, f"glue_catalog.{cfg['iceberg_database_refined']}.orders")
write_iceberg(df, f"glue_catalog.{cfg['iceberg_database_curated']}.orders", mode="append")
```

## AWS Glue Integration

The library wheel is uploaded to each domain's S3 artifacts bucket and referenced via
`--extra-py-files` in the Glue job Terraform configuration:

```hcl
extra_py_files = "s3://${artifacts_bucket}/wheels/data_platform_foundation-1.0.0-py3-none-any.whl"
```

## Development

```bash
make install    # Install in editable mode
make test       # Run tests with coverage
make lint       # Run ruff linter
make typecheck  # Run mypy
make build      # Build wheel
```

## Versioning

This library follows [Semantic Versioning](https://semver.org/). Releases are triggered by
pushing a Git tag (e.g., `v1.0.0`). The CI/CD pipeline builds the wheel and attaches it to
the GitHub Release.

## Contributing

1. Create a feature branch from `main`
2. Make changes and add tests
3. Run `make lint && make test`
4. Open a Pull Request
