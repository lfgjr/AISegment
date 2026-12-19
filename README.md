# AISegment — Cirurgia de Código & Memória MCP

**Versão / Version:** `1.4.0`
**Autor / Author:** Laurinaldo Junior — `Copyright (c) 2026 Laurinaldo Junior`
**Licença / License:** Freeware, distribuição binária gratuita / free binary distribution (`LICENSE.txt`). Código-fonte fechado, direitos reservados / closed source, all rights reserved.

> **[PT-BR]** Motor nativo C++20 + SQLite para fatiamento cirúrgico *lossless* de código-fonte, memória persistente multi-agente, servidor MCP e ponte segura com chats de IA no navegador.
> **[EN]** Native C++20 + SQLite engine for lossless surgical source-code slicing, persistent multi-agent memory, an MCP server, and a safe bridge to browser AI chats.

---

## Português (Brasil)

### Novidades da v1.4.0

- **`aisegment_find`:** índice global de símbolos, para localizar qualquer função sem grep.
- **Edição parcial:** `patch`, `insert_before` e `insert_after`, além de `replace`.
- **`__includes__`:** o topo de arquivos C/C++ vira um segmento editável (`segment_id = 0`).
- **Sobrecargas:** seleção por `nome@linha` ou `nome(parametros)`.
- **`HASH_MISMATCH` tolerante a CRLF:** conflitos reais são bloqueados; diferenças só de fim de linha, não.
- **Blindagem multi-sessão e UTF-8:** várias instâncias (editor e agentes) usam o mesmo workspace sem sobrescrever a memória, o grafo ou a telemetria umas das outras. Bytes fora de UTF-8 não derrubam o servidor, e a memória gravada em Windows-1252 é convertida.

### O que é

O **AISegment** evita que agentes de IA leiam e reescrevam arquivos inteiros. O agente consulta o esqueleto do arquivo, lê só o símbolo necessário e grava edições validadas, com backup, sem tocar nos demais bytes.

- **Fatiamento lossless** (preserva 100% dos bytes, indentação, comentários e `\r\n`/`\n`) para C/C++, Python, C#, JavaScript/TypeScript/TSX, Rust, Go e Free Pascal/Delphi.
- **Validação pré-commit** (`python_tools/validator.py`) e backup `.bkp` em `.aisegment/bkp/` antes de qualquer gravação.
- **Memória persistente** por namespace/chave em `.aisegment/state.db`, com checkpoints JSON.
- **Servidor MCP** (`aisegment --mcp`, stdio) e **grafo de funções** para localizar definições e chamadas.
- **Extensão de navegador** (Chrome, Edge, Vivaldi, Firefox) que liga chats de IA ao workspace local, sempre com autorização explícita para escrever.

### Conteúdo dos pacotes

| Arquivo | Conteúdo |
| :--- | :--- |
| `aisegment-1.4.0.vsix` | Extensão VS Code / Antigravity (painéis, políticas, MCP auto-registrado) com o motor embutido. |
| `AISegment-v1.4.0-win64.zip` | `aisegment.exe`, `python_tools/`, `browser-extension/`, `LICENSE.txt`, `README.md`. |

### Instalação

Requisitos: Windows 10/11 x64 e Python 3.10 ou superior no PATH (usado pelo validador e pelas ferramentas).

**1. Extensão do VS Code / Antigravity (`.vsix`)**

```powershell
code --install-extension aisegment-1.4.0.vsix --force
# Antigravity
antigravity --install-extension aisegment-1.4.0.vsix --force
```

Ou, no editor: *Extensões → `⋯` → Instalar do VSIX…*. Recarregue a janela. A extensão registra o servidor MCP sozinha.

**2. Instalação global (binário no PATH + MCP + navegador)**

Descompacte o `.zip`, abra um terminal na pasta e execute:

```powershell
python python_tools\install_aisegment.py --install-global
```

Isso copia o `aisegment.exe` para `%USERPROFILE%\.aisegment\bin` (e adiciona ao PATH do usuário), atualiza a configuração MCP global, instala o `.vsix` mais recente de `dist/` se existir, copia a extensão do navegador para `%USERPROFILE%\.aisegment\browser-extension\` e registra o Native Messaging no Chrome, Edge e Firefox (chaves `HKCU`, sem administrador).

**3. Extensão do navegador**

1. Chrome/Edge/Vivaldi: abra `chrome://extensions` (ou `edge://extensions`, `vivaldi://extensions`), ative o *Modo do desenvolvedor* e use *Carregar sem compactação* em `%USERPROFILE%\.aisegment\browser-extension`.
2. Firefox: `about:debugging` → *Este Firefox* → *Carregar extensão temporária* → `manifest.json` da mesma pasta.
3. Abra um chat suportado: ChatGPT, Claude, Gemini, AI Studio, Copilot, Perplexity e Google (AI Mode). Aparece a pílula `⚡ AISegment`.
4. Quando a IA responder com um bloco JSON de ação (`mem_set`, `apply_authorized_edit` ou `run_pipeline`), surge o botão **`[▶ Aplicar no AISegment]`**. Nada é gravado sem o seu clique e uma confirmação.

Depois de atualizar a extensão, recarregue-a em `chrome://extensions` e dê F5 na aba.

### Uso do MCP

O servidor é `aisegment --mcp [--project-root <pasta>]`. Sem `--project-root`, ele usa o workspace ativo.

**VS Code** — `.vscode/mcp.json` (a extensão também registra sozinha):

```json
{
  "servers": {
    "aisegment": {
      "type": "stdio",
      "command": "C:/Users/<voce>/.aisegment/bin/aisegment.exe",
      "args": ["--mcp", "--project-root", "C:/caminho/do/projeto"]
    }
  }
}
```

**Antigravity** — a instalação global atualiza o `mcp_config.json` do Antigravity com `args: ["--mcp"]`. Reinicie o servidor MCP no editor.

**Claude Code** — na pasta do projeto:

```powershell
claude mcp add aisegment -- C:/Users/<voce>/.aisegment/bin/aisegment.exe --mcp --project-root C:/caminho/do/projeto
```

Ou crie um `.mcp.json` na raiz com o mesmo formato (`mcpServers` → `aisegment` → `type: stdio`, `command`, `args`).

Para inicializar um projeto: `python python_tools\install_aisegment.py --init-project <pasta>`.

### Ferramentas MCP (`aisegment_*`)

| Tool | Finalidade |
| :--- | :--- |
| `aisegment_find` | Índice global de símbolos: arquivo, linhas, `line_count`, tipo e assinatura, sem grep. |
| `aisegment_skeleton` | Mapa estrutural do arquivo (IDs, símbolos, tipos, linhas), sem os corpos. Filtros `prefix`, `line_range`, `limit`. |
| `aisegment_read` | Lê só o segmento por `segment_id` ou `simbolo`. |
| `aisegment_edit` | Edição atômica (`replace`, `patch`, `insert_before`, `insert_after`) com validação, backup `.bkp` e novo `segment_hash` na resposta. |
| `aisegment_mem_list` / `aisegment_mem_get` / `aisegment_mem_set` | Memória persistente do workspace. |
| `aisegment_telemetry` | Versão, políticas, grafo, saúde do ambiente e economia estimada de tokens. |
| `aisegment_pipeline` | Pipelines declarativos locais (`mkdir`, `create_file`, `move`, `delete`, `build`). |
| `aisegment_policy` | Consulta/altera `use_aisegment`, `autopilot`, `build_mode`, `auto_package`. |
| `aisegment_log_inspect` | Resume logs extensos (agrupa repetições, extrai erros). |
| `aisegment_refs` | Definições e chamadas pelo grafo de funções (`deep_search` opcional). |

### Fluxo de edição (v1.4.0)

O padrão é trabalhar por **função completa**; patch e inserção são apoio.

1. **Localizar:** `aisegment_find(query="RenderRoads")` devolve arquivo, linhas e `line_count`. O índice fica em `.aisegment/symbol_index.json` e é atualizado por data e tamanho dos arquivos.
2. **Ler:** `aisegment_read(filepath, simbolo="RenderRoads")` devolve o código e o `hash`.
3. **Gravar (padrão):** `aisegment_edit(filepath, simbolo, novo_codigo, expected_hash)` com a função completa. A resposta traz `segment_hash`, `start_line` e `end_line` novos, sem precisar de outro `skeleton`.

Apoio:

- **Funções longas (> 100 linhas):** `mode="patch"` com `target_snippet` e `replacement_snippet`. O trecho precisa ser único dentro da função.
- **Código novo:** `mode="insert_before"` ou `"insert_after"`, ancorado em um segmento existente. `insert_after` em uma classe ou namespace aberto insere dentro dele; para inserir depois, use o `id` do segmento `*_fim`.
- **Includes:** o segmento `__includes__` (`segment_id = 0`) reúne o topo de arquivos C/C++ (`#include`, `#pragma`, `#define`).
- **Sobrecargas:** use `nome@linha` ou `nome(parametros)`. Um nome ambíguo devolve `SYMBOL_AMBIGUOUS` com os candidatos.

Se o arquivo mudar fora do AISegment, ele é reindexado no acesso seguinte e os `segment_id` de símbolos mantidos não mudam. Um `expected_hash` desatualizado devolve `HASH_MISMATCH` (antes `CONFLICT_DETECTED`) com o código atual, sem gravar nada. O hash ignora CRLF/LF e espaços no fim das linhas. A quebra de linha original do arquivo é preservada.

### Segurança e privacidade

- Todo processamento é local; nada é enviado a servidores externos pelo AISegment.
- A extensão do navegador trata o texto das respostas da IA como não confiável: escrita só com clique real do usuário e confirmação.
- O host nativo restringe caminhos ao workspace, bloqueia `.aisegment` e `.git` para escrita, sempre valida e cria backup. `build` não é aceito pela ponte do navegador.

### Desinstalação

Remova a extensão do editor e do navegador, apague `%USERPROFILE%\.aisegment`, as chaves `HKCU\Software\{Google\Chrome,Microsoft\Edge,Mozilla}\NativeMessagingHosts\com.laurinaldo.aisegment` e a entrada `...\.aisegment\bin` do PATH do usuário.

---

## English

### What's new in v1.4.0

- **`aisegment_find`:** a global symbol index to locate any function without grep.
- **Partial editing:** `patch`, `insert_before` and `insert_after`, alongside `replace`.
- **`__includes__`:** the top of C/C++ files is an editable segment (`segment_id = 0`).
- **Overloads:** pick one with `name@line` or `name(params)`.
- **CRLF-tolerant `HASH_MISMATCH`:** real conflicts are blocked; line-ending differences alone are not.
- **Multi-session and UTF-8 hardening:** several instances (editor and agents) can share a workspace without overwriting each other's memory, graph or telemetry. Non-UTF-8 bytes no longer crash the server, and memory written as Windows-1252 is converted.

### What it is

**AISegment** stops AI agents from reading and rewriting whole files. The agent inspects a file skeleton, reads only the symbol it needs, and commits validated edits with a backup, leaving every other byte untouched.

- **Lossless slicing** (100% of bytes, indentation, comments and `\r\n`/`\n` preserved) for C/C++, Python, C#, JavaScript/TypeScript/TSX, Rust, Go and Free Pascal/Delphi.
- **Pre-commit validation** (`python_tools/validator.py`) and a `.bkp` backup in `.aisegment/bkp/` before any write.
- **Persistent memory** by namespace/key in `.aisegment/state.db`, with JSON checkpoints.
- **MCP server** (`aisegment --mcp`, stdio) and a **function graph** to find definitions and calls.
- **Browser extension** (Chrome, Edge, Vivaldi, Firefox) that connects AI chats to your local workspace, always asking for explicit authorization before writing.

### Packages

| File | Contents |
| :--- | :--- |
| `aisegment-1.4.0.vsix` | VS Code / Antigravity extension (panels, policies, auto-registered MCP) with the embedded engine. |
| `AISegment-v1.4.0-win64.zip` | `aisegment.exe`, `python_tools/`, `browser-extension/`, `LICENSE.txt`, `README.md`. |

### Installation

Requirements: Windows 10/11 x64 and Python 3.10+ on PATH (used by the validator and helper tools).

**1. VS Code / Antigravity extension (`.vsix`)**

```powershell
code --install-extension aisegment-1.4.0.vsix --force
# Antigravity
antigravity --install-extension aisegment-1.4.0.vsix --force
```

Or in the editor: *Extensions → `⋯` → Install from VSIX…*. Reload the window. The extension registers the MCP server by itself.

**2. Global install (binary on PATH + MCP + browser)**

Unzip the `.zip`, open a terminal in that folder and run:

```powershell
python python_tools\install_aisegment.py --install-global
```

This copies `aisegment.exe` to `%USERPROFILE%\.aisegment\bin` (and adds it to the user PATH), updates the global MCP config, installs the newest `.vsix` from `dist/` if present, copies the browser extension to `%USERPROFILE%\.aisegment\browser-extension\` and registers Native Messaging for Chrome, Edge and Firefox (`HKCU` keys, no admin rights).

**3. Browser extension**

1. Chrome/Edge/Vivaldi: open `chrome://extensions` (or `edge://extensions`, `vivaldi://extensions`), enable *Developer mode* and choose *Load unpacked* on `%USERPROFILE%\.aisegment\browser-extension`.
2. Firefox: `about:debugging` → *This Firefox* → *Load Temporary Add-on* → the `manifest.json` in the same folder.
3. Open a supported chat: ChatGPT, Claude, Gemini, AI Studio, Copilot, Perplexity and Google (AI Mode). The `⚡ AISegment` pill appears.
4. When the AI answers with a JSON action block (`mem_set`, `apply_authorized_edit` or `run_pipeline`), the **`[▶ Aplicar no AISegment]`** button appears. Nothing is written without your click and a confirmation.

After updating the extension, reload it in `chrome://extensions` and press F5 on the tab.

### Using the MCP server

The server is `aisegment --mcp [--project-root <folder>]`. Without `--project-root` it uses the active workspace.

**VS Code** — `.vscode/mcp.json` (the extension also registers it automatically):

```json
{
  "servers": {
    "aisegment": {
      "type": "stdio",
      "command": "C:/Users/<you>/.aisegment/bin/aisegment.exe",
      "args": ["--mcp", "--project-root", "C:/path/to/project"]
    }
  }
}
```

**Antigravity** — the global install updates Antigravity's `mcp_config.json` with `args: ["--mcp"]`. Restart the MCP server in the editor.

**Claude Code** — inside the project folder:

```powershell
claude mcp add aisegment -- C:/Users/<you>/.aisegment/bin/aisegment.exe --mcp --project-root C:/path/to/project
```

Or create a `.mcp.json` at the project root with the same shape (`mcpServers` → `aisegment` → `type: stdio`, `command`, `args`).

To initialize a project: `python python_tools\install_aisegment.py --init-project <folder>`.

### MCP tools (`aisegment_*`)

| Tool | Purpose |
| :--- | :--- |
| `aisegment_find` | Global symbol index: file, lines, `line_count`, kind and signature, no grep needed. |
| `aisegment_skeleton` | File structure map (IDs, symbols, kinds, lines) without bodies. Filters: `prefix`, `line_range`, `limit`. |
| `aisegment_read` | Reads only the segment given by `segment_id` or `simbolo`. |
| `aisegment_edit` | Atomic edits (`replace`, `patch`, `insert_before`, `insert_after`) with validation, `.bkp` backup and the new `segment_hash` in the response. |
| `aisegment_mem_list` / `aisegment_mem_get` / `aisegment_mem_set` | Workspace persistent memory. |
| `aisegment_telemetry` | Version, policies, graph, environment health and estimated token savings. |
| `aisegment_pipeline` | Local declarative pipelines (`mkdir`, `create_file`, `move`, `delete`, `build`). |
| `aisegment_policy` | Reads/changes `use_aisegment`, `autopilot`, `build_mode`, `auto_package`. |
| `aisegment_log_inspect` | Summarizes long logs (groups repeats, extracts errors). |
| `aisegment_refs` | Definitions and calls from the function graph (optional `deep_search`). |

### Editing workflow (v1.4.0)

The default is **whole-function** editing; patch and insert are helpers.

1. **Locate:** `aisegment_find(query="RenderRoads")` returns file, lines and `line_count`. The index lives in `.aisegment/symbol_index.json` and is refreshed by file time and size.
2. **Read:** `aisegment_read(filepath, simbolo="RenderRoads")` returns the code and its `hash`.
3. **Write (default):** `aisegment_edit(filepath, simbolo, novo_codigo, expected_hash)` with the full function. The response carries the new `segment_hash`, `start_line` and `end_line`, so no extra `skeleton` call is needed.

Helpers:

- **Long functions (> 100 lines):** `mode="patch"` with `target_snippet` and `replacement_snippet`. The snippet must be unique inside the function.
- **New code:** `mode="insert_before"` or `"insert_after"`, anchored on an existing segment. `insert_after` on an open class or namespace inserts inside it; to insert after it, use the `id` of the `*_fim` segment.
- **Includes:** the `__includes__` segment (`segment_id = 0`) holds the top of C/C++ files (`#include`, `#pragma`, `#define`).
- **Overloads:** use `name@line` or `name(params)`. An ambiguous name returns `SYMBOL_AMBIGUOUS` with the candidates.

If a file changes outside AISegment it is reindexed on the next access, and the `segment_id` of surviving symbols stays the same. A stale `expected_hash` returns `HASH_MISMATCH` (formerly `CONFLICT_DETECTED`) with the current code and writes nothing. The hash ignores CRLF/LF and trailing spaces. The file's original line endings are preserved.

### Security and privacy

- Everything runs locally; AISegment sends nothing to external servers.
- The browser extension treats AI response text as untrusted: writes need a real user click plus confirmation.
- The native host confines paths to the workspace, blocks writes to `.aisegment` and `.git`, always validates and creates a backup. `build` is not accepted through the browser bridge.

### Uninstall

Remove the extension from the editor and the browser, delete `%USERPROFILE%\.aisegment`, the registry keys `HKCU\Software\{Google\Chrome,Microsoft\Edge,Mozilla}\NativeMessagingHosts\com.laurinaldo.aisegment` and the `...\.aisegment\bin` entry from the user PATH.

---

© 2026 Laurinaldo Junior. Todos os direitos reservados / All rights reserved.
