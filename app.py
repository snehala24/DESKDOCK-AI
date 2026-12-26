"""Entry point for DeskDock AI."""

from __future__ import annotations

import logging
import sys
from pathlib import Path

from core.logging_config import setup_logging
from core.paths import get_data_dir

APP_NAME = "DeskDock AI"
APP_VERSION = "0.1.0-stage0"


def main(argv: list[str] | None = None, data_dir: Path | None = None) -> int:
    """Initialize DeskDock AI and verify Stage 0 startup."""
    _ = argv if argv is not None else sys.argv[1:]
    resolved_data_dir = get_data_dir(base_dir=data_dir)
    log_file = setup_logging(log_dir=resolved_data_dir / "logs")

    logger = logging.getLogger("deskdock.app")
    logger.info("%s (%s) starting up", APP_NAME, APP_VERSION)
    logger.info("Data directory: %s", resolved_data_dir)
    logger.info("Log file: %s", log_file)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
