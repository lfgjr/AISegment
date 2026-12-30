# AISegment — Surgical Code Slicing & MCP Memory

**Version:** `2.4.3.005`
**Author:** Laurinaldo Junior — `Copyright (c) 2026 Laurinaldo Junior`
**License:** Freeware, free binary distribution (`LICENSE.txt`). Closed source, all rights reserved.
**Português:** [README.md](README.md)

> Your AI agent reads only the code it needs, edits it safely and remembers where it stopped. Native engine, running on your machine.

---

## Why AISegment

- **Less context, lower cost.** The agent asks for one function, not the whole file. Line endings, indentation and comments of everything else stay byte for byte.
- **Safe writes.** Every edit is validated and backed up before it reaches the disk; a stale hash writes nothing.
- **Memory across sessions.** Plans, handoffs and decisions survive restarts, and a global history lets you switch projects without starting over.
- **Several agents, one Hub.** Orders with your approval, background jobs, and a shared catalog of projects and files.
- **Your data stays with you.** Local databases, loopback only by default, no AISegment server.

## What you get

| Component | What it does |
| :--- | :--- |
| Engine (`aisegment.exe`) | MCP server, symbol index, lossless slicers, Hub Daemon on port `47000`. |
| VS Code and Visual Studio extensions | Panels, policies and automatic MCP registration. |
| Browser extension | Connects AI web chats to your workspace, always with your approval. |
| Tray core | Keeps the Hub within reach on Windows. |
| Turbo Mode (`turbo/`) | On-demand local LLM, native to the engine, set up by the installer. |

Lossless slicing covers C/C++, Python, C#, JavaScript/TypeScript, Rust, Go, Pascal/Delphi, Markdown, JSON, YAML, CMake and test suites.

## Turbo Mode (native to the engine)

The Hub summarizes build errors with a small language model running on your machine, only when needed. The installation already sets the mode (`off`, `auto` or `on`) from your RAM and CPU; nothing leaves your computer. The model (about 1.1 GB) is not in the package: fetch it once with `python C:\AISegment\turbo\setup_turbo_llm.py`. Details in section 10 of `INSTALL.md`.

## Packages

| File | Contents |
| :--- | :--- |
| `AISegment-v2.4.3.BBB-win64.zip` | Engine, tools, Turbo Mode, extensions, `INSTALL.md` and license. |
| `aisegment-2.4.3.vsix` | VS Code / Antigravity extension with the embedded engine. |

## Requirements

- Windows 10 or 11, x64.
- Python 3.10 or newer on PATH (3.15 recommended).
- VS Code, Visual Studio 2026, Antigravity or another MCP client; a current browser for the Cockpit.

## Install

**With your AI agent (recommended):** unzip the package, open the folder in the editor, attach `INSTALL.md` and ask the agent: `Read INSTALL.md and run the complete installation.`

**By hand:**

```powershell
python python_tools\install_aisegment.py --install-global
python python_tools\install_aisegment.py --init-project C:\path\to\project
aisegment --doctor
```

The binary goes to `C:\AISegment\bin` (verified swap with rollback). The operating rules live in one place, `C:\AISegment\AGENTS.md`; each project only keeps a short pointer.

**Browser extension:** open the extensions page, turn on Developer mode, *Load unpacked* and pick `C:\AISegment\browser-extension`. In Firefox use `about:debugging` → *Load Temporary Add-on*.

## Update

```powershell
python <package>\python_tools\install_aisegment.py --update-from <file.zip>
```

Every file is checked by SHA-256 and your settings are kept. To follow GitHub releases, set `update_config.json` and run `python python_tools\github_updater.py apply`. Details in `INSTALL.md`.

## Uninstall

Remove the extensions from the editor and browser, delete `C:\AISegment`, the Native Messaging keys `HKCU\Software\...\NativeMessagingHosts\com.laurinaldo.aisegment` and the PATH entry.

---

© 2026 Laurinaldo Junior. Todos os direitos reservados / All rights reserved.

<!-- AIS_PACKAGER:START -->
### Package contents (v2.4.3.005)

| Component | Version | In this package |
| :--- | :--- | :--- |
| Engine and Python tools | 2.4.3.005 | yes |
| AIS-TrayCore (`bin/aisegment-traycore.exe`) | 1.0.0.006 | yes |
| VS Code extension (`extensions/aisegment-vscode-*.vsix`) | same as the engine | yes |
| Visual Studio extension (`extensions/AISegment.VisualStudio.vsix`) | 1.0.0.002 | yes |
| Browser extension (`browser-extension/`) | own version | yes |
| Native AIS-Turbo (`turbo/`), model downloaded on demand | same as the engine | yes |
| Cockpit (Dual-Mode Architect: embedded WebView2 or Gemini API) | 2.3.1.0023 | separate download |
| Tray (alerts and one-click approvals) | 1.0.0.013 | separate download |

Requirements: Windows 10/11 x64, Python 3.10+, 4 GB of RAM (8 GB or more for Turbo Mode).
<!-- AIS_PACKAGER:END -->
