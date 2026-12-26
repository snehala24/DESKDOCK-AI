# DeskDock AI

A free, open-source floating companion for Windows 10 and 11.

## Core Principles

- **Local AI**: AI runs locally on your PC. No paid APIs, no API keys, no account creation or login.
- **Offline-ready**: Basic tools work offline and even when no AI model is installed.
- **Privacy & Permissions**: Knowing which app is open is not permission to read its content. DeskDock reads only what you ask for, shows a `Reading: ...` indicator, and never edits, moves, deletes, runs, or sends anything without a preview and your confirmation.
- **No background capture**: No continuous screenshots and no background recording.
- **Local storage**: All data stays in `%LOCALAPPDATA%\DeskDock`. Note: the local SQLite database is **not encrypted in version 1**, so it relies on your Windows account protection.

## Supported Platforms

- Windows 10 and Windows 11
- Python 3.11+ (tested on Python 3.12)

## Setup (Stage 0)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Running & Testing

```powershell
python app.py
pytest
```

## Licence

MIT — see [LICENSE](LICENSE).
