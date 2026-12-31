# AISegment

**Your AI agent spends fewer tokens, answers faster and remembers where it stopped.**

[![Release](https://img.shields.io/github/v/release/lfgjr/AISegment?label=release)](https://github.com/lfgjr/AISegment/releases/latest)
[![Downloads](https://img.shields.io/github/downloads/lfgjr/AISegment/total?label=downloads)](https://github.com/lfgjr/AISegment/releases)
[![Release date](https://img.shields.io/github/release-date/lfgjr/AISegment?label=updated)](https://github.com/lfgjr/AISegment/releases/latest)
![Platform](https://img.shields.io/badge/platform-Windows%2010%20%7C%2011%20x64-blue)
[![License](https://img.shields.io/badge/license-freeware-brightgreen)](LICENSE.txt)

[Download](https://github.com/lfgjr/AISegment/releases/latest) · [Install](#install) · [Changelog](CHANGELOG.md) · [Português](#nota-em-português)

---

## What you get

| | |
| :--- | :--- |
| **Save tokens** | Your agent reads only the piece of code it needs, not whole files. |
| **Faster answers** | Smaller requests mean less waiting, and everything is looked up on your own machine. |
| **One-command setup** | One command installs the engine and the editor extensions, or your AI agent does it for you. |
| **Fits your machine** | Eases off when memory runs low. With 8 GB or more, you can turn on an assistant that runs on your own computer. |
| **Your IDEs** | VS Code, Visual Studio, Antigravity and other tools that speak MCP. |
| **Your chats** | A movable side panel with a message queue for ChatGPT, Claude, Gemini, Google AI Mode, DeepSeek and Grok. |
| **Control from your phone** | Follow progress and approve requests through your own Telegram bot. |
| **Stays up to date** | A built-in updater gets new releases from this page and verifies every file before installing. |

## Why people use it

- **Safe edits.** Changes are checked and backed up before they reach your files.
- **Memory between sessions.** Plans, decisions and next steps survive restarts.
- **Several agents, one place.** You see what they want to do and you approve it.
- **Your code stays with you.** It runs locally and there is no AISegment server.

<!-- RELEASE:START -->
## Download: version 2.5.3.007

**[Download AISegment-v2.5.3.007-win64.zip](https://github.com/lfgjr/AISegment/releases/download/v2.5.3.007/AISegment-v2.5.3.007-win64.zip)** (28.8 MB)

| What | File | SHA-256 |
| :--- | :--- | :--- |
| Complete package (Windows x64) | [`AISegment-v2.5.3.007-win64.zip`](https://github.com/lfgjr/AISegment/releases/download/v2.5.3.007/AISegment-v2.5.3.007-win64.zip) | `29dab4018cfc88e0179752f9e471248c26406b1c183480c3a3e3cf4285788ab2` |
| Browser extension (Chrome, Edge, Firefox) | [`aisegment-browser-extension.zip`](https://github.com/lfgjr/AISegment/releases/download/v2.5.3.007/aisegment-browser-extension.zip) | `12626329a99a04fdffab1d10d6fdf4a4e37234f1cb8050e2fb97ff96b73f85a8` |
| VS Code / Antigravity extension | [`aisegment-vscode-2.5.3.vsix`](https://github.com/lfgjr/AISegment/releases/download/v2.5.3.007/aisegment-vscode-2.5.3.vsix) | `f65dea0eff6967ab87c22595b27d4f66912cd79de117e34678bda488457746bc` |
| VS Code chat bridge | [`aisegment-vscode-bridge-1.0.3.vsix`](https://github.com/lfgjr/AISegment/releases/download/v2.5.3.007/aisegment-vscode-bridge-1.0.3.vsix) | `de48a214b71643d9f1e92053579a410c8a947244f2adbf6ccb4f462504a7046d` |
| Visual Studio extension | [`AISegment.VisualStudio.vsix`](https://github.com/lfgjr/AISegment/releases/download/v2.5.3.007/AISegment.VisualStudio.vsix) | `0b650a351bc49d22267e1884d2cd9ce64abb822ddf632cebc48b12c5cce1557f` |

The package already contains the extensions; the separate files are for installing just one of them.
[All releases](https://github.com/lfgjr/AISegment/releases)
<!-- RELEASE:END -->

## Install

You need Windows 10 or 11 (x64), [Python](https://www.python.org/downloads/) 3.10 or newer and at least 4 GB of RAM (8 GB or more recommended).

**With your AI agent (easiest):** unzip the package, open the folder in your editor, attach `INSTALL.md` and ask: *"Read INSTALL.md and run the complete installation."*

**One command:** keep the `.zip` and `release.json` in the same folder, replace `<version>` and run:

```powershell
python -m zipfile -e AISegment-v<version>-win64.zip _ais_tmp
python _ais_tmp\AISegment-v<version>-win64\python_tools\install_aisegment.py --update-from AISegment-v<version>-win64.zip
```

Then connect a project:

```powershell
python C:\AISegment\python_tools\install_aisegment.py --init-project C:\path\to\project
```

**Browser panel:** in Chrome or Edge, turn on Developer mode, choose *Load unpacked* and pick `C:\AISegment\browser-extension`. In Firefox, open `about:debugging` and use *Load Temporary Add-on*.

## License

Free to use, including commercial work. Closed source, all rights reserved. See [LICENSE.txt](LICENSE.txt).

---

## Summary

AISegment makes AI coding cheaper and quicker: your agent reads just what matters, edits safely, remembers the work and keeps you in control, on your own computer.

## Nota em Português

O AISegment deixa o trabalho com agentes de IA mais barato e mais rápido: o agente lê só o trecho necessário, edita com segurança, lembra onde parou e você aprova o que importa, inclusive pelo celular. Funciona no Windows 10/11, é gratuito e roda no seu computador. Baixe a versão mais recente na seção **Download** acima; o guia de instalação em português (`INSTALL.pt-BR.md`) vem dentro do pacote.
