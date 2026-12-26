"""Stage 0 smoke tests for DeskDock AI."""

from __future__ import annotations

import logging
import tempfile
import unittest
from pathlib import Path

import app
from core.logging_config import setup_logging
from core.paths import get_data_dir, get_log_dir


def _close_root_handlers() -> None:
    root_logger = logging.getLogger()
    for handler in list(root_logger.handlers):
        handler.close()
        root_logger.removeHandler(handler)


class TestStage0Setup(unittest.TestCase):
    """Verify Stage 0 paths, logging, and application startup."""

    def tearDown(self) -> None:
        _close_root_handlers()

    def test_get_data_dir_and_log_dir_create_folders(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "DeskDockTest"
            data_dir = get_data_dir(base_dir=base)
            log_dir = get_log_dir(base_dir=base)

            self.assertTrue(data_dir.is_dir())
            self.assertTrue(log_dir.is_dir())
            self.assertEqual(log_dir, data_dir / "logs")

    def test_setup_logging_writes_log_file(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            try:
                log_dir = Path(tmp) / "logs"
                log_file = setup_logging(log_dir=log_dir)

                logging.getLogger("deskdock.test").info("Stage 0 logging check")
                for handler in logging.getLogger().handlers:
                    handler.flush()

                self.assertTrue(log_file.is_file())
                content = log_file.read_text(encoding="utf-8")
                self.assertIn("Stage 0 logging check", content)
            finally:
                _close_root_handlers()

    def test_app_main_exits_cleanly(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            try:
                base = Path(tmp) / "DeskDockAppTest"
                exit_code = app.main(argv=[], data_dir=base)

                self.assertEqual(exit_code, 0)
                self.assertTrue((base / "logs" / "deskdock.log").is_file())
            finally:
                _close_root_handlers()


if __name__ == "__main__":
    unittest.main()
