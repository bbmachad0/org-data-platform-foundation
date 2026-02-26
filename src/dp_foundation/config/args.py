"""Bridge AWS Glue job arguments (sys.argv) to environment variables.

AWS Glue passes custom arguments as ``--KEY value`` pairs in ``sys.argv``.
This module parses them and sets them as OS environment variables so that
``settings.py`` and ``session.py`` can read them transparently via
``os.getenv()``.

Must be imported **before** ``settings.py``.  The import is wired
automatically through ``dp_foundation.__init__``.

Example
-------
A Glue job launched with ``default_arguments = {"--ENV": "dev"}`` will
have ``sys.argv`` containing ``["job.py", "--ENV", "dev"]``.  After
``bridge_glue_args()`` runs, ``os.getenv("ENV")`` returns ``"dev"``.

Only arguments that are **not** already present in the environment are
set, so explicit ``os.environ`` values always take precedence.
"""

from __future__ import annotations

import os
import sys

_GLUE_ARG_PREFIX = "--"


def bridge_glue_args() -> None:
    """Parse ``--KEY value`` pairs from *sys.argv* and set as env vars.

    Rules:
    1. Only tokens starting with ``--`` are considered keys.
    2. The subsequent token is taken as the value.
    3. A key is **never** overwritten if it already exists in
       ``os.environ`` (explicit env vars win).
    4. Keys with leading dashes stripped are used as env var names
       (e.g. ``--ENV`` → ``ENV``, ``--my_key`` → ``my_key``).
    """
    args = sys.argv[1:]
    i = 0
    while i < len(args):
        key = args[i]
        if key.startswith(_GLUE_ARG_PREFIX) and i + 1 < len(args):
            env_key = key.lstrip("-")
            value = args[i + 1]
            # Only set if not already in the environment
            if env_key not in os.environ:
                os.environ[env_key] = value
            i += 2
        else:
            i += 1


# Execute immediately on import so that downstream modules
# (settings, session) see the bridged values.
bridge_glue_args()
