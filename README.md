# Exchange — Real-Time Multi-Directory Workspace Sync CLI

![Python](https://img.shields.io/badge/Exchange-active-2EA043)
![Architecture](https://img.shields.io/badge/Exchange-active-2EA043)
![Watcher](https://img.shields.io/badge/Exchange-active-2EA043)
![License](https://img.shields.io/badge/Exchange-active-2EA043)

> **Low-latency, bi-directional and multi-target workspace synchronization engine built in Python.** Monitors local directories via OS-level filesystem events, coalesces rapid editor saves through a configurable debounce queue, filters paths with `.gitignore`-compatible rules, and mirrors file mutations cleanly across target workspaces.

---

## Key Features

- **Real-Time OS Event Monitoring:** Hooks directly into native filesystem notification APIs (`ReadDirectoryChangesW` on Windows, `inotify` on Linux, `FSEvents` on macOS) to detect file creation, modification, deletion, and atomic rename/move operations without CPU-heavy polling loops.
- **Intelligent Debounce & Event Coalescing:** Buffers bursts of rapid filesystem events (such as IDE atomic save swaps or batch builds) within a tunable millisecond window, deduplicating redundant writes and collapsing intermediate states into a single atomic sync action.
- **Multi-Directory Topology Support:** Synchronizes changes from a primary source root to one or multiple mirror workspaces simultaneously, or runs symmetric peer-to-peer watching with origin-loop suppression so synced writes never trigger infinite feedback cycles.
- **Glob & Ignore Pattern Filtering:** Evaluates `.gitignore`-style wildcards, directory exclusions, extension blacklists, and custom `.exchangeignore` rules before queuing I/O operations.
- **Hash & Metadata Integrity Verification:** Compares modification timestamps (`mtime_ns`) and fast content digests (`SHA-256` / `xxhash`) prior to copying, skipping identical files and preserving permissions and file attributes.
- **Initial Full-Tree Reconciliation:** Performs a deterministic startup sweep to align directory structures, propagate offline edits, and optionally prune orphaned files in destination targets (`--delete`).

---

## Architecture

| Component | Module / Layer | Responsibility & Data Flow |
| :--- | :--- | :--- |
| **CLI Entrypoint** | `main.py` / CLI Parser | Parses source/target directory arguments, debounce intervals, dry-run flags, and ignore patterns; initializes graceful `SIGINT`/`SIGTERM` shutdown. |
| **Filesystem Observer** | `watcher` (`watchdog`) | Subscribes to recursive OS directory hooks and emits raw `FileSystemEvent` objects (`created`, `modified`, `deleted`, `moved`) into a thread-safe queue. |
| **Loop Guard & Filter** | `filters` / `ignore` | Drops events matching exclude rules and filters out self-inflicted writes tracked in an active in-flight write registry. |
| **Debounce Scheduler** | `debouncer` / `timer` | Groups rapid path events over a sliding time window (`--debounce`), merging `create + modify` or `modify + delete` sequences into final intent actions. |
| **Reconciliation Scanner** | `scanner` / `diff` | Walks source and target trees on startup or manual resync, building relative path manifests to detect missing, stale, or extra files. |
| **Atomic Sync Worker** | `syncer` / `copier` | Executes thread-safe file copies via temporary staging files + `os.replace`, creates parent directories on demand, and removes deleted paths. |
| **Audit & Status Logger** | `logger` / Console UI | Formats real-time compact operation logs (`[COPY]`, `[DEL]`, `[MOVE]`, `[SKIP]`) with throughput metrics and error recovery diagnostics. |

---

## Quick Start

### 1. Installation

Clone the repository and install dependencies into a dedicated virtual environment:

```bash
git clone https://github.com/andeytiramicy-coder/Exchange.git

cd Exchange
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Basic Synchronization

Start watching a primary workspace and mirroring every change to a backup or secondary build folder:

```bash
python exchange.py --src "C:\Projects\AppCore" --dst "D:\Workspaces\AppCore_Mirror"
```

### 3. Multi-Target & Dry-Run Verification

Preview all initial reconciliation and live sync actions without modifying disk contents:

```bash
python exchange.py --src ./workspace --dst ./mirror_a ./mirror_b --debounce 250 --dry-run
```

---

## CLI Usage & Ignore Rules

### Command-Line Options

| Flag | Short | Default | Description |
| :--- | :--- | :--- | :--- |
| `--src` | `-s` | *Required* | Path to the primary source workspace directory to watch. |
| `--dst` | `-d` | *Required* | One or more destination workspace paths to keep synchronized. |
| `--debounce` | `-t` | `200` | Debounce delay in milliseconds used to coalesce rapid file saves. |
| `--delete` | | `False` | Remove files in destination directories that no longer exist in `--src`. |
| `--bidirectional` | `-b` | `False` | Enable two-way real-time sync between `--src` and `--dst` with loop protection. |
| `--ignore` | `-i` | Built-in | Additional glob patterns to exclude from watching and copying. |
| `--no-initial-sync` | | `False` | Skip the full directory comparison pass on startup and only sync live events. |
| `--dry-run` | | `False` | Log planned sync operations to stdout without writing or deleting files. |

### Ignore Rules & `.exchangeignore`

By default, Exchange ignores transient editor swap files and standard version-control/build artifacts. Place an `.exchangeignore` file in the root of your `--src` directory to define custom project rules using standard glob syntax:

```gitignore
# Version control & Python caches
.git/
__pycache__/
*.py[cod]
.venv/

# IDE & OS temporary artifacts
.vscode/
.idea/
*.swp
*.tmp
~$*
Thumbs.db
.DS_Store

# Build outputs & logs
dist/
build/
*.log
```

---

## Project Structure

```text
Exchange/
├── .backups/
│   ├── README.md.112242.bak
│   ├── README.md.112657.bak
│   └── README.ru.md.112705.bak
├── .gitignore
├── auto_sync.py
├── PROJECT_CONTEXT.txt
├── README.md
├── README.ru.md
└── tasks.txt
```

---

## Operational Notes

- **Atomic Editor Saves:** Modern editors (VS Code, PyCharm, Vim) save files by writing a temporary file and renaming it over the target. Keep `--debounce` between `150ms` and `400ms` so rename-swap bursts resolve cleanly as a single update.
- **Bi-Directional Conflict Handling:** In `--bidirectional` mode, simultaneous edits to the exact same path within the debounce window resolve using the newest `mtime_ns` timestamp.
- **Path Normalization:** All relative paths are normalized to POSIX separators internally before matching against ignore rules, ensuring consistent behavior across Windows, Linux, and macOS mounts.
