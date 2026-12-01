---
scope:
  - brza-workflow
  - workspace
tags:
  - tooling
---

# O session-state com a chave recusa o turno

Um `session-state` legível no home da persona, com a credencial, não recusava o turno. A limpeza apagava o arquivo antes da checagem, porque a leitura que falha conta como ausência na hora de apagar. A checagem nova lê o conteúdo antes dessa limpeza, com o mesmo `_contains_key`. Leitura que falha conta como presença.

O plano é o [PLN-026: brza sessions e meeting-runner funcionam na cloud](../../plans/PLN-026-sessoes-e-meeting-runner-na-cloud/PLN-026-plan.md). O PR é o [PR 5](https://github.com/brz-anderson/brza-workflow/pull/5), na `builder/pln-026-gate3`, sem merge. A `master` não foi movida.

## Causa

No `close()` e no turno órfão, `_scrub_persona` rodava antes de `_refuse_remaining_credentials`. Um arquivo regular cujo conteúdo tem a chave era apagado (`_contains_key` com leitura que falha devolvendo falso). O `session-state` em `.config/cursor/` sumia e o turno seguia. `auth.json` já saía pelo nome. Diretório que não se lista já recusava.

## Merge

`git merge origin/master` na `builder/pln-026-gate3`, sem rebase e sem `--force`. A ponta da branch era `0f391f49c80155669996c7de627863ca913bfd25`. A master era `dc81199155ba96fcb015b2e9841cba85c34cd969`. O merge automático não teve conflito.

| SHA | O que é |
| :-- | :------ |
| `9a7507dff2bf19e6166d92d2924bda3186fc24cb` | merge. Pais `0f391f49c80155669996c7de627863ca913bfd25` e `dc81199155ba96fcb015b2e9841cba85c34cd969` |
| `0e3deb721a33f0fff81e82bbd93d62ef8409a439` | a leitura do estado da CLI pelo conteúdo |
| `38bfec4bdb833af221362cc4dcf46e38379ccb43` | a recusa na CLI sai numa linha, sem traceback |
| `e2cbabe0c223b2d66d4f26b458228222c893bb89` | a ponta. O `close()` da CLI volta ao `finally` |

Autor e committer dos três: Bob The Builder `<bob@brza.dev>`. O `open` e o `send` da master ficam. A recusa do que sobra no home fica. O `session-state` sem credencial não recusa. O que o próprio turno grava com a chave continua sendo apagado no fim, e o turno vale.

## Comandos

Os testes, no checkout da branch:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest tests.cli.test_cloud_runtime tests.cli.test_agent_runtime
```

A paridade, cada módulo de `tests/cli` e `tests/hooks` na branch e num worktree da master `dc81199`, com os ids de `FAIL`, `ERROR` e `skipped`.

```bash
python3 tests/notes-checker/run.py
```

```bash
gitleaks detect --source . --log-opts='origin/master..HEAD' --redact --no-banner
```

O open e o send, com `HOME` isolado, `CURSOR_API_KEY` ausente no pai e `PYTHONPATH` apontando para `bin/`. O binário `agent` no `PATH` só registra o hash e o argv, sem imprimir a chave, e executa a CLI `2026.12.01-2cce722`. Não houve `--api-key` nem `env.sh`.

```bash
python3 packages/client/bin/cloud_runtime.py open --persona proof-p7 --model grok-4.7-low --workspace /tmp/brza-proof/ws --mode ask --prompt 'Responda apenas: P7-OK' --timeout 180
```

```bash
python3 packages/client/bin/brza-sessions --runtime cloud send 43132f4b-c3d8-4346-9f46-e55a25a37bca 'Qual foi a resposta anterior? Responda apenas: P7-OK'
```

## Saídas

`tests.cli.test_cloud_runtime` e `tests.cli.test_agent_runtime`: 54 testes, OK, cerca de 1,4 s. Entram o `session-state` legível com sentinela no `close` e antes do turno órfão, o `session-state` sem credencial, `cli-config.json`, um arquivo em `.config/cursor/` e a CLI, que recusa numa linha e não cria o capture.

Mutação: a condição `_path_holds_key` trocada por `False`. Sete testes: cinco falharam (close, órfão, `cli-config.json`, `prompt_history.json` e a CLI) e três passaram (sem credencial, nota solta e estado escrito pelo turno). A linha voltou para `_path_holds_key` antes do commit. A suíte de 54 passou de novo.

Paridade contra a master `dc81199`. Diferença dos ids: vazia.

| Conjunto | Branch | Master |
| :------- | -----: | -----: |
| falha | 35 | 35 |
| erro | 50 | 50 |
| skip | 16 | 16 |

`tests.cli.test_brza_sessions` tem 27 falhas e 1 erro dos dois lados. Não ficou verde neste ambiente; o conjunto é o da master. Três módulos estouraram o tempo dos dois lados (`test_brza_doctor`, `test_brza_note`, `test_brza_scripts`) e entram na conta de erro.

`tests/notes-checker/run.py`: saída 0 nos dois, 6927 bytes iguais. `26 casos` e `15 casos de feedback`.

`gitleaks`: 4 commits, nenhum vazamento, saída 0.

Prova real, modelo `grok-4.7-low`, modo `ask`. A chave não entra neste registro.

| turno | rc | session_id | result | duration_ms |
| :---- | -: | :--------- | :----- | ----------: |
| open | 0 | `43132f4b-c3d8-4346-9f46-e55a25a37bca` | P7-OK | 4229 |
| send | 0 | o mesmo | P7-OK | 1923 |

O filho teve `CURSOR_API_KEY`, o hash bate com o de `BRZA_CURSOR_API_KEY`, `BRZA_CURSOR_API_KEY` não estava no filho, e o argv não tinha `--api-key`, `--force` nem `--yolo`. O pai não ficou com `CURSOR_API_KEY`. `leak_count` 0 no home, no workspace e nos logs. `auth.json` ausente. `session-state` ausente.

O store `.config/cursor/chats` permanece com `keep_home`. A varredura dele tem 0 ocorrências da chave. Sem esse diretório, um send do mesmo `session_id` saiu 0 com o texto de que não havia resposta anterior, e a CLI recriou o store. Apagar esse caminho no `close()` quebraria o send de outro processo. Por isso ele fica.

`session-state` plantado com sentinela, depois do `38bfec4`: rc 1, uma linha `cloud: sobrou chat, auth.json ou arquivo com a chave no home da persona. O turno foi recusado.`, sem traceback, e o marcador do filho não foi criado.

O `38bfec4` tirava o `close()` do `finally`. Uma exceção que não fosse a recusa esperada pulava a limpeza. O `e2cbabe0c223b2d66d4f26b458228222c893bb89` devolve o `close()` ao `finally`. A recusa esperada continua uma linha. Um teste novo planta `auth.json` com a sentinela, faz o turno estourar com `BaseException` e confere que o arquivo saiu. `tests.cli.test_cloud_runtime` e `tests.cli.test_agent_runtime`: 55 testes, OK. `gitleaks` em `origin/master..HEAD`: nenhum vazamento, saída 0.

## Compatibilidade

O `brza-studio` não referencia `cloud_runtime` nem `brza-workflow`. A meeting-runner, em `scripts/tests/test_cloud_transport.py`, com `BRZA_WORKFLOW_DIR` nesta branch: 18 testes, 1 falha. A mesma falha contra a master `dc81199`: a ata não traz o SHA porque `packages/client/bin/cloud_runtime.py` já existe em `origin/master`, e `workflow_sha` devolve vazio. Os outros 17 passam nos dois.

## Fora do workspace

- **O quê e onde:** push normal de `builder/pln-026-gate3` no `brza-workflow`, ponta `e2cbabe0c223b2d66d4f26b458228222c893bb89`. A `master` não foi movida. O [PR 5](https://github.com/brz-anderson/brza-workflow/pull/5) ficou aberto, sem merge.
- **O risco:** quem mergear leva a recusa quando o estado da CLI no home da persona contém a chave, e a mensagem da CLI numa linha.
- **Estado:** ativo no `origin`.
- **Como desfazer:** `git revert` de `e2cbabe0c223b2d66d4f26b458228222c893bb89`, `38bfec4bdb833af221362cc4dcf46e38379ccb43`, `0e3deb721a33f0fff81e82bbd93d62ef8409a439` e `git revert -m 1` de `9a7507dff2bf19e6166d92d2924bda3186fc24cb`, com push normal. Sem `--force` e sem push na `master`.

- **O quê e onde:** a prova usou a CLI em `/tmp/cursor-cli/dist-package/cursor-agent` e homes em `/tmp/brza-proof` e `/tmp/brza-plant`. Nada foi instalado no home do usuário. A sentinela plantada não é a chave.
- **O risco:** diretório temporário com o store do chat de prova, sem a chave na varredura.
- **Estado:** temporário, fora do git.
- **Como desfazer:** apagar `/tmp/brza-proof`, `/tmp/brza-plant` e `/tmp/brza-chats-backup`.
