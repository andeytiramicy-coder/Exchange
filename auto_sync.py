import re
import time
from datetime import datetime
from pathlib import Path

# 1. Укажи точный путь к папке твоей игры в Godot:
TARGET_PROJECT = Path(r"C:\Projects\Swordtest")

# 2. Файл, куда ты будешь вставлять код для автозамены:
INBOX_FILE = Path(__file__).parent / "inbox.txt"


def process_inbox() -> None:
    try:
        # Небольшая пауза, чтобы редактор успел дописать файл на диск
        time.sleep(0.25)
        raw_text = INBOX_FILE.read_text(encoding="utf-8").strip()
    except Exception:
        return

    if not raw_text:
        return

    # Ищем блоки формата === путь/к/файлу.gd ===
    parts = re.split(r"^===\s*(.+?)\s*===\s*$", raw_text, flags=re.MULTILINE)
    if len(parts) < 3:
        print(f"[{_now()}] ⚠️ В inbox.txt не найдены заголовки === имя_файла ===. Жду исправления...")
        return

    TARGET_PROJECT.mkdir(parents=True, exist_ok=True)
    updated: list[str] = []

    for i in range(1, len(parts), 2):
        rel_path = parts[i].strip().lstrip("/\\")
        code = parts[i + 1].lstrip("\r\n").rstrip() + "\n"

        dest = TARGET_PROJECT / rel_path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(code, encoding="utf-8")
        updated.append(rel_path)

    # Удаляем inbox.txt после успешного переноса
    try:
        INBOX_FILE.unlink()
    except Exception as e:
        print(f"[{_now()}] ⚠️ Не удалось удалить inbox.txt: {e}")

    print(f"[{_now()}] ✅ Обновлено файлов ({len(updated)}): {', '.join(updated)}")


def _now() -> str:
    return datetime.now().strftime("%H:%M:%S")


def watch() -> None:
    print("🚀 Обменник запущен и висит в фоне!")
    print(f"📂 Папка игры: {TARGET_PROJECT}")
    print(f"📥 Кидай или сохраняй код в: {INBOX_FILE}\n")

    while True:
        if INBOX_FILE.exists() and INBOX_FILE.stat().st_size > 0:
            process_inbox()
        time.sleep(0.5)


if __name__ == "__main__":
    watch()
