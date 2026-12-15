# Exchange — Real-Time Workspace Sync CLI

![Stack](https://shields.ioPython-CLI-3776AB?logo=python&logoColor=white) ![Type](https://shields.ioSync-Real_Time-1F6FEB) ![Build](https://shields.iobuild-passing-brightgreen)

Lightweight developer CLI utility and debounced filesystem watcher for automated multi-directory synchronization.

## Key Features

- **Debounced File Watcher** — batches rapid IDE saves into atomic sync passes.
- **Ignore Rule Engine** — skips build artifacts, virtualenvs, and cache trees.
- **Zero-Dependency Core** — fast cross-platform execution using Python stdlib.

## System Architecture

| Module | Responsibility |
| :--- | :--- |
| `main.py` | CLI entry point and configuration loader |
| `watcher.py` | Filesystem event listener with debounce timer |
| `sync_core.py` | Incremental diff copier and ignore filter |

## Quick Start

```bash
git clone https://github.comExchange.git
cd Exchange
python main.py
```
