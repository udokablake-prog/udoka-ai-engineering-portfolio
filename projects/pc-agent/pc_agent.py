"""PC Agent: local Ollama intent parser with bounded Windows actions.

Prototype. Run as a standard user. Windows integration behaviour still needs
verification on a clean Windows machine. No arbitrary shell execution is used.
"""
from __future__ import annotations

import csv
import json
import os
import subprocess
import urllib.error
import urllib.request
from pathlib import Path
from typing import Iterable

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL = "llama3.2:3b"
SEARCH_ROOTS = [Path.home() / name for name in ("Desktop", "Documents", "Downloads")]
START_MENU_DIRS = [
    Path.home() / "AppData/Roaming/Microsoft/Windows/Start Menu/Programs",
    Path(os.environ.get("ProgramData", r"C:\ProgramData")) / "Microsoft/Windows/Start Menu/Programs",
    Path.home() / "Desktop",
    Path.home() / "OneDrive/Desktop",
]
SKIP_DIRS = {
    "node_modules", ".git", "__pycache__", ".venv", "venv", "AppData",
    "Windows", "Program Files", "Program Files (x86)", "System Volume Information",
    "$Recycle.Bin",
}
PROTECTED_PROCESSES = {
    "system", "system idle process", "registry", "smss.exe", "csrss.exe",
    "wininit.exe", "services.exe", "lsass.exe", "winlogon.exe", "explorer.exe",
    "dwm.exe", "svchost.exe", "python.exe", "powershell.exe", "pwsh.exe",
    "cmd.exe", "ollama.exe",
}
SEARCH_EXTENSIONS = {
    ".txt", ".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx",
    ".py", ".ps1", ".bat", ".md", ".html", ".json", ".csv", ".jpg",
    ".jpeg", ".png", ".mp4", ".mp3", ".zip", ".lnk", ".exe",
}
SAFE_OPEN_EXTENSIONS = {
    ".txt", ".pdf", ".doc", ".docx", ".xls", ".xlsx", ".ppt", ".pptx",
    ".md", ".html", ".csv", ".jpg", ".jpeg", ".png", ".mp4", ".mp3",
}
ALLOWED_ACTIONS = {"list_apps", "search_files", "open", "close", "help", "unknown"}


def parse_ollama_action(response_text: str) -> tuple[str, str]:
    """Validate Ollama's JSON intent response. Never accept arbitrary commands."""
    if not isinstance(response_text, str):
        raise ValueError("Model response must be text")
    result = json.loads(response_text or "{}")
    if not isinstance(result, dict):
        raise ValueError("Model response must be a JSON object")
    action, query = result.get("action"), result.get("query", "")
    if action not in ALLOWED_ACTIONS or not isinstance(query, str):
        raise ValueError("Unexpected response format")
    return action, query.strip()


def is_protected_process(process_name: str) -> bool:
    return Path(str(process_name)).name.casefold().strip() in PROTECTED_PROCESSES


def is_safe_document_to_open(path: str | Path) -> bool:
    return Path(path).suffix.casefold() in SAFE_OPEN_EXTENSIONS


def ask_ollama(user_text: str) -> tuple[str, str]:
    prompt = f"""You are an intent parser for a safe Windows PC helper.
Return exactly one JSON object with keys "action" and "query".
Allowed actions: list_apps, search_files, open, close, help, unknown.
Choose unknown if ambiguous. Query must contain only the app/file/search phrase.
Do not produce shell commands or code.
User request: {json.dumps(user_text)}
JSON:"""
    payload = json.dumps({
        "model": MODEL, "prompt": prompt, "stream": False, "format": "json",
        "options": {"temperature": 0},
    }).encode("utf-8")
    request = urllib.request.Request(
        OLLAMA_URL, data=payload,
        headers={"Content-Type": "application/json"}, method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=90) as response:
            envelope = json.loads(response.read().decode("utf-8"))
        if not isinstance(envelope, dict):
            raise ValueError("Unexpected Ollama response envelope")
        return parse_ollama_action(envelope.get("response", "{}"))
    except (urllib.error.URLError, TimeoutError, json.JSONDecodeError,
            ValueError, TypeError, AttributeError) as exc:
        print(f"Ollama could not interpret that request: {exc}")
        return "unknown", ""


def get_shortcuts() -> dict[str, Path]:
    shortcuts: dict[str, Path] = {}
    for root in START_MENU_DIRS:
        if not root.exists():
            continue
        try:
            for path in root.rglob("*.lnk"):
                if path.is_file():
                    shortcuts.setdefault(path.stem.casefold(), path)
        except (OSError, PermissionError):
            continue
    return shortcuts


def list_apps(shortcuts: dict[str, Path]) -> None:
    print("\nApps found in Start Menu/Desktop shortcuts:")
    for name in sorted(shortcuts):
        print(f" - {shortcuts[name].stem}")
    print(f"Total shortcuts: {len(shortcuts)}")
    print("This is not a guaranteed complete inventory of installed applications.")


def safe_walk_files(query: str, extra_root: str | None = None,
                    max_results: int = 30) -> list[Path]:
    roots = list(SEARCH_ROOTS)
    if extra_root:
        try:
            custom = Path(extra_root).expanduser().resolve()
            if not custom.is_dir():
                print("That folder does not exist or is not a folder.")
                return []
            roots.insert(0, custom)
        except (OSError, RuntimeError):
            print("That folder path could not be used.")
            return []

    needle = query.casefold().strip()
    if not needle:
        return []
    matches: list[Path] = []
    seen: set[str] = set()
    for root in roots:
        if not root.exists():
            continue
        try:
            for current, dirs, files in os.walk(root, onerror=lambda _exc: None):
                dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith(".")]
                for name in files:
                    path = Path(current) / name
                    if needle in name.casefold() and path.suffix.casefold() in SEARCH_EXTENSIONS:
                        key = str(path).casefold()
                        if key not in seen:
                            matches.append(path)
                            seen.add(key)
                            if len(matches) >= max_results:
                                return matches
                for name in dirs:
                    if needle in name.casefold():
                        path = Path(current) / name
                        key = str(path).casefold()
                        if key not in seen:
                            matches.append(path)
                            seen.add(key)
                            if len(matches) >= max_results:
                                return matches
        except (OSError, PermissionError):
            continue
    return matches


def open_item(query: str, shortcuts: dict[str, Path]) -> None:
    needle = query.casefold().strip()
    if not needle:
        print("Tell me the name of the app or file to open.")
        return
    exact = shortcuts.get(needle)
    candidates = [(name, path) for name, path in shortcuts.items()
                  if needle in name or name in needle]
    if exact:
        target = exact
    elif len(candidates) == 1:
        target = candidates[0][1]
    elif len(candidates) > 1:
        print("Several apps match; be more specific:")
        for name, _path in candidates[:20]:
            print(" -", name)
        return
    else:
        results = safe_walk_files(needle, max_results=20)
        if len(results) != 1:
            print("No unique app or file match was found.")
            for path in results[:20]:
                print(" -", path)
            return
        target = results[0]
        if not is_safe_document_to_open(target):
            print("Safety stop: executables and scripts are not launched from search results.")
            return
    try:
        os.startfile(str(target))  # Windows-only; app shortcuts or ordinary documents.
        print(f"Opened: {target}")
    except (OSError, AttributeError) as exc:
        print(f"Could not open the selected item: {exc}")


def running_processes() -> list[str]:
    try:
        result = subprocess.run(
            ["tasklist", "/FO", "CSV", "/NH"],
            capture_output=True, text=True, timeout=15, check=False,
        )
        processes = set()
        for row in result.stdout.splitlines():
            try:
                fields = next(csv.reader([row]))
                if fields:
                    processes.add(fields[0])
            except (csv.Error, StopIteration):
                continue
        return sorted(processes, key=str.casefold)
    except (OSError, subprocess.SubprocessError):
        return []


def close_process(query: str) -> None:
    needle = query.casefold().strip()
    if not needle:
        print("Tell me the app name to close.")
        return
    matches = [name for name in running_processes()
               if needle in Path(name).stem.casefold()]
    if len(matches) != 1:
        print("No process matched." if not matches else "More than one process matched; use an exact name.")
        for name in matches[:15]:
            print(" -", name)
        return
    process = matches[0]
    if is_protected_process(process):
        print("Safety stop: that process is protected by this prototype.")
        return
    print(f"Closing {process} may cause unsaved work to be lost.")
    if input(f"Type CLOSE to request closure of {process}: ").strip() != "CLOSE":
        print("Cancelled.")
        return
    try:
        # No /F force-kill flag is used. This is still a consequential action.
        result = subprocess.run(
            ["taskkill", "/IM", process],
            capture_output=True, text=True, timeout=20, check=False,
        )
        print((result.stdout + "\n" + result.stderr).strip()
              or f"taskkill returned code {result.returncode}.")
    except (OSError, subprocess.SubprocessError) as exc:
        print(f"Could not request closure: {exc}")


def main() -> None:
    if os.name != "nt":
        print("This prototype is designed for Windows.")
        return
    shortcuts = get_shortcuts()
    print(f"PC Agent - local Ollama prototype ({MODEL})")
    print(f"Found {len(shortcuts)} Start Menu/Desktop shortcuts.")
    print("Try: show my apps | find my resume | open calculator | close notepad")
    while True:
        try:
            user_text = input("\nPC Agent > ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye.")
            return
        if not user_text:
            continue
        if user_text.casefold() in {"quit", "exit"}:
            return
        if user_text.casefold() == "help":
            print("Search is limited to Desktop, Documents and Downloads. Closing asks for confirmation.")
            continue
        if user_text.casefold() == "addfolder":
            folder = input("Full folder path: ").strip().strip('"')
            query = input("File/folder name: ").strip()
            for path in safe_walk_files(query, extra_root=folder):
                print(path)
            continue
        action, query = ask_ollama(user_text)
        if action == "list_apps":
            list_apps(shortcuts)
        elif action == "search_files":
            for path in safe_walk_files(query):
                print(path)
        elif action == "open":
            open_item(query, shortcuts)
        elif action == "close":
            close_process(query)
        elif action == "help":
            print("Try: show my apps | find a file | open an app | close an app")
        else:
            print("I wasn't sure. Try a simpler request or type help.")


if __name__ == "__main__":
    main()
