# Advanced CLI Task Manager

A command-line task manager built with Python, featuring subcommands, logging, environment variable configuration, and unit tests.

## Project Structure

```
advanced_cli_task_manager/
├── task_manager/
│   ├── __init__.py
│   ├── cli.py        # CLI entry point (argparse subcommands)
│   ├── core.py       # Business logic (add, list, delete)
│   ├── logger.py     # Logging setup (file + console)
│   └── config.py     # Configuration via environment variable
├── tests/
│   ├── __init__.py
│   └── test_core.py  # Unit tests
├── logs/
│   └── task_manager.log  # Generated at runtime
├── tasks.json        # Task storage (auto-created)
├── requirements.txt
└── README.md
```

## Installation

```bash
cd advanced_cli_task_manager
pip install -r requirements.txt
```

## Usage

Run commands from the `advanced_cli_task_manager/` directory using:

```bash
python -m task_manager.cli <command>
```

### Add a task

```bash
python -m task_manager.cli add "Buy groceries"
python -m task_manager.cli add "Fix critical bug" --priority high
python -m task_manager.cli add "Read documentation" --priority low
```

Priority options: `low`, `medium` (default), `high`

### List all tasks

```bash
python -m task_manager.cli list
```

Output example:
```
ID    Priority   Done   Description
--------------------------------------------------
1     high       no     Fix critical bug
2     medium     no     Buy groceries
3     low        no     Read documentation
```

### Delete a task

```bash
python -m task_manager.cli delete 1
```

## Configuration

By default, tasks are stored in `tasks.json`. You can override this with the `TASKS_FILE_PATH` environment variable:

```bash
# Linux / macOS
export TASKS_FILE_PATH=/tmp/my_tasks.json
python -m task_manager.cli list

# Windows (PowerShell)
$env:TASKS_FILE_PATH = "C:\Users\me\my_tasks.json"
python -m task_manager.cli list
```

## Logging

All actions are logged automatically:

- **Console**: INFO level and above
- **File**: `logs/task_manager.log` — full DEBUG level history

Log format: `YYYY-MM-DD HH:MM:SS - LEVEL - message`

Example log entries:
```
2026-06-04 14:51:47,752 - INFO - Task added: [#1] 'Buy groceries' (priority: high)
2026-06-04 14:51:48,409 - INFO - Task #1 deleted
2026-06-04 14:51:48,612 - INFO - Listed 1 task(s)
```

## Running Tests

```bash
python -m unittest discover -s tests -v
```

Expected output:
```
test_add_multiple_tasks_increments_id ... ok
test_add_task ... ok
test_delete_nonexistent_task ... ok
test_delete_task ... ok

Ran 4 tests in 0.022s

OK
```

Tests use a temporary file (`test_tasks_temp.json`) and clean up after themselves — they never touch `tasks.json`.
