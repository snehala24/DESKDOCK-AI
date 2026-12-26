"""Application data directory resolution for DeskDock AI.

All user data, logs, and local models stay under %LOCALAPPDATA%\\DeskDock.
"""

from __future__ import annotations

import os
from pathlib import Path

APP_DIR_NAME = "DeskDock"


def get_data_dir(base_dir: Path | None = None) -> Path:
    """Return the root DeskDock data directory, creating it if needed."""
    if base_dir is not None:
        root = Path(base_dir)
    else:
        local_app_data = os.environ.get("LOCALAPPDATA")
        if local_app_data:
            root = Path(local_app_data) / APP_DIR_NAME
        else:
            root = Path.home() / "AppData" / "Local" / APP_DIR_NAME

    root.mkdir(parents=True, exist_ok=True)
    return root


def get_log_dir(base_dir: Path | None = None) -> Path:
    """Return the DeskDock log directory, creating it if needed."""
    log_dir = get_data_dir(base_dir=base_dir) / "logs"
    log_dir.mkdir(parents=True, exist_ok=True)
    return log_dir
