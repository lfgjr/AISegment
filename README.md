# AISegment — Surgical Code Editing & Persistent AI Memory

**Version:** `2.3.3.035`  
**Author:** Laurinaldo Junior — `Copyright (c) 2026 Laurinaldo Junior`  
**License:** Freeware, free binary distribution (`LICENSE.txt`). Closed source, all rights reserved.

> A fast, native Windows engine and IDE companion that empowers AI coding agents to read, navigate, and edit large codebases with surgical precision—cutting token usage, preventing file corruption, and keeping persistent project memory across sessions.

---

## What You Get

- **Surgical Code Navigation & Editing:** Instead of reading and rewriting entire files, your AI agent inspects code structure, reads only the target symbol or line range, and applies atomic, syntax-validated edits—leaving every other byte, comment, and line ending untouched.
- **Massive Token & Context Savings:** Dramatically reduces context bloat when working on medium and large projects across C/C++, Python, C#, JavaScript/TypeScript, Rust, Go, and Delphi/Pascal.
- **Safety & Automatic Backups:** Every file modification is validated before writing, protected against concurrent overwrites, and backed up automatically before any change is committed.
- **Persistent Project Memory:** Keeps structured notes, decisions, and session checkpoints per workspace so your AI assistant never loses context between sessions.
- **Native IDE & Desktop Experience:**
  - **VS Code / Antigravity Extension:** Live telemetry, workspace policy toggles, language switcher (`en-US` / `pt-BR`), one-click job approvals, and local AI assistant controls.
  - **Visual Studio Extension:** Native out-of-process tool window (`AISegment Control`) with zero impact on IDE responsiveness.
  - **AIS-TrayCore:** Lightweight Windows system-tray monitor with smart audio alerts, workspace attention highlights, and resource-aware local AI management (`AIS-Turbo`).
- **Local-First Privacy:** Runs 100% locally on your machine with no external telemetry servers.

---

## Quick Start

1. Download the latest Windows x64 release package (`AISegment-v2.3.2.035-win64.zip`) from [**Releases**](../../releases/latest) and extract it to a folder.
2. Open that folder in your AI-enabled editor (**VS Code**, **Visual Studio**, **Antigravity**, or **Claude Code**), attach `INSTALL.md` to your chat, and ask your agent:
   > *"Read `INSTALL.md` and run the complete installation."*
3. Or run the assisted installer from PowerShell inside the extracted folder:
   ```powershell
   python python_tools\install_aisegment.py --install-global
   aisegment --doctor
   ```

---

## Included in the Release Package

| Component | Description |
| :--- | :--- |
| `bin/aisegment.exe` | Native command-line engine, local background Hub, and MCP server (`stdio`). |
| `bin/aisegment-traycore.exe` | Lightweight Windows system-tray companion for workspace alerts and quick controls. |
| `extensions/` | Ready-to-install extensions for **VS Code / Antigravity** and **Visual Studio**. |
| `lang/` | Multi-language UI catalog (`en-US`, `pt-BR`, and extensible locale files). |
| `INSTALL.md` & `AGENTS.md` | Step-by-step onboarding guide and AI agent operating instructions. |

---

© 2026 Laurinaldo Junior. All rights reserved.
