from __future__ import annotations

import sys
import pathlib
from logging.config import fileConfig

from alembic import context
from dotenv import load_dotenv
import os
load_dotenv()
from sqlalchemy import engine_from_config, pool

# ------------------------------------------------------------------------------
# Alembic Config object, which provides access to the .ini values
# ------------------------------------------------------------------------------
config = context.config
db_url = os.getenv("DATABASE_URL")
if db_url:
    config.set_main_option("sqlalchemy.url", db_url)

# Interpret the config file for Python logging.
# This line expects the logging sections in alembic.ini, which you now have.
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# ------------------------------------------------------------------------------
# Add the project root to PYTHONPATH so imports like "from app.models import Base" work
# Adjust the import below if your Base lives elsewhere.
# ------------------------------------------------------------------------------
PROJECT_ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.append(str(PROJECT_ROOT))

# >>>>> CHANGE THIS IMPORT IF NEEDED <<<<<
# Example locations you might use instead:
#   from app.db.base import Base
#   from src.models import Base
from app.models import Base  # <-- update if your Base is in a different module

# This is the MetaData Alembic uses for --autogenerate
import sys, pathlib
PROJECT_ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.append(str(PROJECT_ROOT))

from app.models import Base
target_metadata = Base.metadata

# Optional: tweak autogenerate behavior (e.g., detect type changes)
COMPARE_TYPE = True
RENDER_AS_BATCH = False  # set True if you need batch migrations (e.g., SQLite)

# ----------------------------------