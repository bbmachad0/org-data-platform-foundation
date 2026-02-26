# dp_foundation - Data Platform Foundation Library.
#
# Enterprise package layout:
#   dp_foundation.spark     - SparkSession factory
#   dp_foundation.io        - DataFrame readers & writers
#   dp_foundation.iceberg   - Iceberg DDL helpers & maintenance
#   dp_foundation.config    - Runtime configuration resolver
#   dp_foundation.logging   - Structured logging
#   dp_foundation.quality   - Data quality checks

__version__ = "1.0.0"

import dp_foundation.config.args  # noqa: F401, I001  # must be first - bridges --KEY value argv to env vars

from dp_foundation.config.settings import get_config  # noqa: F401
from dp_foundation.logging.logger import get_logger  # noqa: F401
from dp_foundation.spark.session import get_spark  # noqa: F401
