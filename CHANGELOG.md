# Changelog - Projeto AISegment

Registro automatizado de alterações do projeto (gerenciado via `python_tools/changelog_manager.py`).

## [2026-12-28]

- **[Maintenance]** (`release`): Beta test release v2.3.2.035 (commercial and source packages) (Files: `version files`)
- **[Funcionalidade]** (`installer`): Package layout bin/ and lang/, channel id in release.json and --with-source package (Files: `python_tools/install_aisegment.py`, `tests/installer/test_installer.py`)
- **[Funcionalidade]** (`installer`): Pacote com aisegment-traycore.exe e extensoes VS Code/Visual Studio, release.json com componentes, instalacao automatica, pergunta de reinicio e aisegment --doctor (v2.3.1.035) (Files: `python_tools/install_aisegment.py`, `python_tools/doctor.py`, `src/main.cpp`, `INSTALL.md`)
- **[Refactoring]** (`python_tools`): Mensagens dos scripts Python em en-US (v2.3.1, build 2.3.1.035); validator aceita BOM; item Language na arvore do VS Code (Files: `python_tools`, `vscode-extension/src`)
- **[Funcionalidade]** (`mcp`): Codigos estaveis de erro (_meta.code) no lugar de texto traduzido; aisegment_test only_failed com arquivo, linha e assert; content_file no aisegment_edit; string_inventory.py (build 2.3.1.035) (Files: `src/mcp_server.cpp`, `src/ops_center.cpp`, `python_tools/test_runner.py`, `python_tools/string_inventory.py`)
- **[Funcionalidade]** (`core`): Native en-US output for the C++ engine, CLI, Hub Daemon and errors (JSON keys and status codes unchanged); main messages wired to the i18n catalog; injected CLAUDE.md block in en-US (old section still migrated); preflight blocks Portuguese C++ literals (build 2.3.1.034) (Arquivos: `src/*`, `python_tools/install_aisegment.py`, `python_tools/preflight_check.py`, `python_tools/bump_version.py`, `config_templates/lang/*`, `AGENTS.md`, `AGENTS.pt-BR.md`, `README-en.md`, `tests/*`)
- **[Funcionalidade]** (`motor/preflight`): 2.3.1.033: indice respeita .gitignore; aisegment_edit rewrite e insert_member em JSON; leitura por faixa de linhas; .txt; imports TS agrupados; cache i18n por mtime; limite de RAM 65%; marcadores neutros; preflight_check.py, test_contracts e tasks preflight_diff_scan/i18n_parity_audit no AIS-Turbo (Arquivos: `src/db_manager.cpp`, `src/mcp_server.cpp`, `src/i18n.cpp`, `src/turbo_manager.cpp`, `python_tools/preflight_check.py`, `tests/bridge/test_contracts.py`)
- **[Documentação]** (`governanca`): Regras locais do repositorio (Git e governanca da suite) movidas do AGENTS.md/AGENTS.pt-BR.md distribuidos para regras_claude.md; relatorio da sessao 032 (Arquivos: `AGENTS.md`, `AGENTS.pt-BR.md`, `regras_claude.md`, `sugestoes/relatorio_032.md`)
- **[Funcionalidade]** (`i18n`): v2.3.1.032: catalogo de idiomas (en-US/pt-BR), GET/POST /bridge/i18n, --lang, extensao e documentos do pacote em en-US (Arquivos: `src/i18n.*`, `config_templates/lang/`, `vscode-extension`, `python_tools`, `AGENTS.md`, `INSTALL.md`, `turbo.md`)
- **[Documentação]** (`governanca`): Regras do versionamento Git local no AGENTS.md (secao 3) (Arquivos: `AGENTS.md`)


## [2026-12-19]

- **[Documentação]** (`release`): Exemplo generico de nome de log no comentario do log_inspector; pacotes v1.4.0 regerados (Arquivos: `python_tools/log_inspector.py`)
- **[Manutenção]** (`release`): Release publica v1.4.0 preparada: indice de simbolos, edicao parcial, blindagem multi-sessao e UTF-8; VSIX, ZIP win64 e documentacao publica (Arquivos: `CMakeLists.txt`, `README.md`, `vscode-extension/package.json`, `vscode-extension/src/extension.ts`, `browser-extension/popup.js`, `browser-extension/content.css`, `python_tools/install_aisegment.py`)
- **[Correção]** (`memoria`): Snapshot nao sobrescreve memoria, grafo e telemetria de outras sessoes; busy_timeout 5000ms; init_handoff usa memoria_trabalho e remove kv_cache (Arquivos: `src/db_manager.cpp`, `python_tools/init_handoff.py`)
- **[Correção]** (`memoria`): Blindagem UTF-8 na memoria de trabalho e no servidor MCP; instalador nao reinjeta a secao 0 quando o protocolo ja esta coberto (Arquivos: `src/db_manager.cpp`, `src/mcp_server.cpp`, `python_tools/install_aisegment.py`, `AGENTS.md`, `CLAUDE.md`)
- **[Correção]** (`parser`): Raw strings R() e separadores de digitos deixam de quebrar o fatiador C++ e o validator.py (Arquivos: `src/db_manager.cpp`, `python_tools/validator.py`)
- **[Funcionalidade]** (`core`): v1.4.0: indice global aisegment_find, filtros prefix/line_range/limit no skeleton, modos patch/insert_before/insert_after, segmento __includes__, prototipos em headers, sobrecargas nome@linha, ids estaveis na reindexacao e retorno de segment_hash/linhas apos edicao. Mudanca de contrato: CONFLICT_DETECTED passa a HASH_MISMATCH e o hash ignora CRLF e espacos finais (Arquivos: `src/db_manager.hpp`, `src/db_manager.cpp`, `src/edit_engine.cpp`, `src/symbol_index.cpp`, `src/mcp_server.cpp`, `src/native_host.cpp`, `CMakeLists.txt`, `README.md`, `tests/semantic/test_semantic_v140.py`)

