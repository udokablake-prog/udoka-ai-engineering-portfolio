# PC Agent — local Windows/Ollama assistant prototype

**Status:** Source-backed personal prototype. Distinct from PC Guardian and FreeD.

## What it does
A small Python command-line assistant sends a user's natural-language request to a local Ollama model for intent classification. Python validates the returned action and performs a limited operation. Actions include listing Start Menu/Desktop app shortcuts, searching selected user folders, opening a known shortcut or ordinary document, requesting closure of one unprotected process after explicit confirmation, and showing help.

## Stack and setup
- Windows 10/11 (Windows APIs, `tasklist` and `taskkill` are used).
- Python 3.12 or later is the design target.
- Ollama running locally at `http://localhost:11434`.
- Default model tag: `llama3.2:3b`.
- Runtime dependencies: Python standard library only.

```powershell
ollama pull llama3.2:3b
python pc_agent.py
```

Search scope is Desktop, Documents and Downloads by default. Apps are discovered from Start Menu and Desktop shortcuts; this is not a complete inventory of all installed applications.

## Safety controls in this portfolio copy
- The model can select only a fixed allowlist of actions; it cannot return arbitrary shell commands.
- Subprocess calls use argument lists and do not use `shell=True`.
- Closing a process requires an exact `CLOSE` confirmation.
- A protected-process list blocks selected Windows core processes and the assistant's control runtimes.
- Search results can list executable names, but arbitrary executables and scripts are not launched from search results. App launching is limited to discovered shortcuts.

These safeguards reduce risk but do not make the program production-grade. Run as a standard user, inspect the code and test in a disposable Windows environment before using process-closing features.

## Tests
Run from this folder:

```powershell
python -m unittest -v
```

The included standard-library tests cover JSON/action validation, protected-process matching and the document-opening allowlist. They do not verify Windows process enumeration, Start Menu discovery, Ollama availability, file associations or real process closure. Those require Windows integration testing.
