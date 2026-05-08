# Mapa de Configuração (Configuration Map)

Este documento define os Itens de Configuração (ICs) controlados neste repositório e estabelece a política de versionamento do projeto, garantindo conformidade estrita com o Plano de Gerência de Configuração (PGC).

## 1. Tabela de Itens de Configuração (ICs)

| ID do IC | Nome do Arquivo/Diretório | Categoria | Descrição | Nível de Controle |
| :--- | :--- | :--- | :--- | :--- |
| IC-001 | `/src/main.py` | Código-Fonte | Script principal com a lógica da aplicação (ex: log e inicialização). | Rigoroso |
| IC-002 | `/config/config.env` | Configuração | Variáveis de ambiente fundamentais para a execução do sistema. | Rigoroso |
| IC-003 | `/docs/README.md` | Documentação | Visão geral do projeto, pré-requisitos e instruções de execução. | Moderado |
| IC-004 | `/docs/CONFIG_MAP.md` | Documentação | Mapeamento de ICs e definição da política de versionamento do repositório. | Rigoroso |
| IC-005 | `requirements.txt` | Biblioteca/Framework | Arquivo contendo a lista de dependências externas (ex: python-dotenv). | Rigoroso |
| IC-006 | `/scripts/` | Scripts | Diretório reservado para scripts auxiliares de automação. | Moderado |

## 2. Política de Nomenclatura de Versões

A evolução deste software e repositório segue rigorosamente a especificação de **Versionamento Semântico (Semantic Versioning - SemVer)**.

O formato oficial das versões deve obedecer à estrutura: **`vX.Y.Z`** (Ex: `v1.0.0`), onde:

*   **X (Major - Versão Maior):** Incrementada quando ocorrem mudanças incompatíveis (breaking changes) na API, arquitetura base ou alterações de funcionalidades principais que exigem adaptação e atualização imediata por parte dos consumidores. Zera Y e Z.
*   **Y (Minor - Versão Menor):** Incrementada quando novas funcionalidades retrocompatíveis são adicionadas ao sistema, sem quebrar o que já existia. Zera Z.
*   **Z (Patch - Correção):** Incrementada exclusivamente quando são feitas correções de falhas (bug fixes) ou pequenos ajustes estruturais que não alteram a API pública e mantêm retrocompatibilidade total.

**Regras Adicionais e Baselines:**
*   **Pré-lançamentos:** Devem ser indicados anexando um hífen seguido de identificadores alfanuméricos separados por ponto (Ex: `v1.0.0-alpha.1`, `v1.0.0-beta`, `v1.0.0-rc.1`).
*   **Tags Git (Baselines):** Todas as releases oficiais consolidadas no repositório devem ser marcadas e imutabilizadas com uma Tag Git utilizando essa nomenclatura exata. Uma Tag representa uma Baseline aprovada daquele momento. (Ex: `git tag -a v1.0.0 -m "Release Inicial e Baseline v1.0.0"`).
