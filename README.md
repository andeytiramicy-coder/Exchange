# 🔄 Exchange — Automated `inbox.txt` File Synchronization Utility

[![Python](https://shields.io)](https://python.org)
[![License](https://shields.io)](#)

[🇷🇺 Русская версия (README.ru.md)](README.ru.md)

**Exchange** (`auto_sync.py`) is a lightweight, zero-dependency Python utility designed for continuous, automated synchronization and exchange of text data via `inbox.txt` files across local directories, shared drives, or automated agent/script pipelines.

---

## ✨ Features

- **Real-Time File Watching:** Continuously monitors `inbox.txt` for modifications using lightweight polling/hashing without heavy external dependencies.
- **Atomic & Safe Sync:** Prevents partial reads and race conditions when external scripts, editors, or AI agents write to `inbox.txt`.
- **Two-Way / Outbox Exchange:** Automatically propagates updates between source and target directories or triggers downstream processing.
- **Cross-Platform:** Works seamlessly on Windows, Linux, and macOS using only the Python 3 standard library.

---

## 🚀 Quick Start

### 1. Clone the repository
```bash
git clone https://github.com<your-username>/Exchange.git
cd Exchange
```

### 2. Run the synchronization daemon
```bash
python auto_sync.py
```

---

## 💡 Usage Examples

### Basic Foreground Sync
Start watching `inbox.txt` in the current working directory:
```bash
python auto_sync.py
```

### Passing Custom Paths or Poll Interval (if supported via CLI/config)
```bash
# Run with custom source/destination or interval
python auto_sync.py --source ./inbox.txt --target ./shared/inbox.txt --interval 1.0
```

### Running as a Background Process
- **Linux / macOS:**
  ```bash
  nohup python3 auto_sync.py > sync.log 2>&1 &
  ```
- **Windows (PowerShell):**
  ```powershell
  Start-Process python -ArgumentList "auto_sync.py" -WindowStyle Hidden
  ```

### Typical Workflow
1. Start `python auto_sync.py`.
2. Write or paste a task/payload into `inbox.txt` and save the file.
3. `auto_sync.py` immediately detects the change, synchronizes the content to the target location, and logs the sync event.

---

## 📂 Project Structure

```text
Exchange/
├── auto_sync.py    # Core file watcher and synchronization loop
├── README.md       # English documentation
└── README.ru.md    # Russian documentation
```

---

## 📄 License

Distributed under the **MIT License**.

## 📂 Архитектура проекта

```text
Exchange/
├── auto_sync.py
├── README.md
└── README.ru.md
```
