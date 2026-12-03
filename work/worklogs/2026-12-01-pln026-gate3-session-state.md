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
| `e2cbabe0c223b2d66d4f26b458228222c893bb89` | o `close()` da CLI volta ao `finally` |
| `b6ae277a8e1594b528daf47130d9a445abac3e0c` | a ponta da rodada 2. A recusa apaga o arquivo e o chat guarda só a sessão ativa |
| `ef43b2171bbcc8cd29d88ff8bfb348f460ae4f12` | a ponta da rodada 3. O home guarda só a lista e o store órfão expira |
| `fbfaf2644616088e273cf4d1199bfc2a0cd5d403` | o lock da órfã é exclusivo e o TTL recusa valor inválido |
| `fd94a6f520859db85b336b755b4cc55611657f0d` | a ponta da rodada 4. O turno solta o lock ao terminar |

Autor e committer de `9a7507d`, `0e3deb7`, `38bfec4`, `e2cbabe`, `b6ae277`, `ef43b21`, `fbfaf26` e `fd94a6f`: Bob The Builder `<bob@brza.dev>`. O `open` e o `send` da master ficam. A recusa do que sobra no home fica. O `session-state` sem credencial não recusa. O que o próprio turno grava com a chave continua sendo apagado no fim, e o turno vale.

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

Mutação: a condição `_path_holds_key` trocada por `False`. A saída foi `FFFFF...`, `Ran 7 tests`, `FAILED (failures=5)`. São 7 testes e 5 falhas. As falhas são o close, o órfão, os dois subtestes do outro estado (`cli-config.json` e `prompt_history.json`) e a CLI. Os três ok são sem credencial, nota solta e estado escrito pelo turno. A frase anterior dizia "sete testes, cinco falharam e três passaram": cinco mais três não é sete, porque o outro estado é um teste só, com dois subtestes, e a linha de resultado tem oito marcas (`FFFFF...`). A linha voltou para `_path_holds_key` antes do commit. A suíte de 54 passou de novo.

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

O store `.config/cursor/chats` permanece com `keep_home` entre turnos. A varredura dele tem 0 ocorrências da chave. Sem esse diretório, um send do mesmo `session_id` saiu 0 com o texto de que não havia resposta anterior, e a CLI recriou o store. Apagar esse caminho em todo `close()` quebraria o send de outro processo. A rodada 2 deixa o store da sessão ativa e apaga o diretório no close final.

`session-state` plantado com sentinela, depois do `38bfec4`: rc 1, uma linha `cloud: sobrou chat, auth.json ou arquivo com a chave no home da persona. O turno foi recusado.`, sem traceback, e o marcador do filho não foi criado.

O `38bfec4` tirava o `close()` do `finally`. Uma exceção que não fosse a recusa esperada pulava a limpeza. O `e2cbabe0c223b2d66d4f26b458228222c893bb89` devolve o `close()` ao `finally`. A recusa esperada continua uma linha. Um teste novo planta `auth.json` com a sentinela, faz o turno estourar com `BaseException` e confere que o arquivo saiu. `tests.cli.test_cloud_runtime` e `tests.cli.test_agent_runtime`: 55 testes, OK. `gitleaks` em `origin/master..HEAD`: nenhum vazamento, saída 0.

## Rodada 2

Partiu de `e2cbabe0c223b2d66d4f26b458228222c893bb89`. A ponta nova é `b6ae277a8e1594b528daf47130d9a445abac3e0c`. Autor e committer: Bob The Builder `<bob@brza.dev>`. Sem `--force` e sem merge. A `master` do workflow continua `dc81199155ba96fcb015b2e9841cba85c34cd969`.

### O que entrou

| Ponto | O que mudou |
| :---- | :---------- |
| A chave na recusa | O arquivo com a chave sai. A recusa fica numa flag. O teste da CLI confere que o arquivo não existe e que o rc é diferente de 0 |
| `chats/` | No `open`, só o store do `session_id` ativo fica. Os outros, inclusive os de persona órfã, saem. `keep_home` falso ou `close(final=True)` apaga `.config/cursor/chats`. Depois do turno, diretório `0700` e arquivo `0600`, sem seguir symlink. `_drop_persona_credentials` e `_credentials_remain` olham `.config/cursor/chats`. Store com a chave sai e o stderr ganha uma linha, sem a chave |
| `close()` | O caminho de cada persona é resolvido dentro do `try`. Um symlink não impede a limpeza das outras. Os erros saem juntos no fim. O `finally` zera `_homes` e `_sessions` mesmo quando o loop falha |
| Texto | A docstring do módulo e `LEFTOVER_CREDENTIAL` descrevem a recusa com o arquivo removido quando a remoção dá |

A CLI ganhou `close --final`, que apaga `.config/cursor/chats` e deixa o `persona.json`.

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest tests.cli.test_cloud_runtime tests.cli.test_agent_runtime
```

63 testes, OK, cerca de 1,7 s. `test_cloud_runtime` tem 53 e `test_agent_runtime` tem 10.

### As 12 mutações

Cada uma foi uma troca de uma linha, com o teste que devia morrer, e o arquivo voltou ao original antes da próxima. As doze morreram. Nenhuma ficou viva.

| | Mutação | Teste que morreu |
| :- | :------ | :--------------- |
| M1 | a flag do turno não recusa | `test_cli_open_refuses_a_readable_session_state_before_the_agent` |
| M2 | o scrub poupa o estado da CLI | `test_readable_session_state_with_the_key_refuses_on_close` |
| M3 | o open não apaga o store das órfãs | `test_open_keeps_only_the_active_chat_store` |
| M4 | store de outra sessão fica | `test_open_keeps_only_the_active_chat_store` |
| M5 | o close final conserva o `chats/` | `test_final_close_deletes_config_chats` |
| M6 | o turno não aperta a permissão | `test_turn_leaves_directories_0700_and_files_0600` |
| M7 | o remain ignora `.config/cursor/chats` | `test_config_chats_that_cannot_be_removed_refuse` |
| M8 | `close` com `keep_home` falso não marca a chave do `session-state` | `test_close_without_keep_home_refuses_when_session_state_holds_the_key` |
| M9 | store com a chave sai em silêncio | `test_chat_store_with_the_key_is_deleted_with_one_warning` |
| M10 | o primeiro symlink aborta o `close` | `test_close_cleans_other_personas_when_one_home_is_a_symlink` |
| M11 | a leitura do conteúdo não vê a chave | `test_readable_session_state_with_the_key_refuses_before_an_orphan_turn` |
| M12 | o `finally` não zera `_homes` quando o loop falha | `test_close_clears_homes_when_the_loop_fails` |

Na M8, o controle `test_readable_session_state_without_the_key_does_not_refuse` passou no mesmo processo. A falha da M8 foi `CloudTurnError not raised`.

### Prova do identificador

Dois turnos pela CLI, modelo `grok-4.7-low`, modo `ask`. O identificador foi gerado no processo e não entra neste registro. O prompt do segundo turno não o continha. `CURSOR_API_KEY` só no filho, vindo de `BRZA_CURSOR_API_KEY`. Sem `--api-key` e sem `env.sh`.

| campo | valor |
| :---- | :---- |
| session_id | `9b27d765-2356-48e2-9f2a-d4ef4a414635` |
| rc open / send / close | 0 / 0 / 0 |
| o identificador bateu | sim |
| leak_count | 0 |
| permissão depois de cada turno | diretórios `0700`, arquivos `0600`, 0 divergências |
| `chats/` depois do open e antes do close final | presente |
| `chats/` depois de `close --final` | ausente |
| pai com `CURSOR_API_KEY` | ausente |
| filho com `CURSOR_API_KEY` e sem `BRZA_CURSOR_API_KEY` | sim, nos dois turnos |
| argv do filho com a chave | 0 |
| hash do filho igual ao da chave do pai | sim |
| `/tmp/brza-chats-backup` | apagado |

O identificador ficou em duas ocorrências no transcript `.cursor/projects/.../agent-transcripts/9b27d765-2356-48e2-9f2a-d4ef4a414635/`. Não está no `chats/`. A varredura da chave nesse home deu 0.

### Paridade, gitleaks e o studio

Paridade de novo contra a master `dc81199155ba96fcb015b2e9841cba85c34cd969`, ids de `FAIL` e `ERROR` (e `skipped`) de `tests/cli` e `tests/hooks`. Diferença vazia.

| Conjunto | Branch | Master |
| :------- | -----: | -----: |
| falha | 35 | 35 |
| erro | 50 | 50 |
| skip | 16 | 16 |

`test_cloud_runtime` na branch: 0 falhas. Os timeouts dos dois lados continuam `test_brza_doctor`, `test_brza_note`, `test_brza_scripts` e `test_brza_sync`.

`gitleaks detect --source . --log-opts='origin/master..HEAD' --redact --no-banner`: nenhum vazamento, saída 0. O relatório contou 6 commits; `git rev-list --count origin/master..HEAD` deu 7.

```bash
git grep -n -e cloud_runtime -e keep_home
```

No `brza-studio`, a busca não devolveu linha.

### Fora deste PR

Não abri issue.

- A meeting-runner, em `cloud_transport.py` por volta da linha 448, precisa capturar a recusa, registrar na ata e devolver rc diferente de 0. O trabalho é no `brza-workspace`.
- `_safe_name` junta "Ana Paula" e "Ana-Paula" no mesmo home.

O G5 continua com o Anderson. A emenda do gate 2 e do G4, a concorrência e o MAN-001 em `d9de6ee` e `0f391f4` fecharam em 01/12 às 14h04; o registro está na Rodada 4. O histórico não foi reescrito.

## Rodada 3

Partiu de `b6ae277a8e1594b528daf47130d9a445abac3e0c`. A ponta nova é `ef43b2171bbcc8cd29d88ff8bfb348f460ae4f12`. Autor e committer: Bob The Builder `<bob@brza.dev>`. Sem `--force` e sem merge. A `master` do workflow continua `dc81199155ba96fcb015b2e9841cba85c34cd969`.

A `b6ae277` foi recusada porque `.cursor/projects/<slug>/agent-transcripts/<session_id>/*.jsonl`, com os `subagents/`, ficava depois do `close --final`, acumulava entre sessões e permanecia nas órfãs.

### Triagem

| Severidade | O que entrou | Partida | Ponta |
| :--------- | :----------- | :------ | :---- |
| Alta | allowlist do home: `persona.json`, symlinks de cache e o diretório da sessão ativa em `.config/cursor/chats` e em `.cursor/projects/*/agent-transcripts`. Depois do `--final`, só o `persona.json`. O scan recusa arquivo fora da lista | `b6ae277` | `ef43b21` |
| Média | no `open`, store de persona órfã sem lock ativo sai. Sem lock, o mtime decide, com 24 h e `BRZA_CLOUD_ORPHAN_TTL` | `b6ae277` | `ef43b21` |
| Baixa | permissão no caminho de erro, aviso de uma linha no transcript com a chave, e as causas do `close` numa linha só, unidas por `; ` | `b6ae277` | `ef43b21` |

### Mutações

Cada troca foi uma linha, o teste rodou, e o arquivo voltou ao original antes da próxima. `git diff` ficou limpo. As três pedidas morreram. O controle do caminho de sucesso ficou vivo, e a troca do lock também morreu.

| Mutação | Resultado | O que o teste mostrou |
| :------ | :-------- | :-------------------- |
| some o `_tighten(home)` do `finally` do `Popen`, antes de `elapsed_ms` | morreu | `test_a_failed_turn_still_leaves_modes_0700_and_0600`: `AssertionError: 420 != 384` |
| a mesma retirada, no teste do caminho de sucesso | viva | `test_turn_leaves_directories_0700_and_files_0600` OK |
| `_retain_home` retorna logo depois da docstring | morreu | `test_transcript_nonce_is_absent_after_final_close_and_a_new_open`: `CloudTurnError` com `fora da lista`, `errors=1` |
| `_store_is_fresh` devolve `True` | morreu | `test_orphan_store_without_a_lock_expires_by_mtime`: `AssertionError: True is not false` |
| a mesma troca, com lock ativo | viva | `test_orphan_store_with_a_lock_survives_a_stale_mtime` OK |
| `_lock_is_held` devolve `False` | morreu | `test_orphan_store_with_a_lock_survives_a_stale_mtime`: `AssertionError: False is not true` |

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest tests.cli.test_cloud_runtime tests.cli.test_agent_runtime
```

70 testes, OK, cerca de 1,9 s. `test_cloud_runtime` tem 60 e `test_agent_runtime` tem 10. Os sete novos são o nonce no transcript depois do `--final` e de um `open` novo, o store desconhecido que faz o scan recusar, o TTL pelo mtime, o lock que conserva o store velho, a permissão no turno que falha, o aviso do transcript e as causas do `close` numa linha.

### Prova do identificador

Dois turnos pela CLI, modelo `grok-4.7-low`, modo `ask`. O identificador foi gerado no processo e não entra neste registro. O prompt do segundo turno não o continha. `CURSOR_API_KEY` só no filho, vindo de `BRZA_CURSOR_API_KEY`. Sem `--api-key` e sem `env.sh`.

| campo | valor |
| :---- | :---- |
| session_id | `76d1e269-2966-44ef-8ac4-1f0dcbfdcc55` |
| rc open / send / close | 0 / 0 / 0 |
| o identificador bateu | sim |
| leak_count | 0 |
| ocorrências no `persona.json` | 0 |
| ocorrências no resto do home | 0 |
| ocorrências por diretório | `.=0` |
| arquivos depois de `close --final` | `persona.json` |
| ocorrências no home do pai, fora da persona | 0 |
| ocorrências no workspace | 0 |
| permissão depois de cada turno e do `--final` | diretórios `0700`, arquivos `0600`, 0 divergências |
| pai com `CURSOR_API_KEY` | ausente |
| filho com `CURSOR_API_KEY` e sem `BRZA_CURSOR_API_KEY` | sim, nos dois turnos |
| argv do filho com a chave | 0 |
| hash do filho igual ao da chave do pai | sim |
| `/tmp/brza-proof-r3` | apagado depois do registro |

### Paridade, gitleaks, notes-checker e o studio

Paridade de novo contra a master `dc81199155ba96fcb015b2e9841cba85c34cd969`, ids de `FAIL`, `ERROR` e `skipped` de `tests/cli` e `tests/hooks`. Diferença vazia. O checkout da master conferido foi `/tmp/wf-master`.

| Conjunto | Branch | Master |
| :------- | -----: | -----: |
| falha | 35 | 35 |
| erro | 50 | 50 |
| skip | 16 | 16 |

`test_cloud_runtime` na branch: 0 falhas. Os timeouts dos dois lados continuam `test_brza_doctor`, `test_brza_note`, `test_brza_scripts` e `test_brza_sync`.

`gitleaks detect --source . --log-opts='origin/master..HEAD' --redact --no-banner`: nenhum vazamento, saída 0. O relatório contou 7 commits; `git rev-list --count origin/master..HEAD` deu 8.

```bash
python3 tests/notes-checker/run.py
```

Saída 0. `26 casos` e `15 casos de feedback`, todos passaram.

```bash
python3 .claude/skills/notes-checker/scripts/check_notes.py
```

No worktree da `builder/bob-the-builder`: 0 erros e 3 avisos `review-without-number`, os mesmos de antes.

```bash
git grep -n -e cloud_runtime -e keep_home
```

No `brza-studio`, a busca não devolveu linha.

### Fora deste PR

Não abri issue. Continuam como follow-up a meeting-runner, que precisa capturar a recusa, e o `_safe_name`, que junta "Ana Paula" e "Ana-Paula" no mesmo home.

## Rodada 4

Partiu de `ef43b2171bbcc8cd29d88ff8bfb348f460ae4f12`. A ponta nova é `fd94a6f520859db85b336b755b4cc55611657f0d`. O commit do meio é `fbfaf2644616088e273cf4d1199bfc2a0cd5d403`. Autor e committer dos dois: Bob The Builder `<bob@brza.dev>`. Sem `--force` e sem merge. A `master` do workflow continua `dc81199155ba96fcb015b2e9841cba85c34cd969`.

### Triagem

| Severidade | O que entrou | Partida | Ponta |
| :--------- | :----------- | :------ | :---- |
| Alta | a limpeza da órfã pega `LOCK_EX` sem espera e, se não vier, deixa o home inteiro, inclusive sem `_retain_home`. O lock mora em `cloud-runtime-locks/`, fora do home, e não é apagado. Outra instância deste processo não segue sem o flock. Dois processos reais: o open de B no meio do turno de A conserva o `session-state` e o `repo.json`. Três processos não seguram o lock juntos | `ef43b21` | `fd94a6f` |
| Média | o TTL fica entre 60 s e 7 d; valor inválido ou fora da faixa recusa numa linha. mtime no futuro conta como expirado. A órfã expirada sai também no `close`. Sobra na órfã vira uma linha e não recusa a outra persona | `ef43b21` | `fd94a6f` |

O `fd94a6f` solta o lock no fim do turno e o `close` pega de novo. Sem isso, um `open` que não chamava `close` deixava o flock preso neste processo e o `send` seguinte recusava.

### Decisões de 01/12 às 14h04

- A emenda do gate 2 e do G4 foi aprovada: fica retida só a sessão ativa, em qualquer store de transcrição da CLI, e o fechamento final apaga tudo, menos o `persona.json`.
- A concorrência é corrigida antes do merge.
- A regra de não citar planos não vale para mensagem de commit. `d9de6ee` e `0f391f4` ficam como estão. O histórico não foi reescrito.

### Mutações

Cada troca foi uma linha, o teste rodou, e o arquivo voltou ao original antes da próxima. `git diff` ficou limpo. As três pedidas morreram.

| Mutação | Resultado | O que o teste mostrou |
| :------ | :-------- | :-------------------- |
| a órfã segue no `_retain_home` quando o `LOCK_NB` não vem | morreu | `test_an_open_during_another_turn_keeps_that_homes_files`: `FileNotFoundError` no `session-state` de A |
| `_acquire_home_lock` volta quando outra instância deste processo já tem o lock | morreu | `test_a_second_instance_in_this_process_refuses_the_lock`: `CloudTurnError not raised` |
| some a faixa de 60 s a 7 d | morreu | `test_ttl_outside_the_range_refuses_on_one_line`: `CloudTurnError not raised`, `failures=7` |
| mtime no futuro conta como fresco | morreu | `test_a_future_mtime_counts_as_expired`: `True is not false` |
| o `close` não limpa a órfã | morreu | `test_close_drops_an_expired_orphan_store`: `True is not false` |
| a órfã volta a chamar `_refuse_home` | morreu | `test_an_orphan_leftover_does_not_refuse_the_other_persona`: `CloudTurnError` com `fora da lista` |

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest tests.cli.test_cloud_runtime tests.cli.test_agent_runtime
```

77 testes, OK, cerca de 2,9 s. `test_cloud_runtime` tem 67 e `test_agent_runtime` tem 10. Os novos cobrem o lock com processos reais, a faixa do TTL, o mtime no futuro, a limpeza no `close` e a sobra que não trava a outra persona.

### Prova do identificador

Dois turnos pela CLI, modelo `grok-4.7-low`, modo `ask`. O identificador foi gerado no processo e não entra neste registro. O prompt do segundo turno não o continha. `CURSOR_API_KEY` só no filho, vindo de `BRZA_CURSOR_API_KEY`. Sem `--api-key` e sem `env.sh`.

| campo | valor |
| :---- | :---- |
| session_id | `34cc3039-eef7-41a8-94e7-9a7197bf1aec` |
| rc open / send / close | 0 / 0 / 0 |
| o identificador bateu | sim |
| leak_count | 0 |
| ocorrências no `persona.json` | 0 |
| ocorrências no resto do home | 0 |
| ocorrências por diretório | `.=0` |
| arquivos depois de `close --final` | `persona.json` |
| ocorrências no home do pai, fora da persona | 0 |
| ocorrências no workspace | 0 |
| permissão depois de cada turno e do `--final` | diretórios `0700`, arquivos `0600`, 0 divergências |
| pai com `CURSOR_API_KEY` | ausente |
| filho com `CURSOR_API_KEY` e sem `BRZA_CURSOR_API_KEY` | sim, nos dois turnos |
| argv do filho com a chave | 0 |
| hash do filho igual ao da chave do pai | sim |
| `/tmp/brza-proof-r4` | apagado depois do registro |

### Paridade, gitleaks, notes-checker e o studio

A primeira passada de `tests/cli` e `tests/hooks` contra a master `dc81199155ba96fcb015b2e9841cba85c34cd969` tinha uma falha a mais: `test_two_cloud_sends_keep_the_persona_and_drop_chats_and_credentials`. O `open` sem `close` deixava o flock preso e o `send` seguinte recusava. O `fd94a6f` solta o lock no fim do turno. `tests.cli.test_brza_sessions` rodado de novo fica igual à master: 27 falhas e 1 erro, diferença vazia. Os outros módulos não usam `CloudRuntime` e permaneceram os da primeira passada. O conjunto fecha em diferença vazia.

| Conjunto | Branch | Master |
| :------- | -----: | -----: |
| falha | 35 | 35 |
| erro | 50 | 50 |
| skip | 16 | 16 |

`test_cloud_runtime` na branch: 0 falhas. Os timeouts dos dois lados continuam `test_brza_doctor`, `test_brza_note`, `test_brza_scripts` e `test_brza_sync`.

`gitleaks detect --source . --log-opts='origin/master..HEAD' --redact --no-banner`: nenhum vazamento, saída 0. O relatório contou 9 commits; `git rev-list --count origin/master..HEAD` deu 10.

```bash
python3 tests/notes-checker/run.py
```

Saída 0. `26 casos` e `15 casos de feedback`, todos passaram.

```bash
python3 .claude/skills/notes-checker/scripts/check_notes.py
```

No worktree da `builder/bob-the-builder`: 0 erros e 3 avisos `review-without-number`, os mesmos de antes.

```bash
git grep -n -e cloud_runtime -e keep_home
```

No `brza-studio`, a busca não devolveu linha.

### Fora deste PR

Não abri issue. Continuam como follow-up a meeting-runner, que precisa capturar a recusa, e o `_safe_name`, que junta "Ana Paula" e "Ana-Paula" no mesmo home.

## Rodada 5

Partiu de `fd94a6f520859db85b336b755b4cc55611657f0d`. A ponta nova é `4365fb69330764e25ce0e53a9c19f7489d16f5ab`. O commit do meio é `44e94fa2c9841d40c38f2bd263e666a5679a69c1`. Autor e committer dos dois: Bob The Builder `<bob@brza.dev>`. Sem `--force` e sem merge. A `master` do workflow continua `dc81199155ba96fcb015b2e9841cba85c34cd969`.

### Triagem

| Severidade | O que entrou | Partida | Ponta |
| :--------- | :----------- | :------ | :---- |
| Alta | no `send`, sem o diretório `.config/cursor/chats/<bucket>/<sid>`, a recusa é uma linha, o `session_id` sai do `persona.json` e o agent não sobe. O cenário da sessão parada além do TTL, apagada como órfã por outra persona, cai nesse mesmo caminho | `fd94a6f` | `44e94fa` |
| Média | o mínimo de `BRZA_CLOUD_ORPHAN_TTL` sobe de 60 s para 1 h. O máximo segue 7 d e o padrão segue 24 h | `fd94a6f` | `44e94fa` |
| Baixa | `BRZA_CLOUD_ORPHAN_TTL=abc` deixa de sair como traceback: `select_runtime` entrou no `try` de `main` | `fd94a6f` | `4365fb6` |
| Baixa | `cloud-runtime-locks/` nasce em `0700`. Diretório frouxo ou symlink recusa e não é corrigido. O arquivo de lock abre com `O_NOFOLLOW`. `LOCK_DIR_REFUSED` sobe na varredura da órfã; `LOCK_IN_USE` e flock ocupado continuam pulando aquele home | `fd94a6f` | `44e94fa` |
| Baixa | o título da sessão aberta por `brza sessions` passa a ser lido e escrito em UTF-8. Um título já gravado em mojibake não é reescrito | `fd94a6f` | `4365fb6` |

O `close` espera o flock do outro processo. Outra instância deste processo, que já tem o lock, recusa com `LOCK_IN_USE` em vez de limpar o home.

L1 é o `close` que pula `_acquire_home_lock`, ou solta o flock antes da limpeza, e por isso apaga arquivo de um turno que ainda corre. O teste que mata isso sobe um processo com o turno seguro e outro que chama `close`: o segundo não termina enquanto o primeiro segura o lock, e `session-state` e `repo.json` continuam. Quando o primeiro solta, o `close` limpa os dois.

L2 é `_acquire_home_lock` voltando, em vez de recusar, quando este processo já tem o lock. Um segundo `close` no mesmo processo apagaria os arquivos. O teste segura o lock, chama o segundo `close` e exige `LOCK_IN_USE` com `session-state` e `repo.json` intactos.

### O título

O título que o Orca mostrou, `Mudar o nÃºcleo comum (core/) do brza-workflow para que o Retomar de um plano...`, é a primeira linha do spec. O app corta em 80 caracteres e põe `...` nos 3 finais. Sem o `...`, a frase tem 77 caracteres: o corte aconteceu depois que `ú` já tinha virado `Ãº`. O `persona.json` não guarda título. Ele já era gravado em UTF-8.

O prompt, o arquivo de envio, o mapa de sessões, o JSON de recuperação, o JSON de sessão em execução, a saída do subprocesso da CLI, o `orca-runtime.json` e o socket do RPC agora declaram UTF-8. A entrada e a saída do processo são reconfiguradas para UTF-8 quando o stream aceita. O spec continua em `--spec`. Não há corte novo neste processo. O corte de 80 do app é por ponto de código e já tira um surrogate solto; `ú`, `ç` e `ã` cabem num ponto e não partem no meio.

Um título que já chegou em mojibake não é consertado. O teste grava `nÃºcleo` no mapa e lê a mesma cadeia, com os mesmos bytes. Um argv que já entra mojibake também não é reescrito. Um arquivo que a ida e a volta do locale gravou como os bytes UTF-8 originais volta a ler certo. Um arquivo que gravou os caracteres do mojibake em UTF-8 fica como está.

### Mutações

Cada troca foi uma linha, o teste rodou, e o arquivo voltou ao original antes da próxima.

| Mutação | Resultado | O que o teste mostrou |
| :------ | :-------- | :-------------------- |
| `_chat_store_exists` sempre verdadeiro | morreu | `test_send_refuses_when_the_chat_store_is_gone_and_clears_the_id`: `CloudTurnError not raised` |
| o `send` recusa mas não tira o `session_id` | morreu | o mesmo teste: `session_id` ainda no `persona.json` |
| L1, o `close` pula o lock | morreu | `test_close_leaves_the_turn_files_until_the_other_process_releases`: o `close` terminou com o turno ainda seguro (`0 is not None`) |
| L2, `_acquire_home_lock` volta se este processo já tem o lock | morreu | `test_close_refuses_when_this_process_already_holds_the_lock`: o segundo `close` não levantou erro |
| L8, diretório `0755` é corrigido com `chmod` em vez de recusar | morreu | `test_lock_dir_refuses_a_loose_mode_a_symlink_and_a_followed_lock`, casos `loose` e `orphan-loose`: `CloudTurnError not raised` |
| L8, o arquivo de lock segue symlink | morreu | o mesmo teste, caso `symlink-file`: `CloudTurnError not raised` |
| L8, o diretório symlink é seguido | morreu | o mesmo teste, caso `symlink-dir`: `CloudTurnError not raised` |
| `read_utf8` volta a usar o codec do locale | morreu | `test_prompt_file_and_stdio_stay_utf8_under_cp1252_io`: `UnicodeDecodeError` do codec `ascii` no byte `0xc3`, com `LC_ALL=C` e `PYTHONIOENCODING=cp1252` |
| o `try` de `main` deixa de pegar `BrzaError` | morreu | `test_cloud_list_refuses_a_bad_ttl_on_one_line`: `CloudTurnError` sobe como traceback |
| o mínimo do TTL volta a 60 s | morreu | `test_ttl_outside_the_range_refuses_on_one_line`: `60` e `3599` não recusam |
| só o `os.path.islink` do diretório sai | sobreviveu | o `lstat` de um symlink é `0777`, e a checagem de modo ainda recusa. O modo é a segunda trava |

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest tests.cli.test_cloud_runtime tests.cli.test_agent_runtime
```

82 testes, OK. `test_cloud_runtime` tem 72 e `test_agent_runtime` tem 10. Os novos cobrem a sessão cujo chat sumiu, o cenário da órfã apagada por outra persona, o `close` contra um turno seguro, o segundo `close` no mesmo processo e o diretório de locks.

### Prova do identificador

Dois turnos pela CLI real, modelo `grok-4.7-low`, modo `ask`. A palavra de verificação foi gerada no processo e não entra neste registro. O prompt do segundo turno não a continha. `CURSOR_API_KEY` só no filho, vindo de `BRZA_CURSOR_API_KEY`. Sem `--api-key` e sem `env.sh`.

| campo | valor |
| :---- | :---- |
| session_id | `ca25eb05-647f-4a57-bdf3-693f31d79b56` |
| rc open / send / close | 0 / 0 / 0 |
| a palavra bateu no segundo turno | sim |
| leak_count | 0 |
| ocorrências no `persona.json` | 0 |
| ocorrências no resto do home, depois do `--final` | 0 |
| ocorrências por diretório, depois do `--final` | `.=0` |
| arquivos depois de `close --final` | `persona.json` |
| ocorrências no home do pai, fora da persona | 0 |
| ocorrências no workspace | 0 |
| permissão depois dos turnos e do `--final` | diretórios `0700`, arquivos `0600`, 0 divergências |
| pai com `CURSOR_API_KEY` | ausente |
| filho com `CURSOR_API_KEY` e sem `BRZA_CURSOR_API_KEY` | sim, nos dois turnos |
| argv do filho com a chave | 0 |
| hash do filho igual ao da chave do pai | sim |
| `/tmp/brza-proof-r5` | apagado depois do registro |

### Paridade, gitleaks, notes-checker e o studio

`tests/cli` e `tests/hooks` contra a master `dc81199155ba96fcb015b2e9841cba85c34cd969`. Os testes que imprimiram resultado fecham em diferença vazia.

| Conjunto | Branch | Master |
| :------- | -----: | -----: |
| falha | 22 | 22 |
| erro | 43 | 43 |
| skip | 16 | 16 |

`test_cloud_runtime` na branch: 0 falhas, 72 testes. `test_brza_sessions` tem quatro testes novos e o conjunto de falha e erro continua o da master. Os timeouts dos dois lados continuam `test_brza_doctor`, `test_brza_note`, `test_brza_scripts` e `test_brza_sync`, parados no mesmo teste. A contagem 35 / 50 / 16 da rodada 4 inclui testes desses quatro módulos que esta máquina não chega a terminar. O que terminou não diverge.

`gitleaks detect --source . --log-opts='origin/master..HEAD' --redact --no-banner`: nenhum vazamento, saída 0. O relatório contou 11 commits; `git rev-list --count origin/master..HEAD` deu 12.

```bash
python3 tests/notes-checker/run.py
```

Saída 0. `26 casos` e `15 casos de feedback`, todos passaram.

```bash
git grep -n -e cloud_runtime -e keep_home
```

No `brza-studio`, contra a `master`, a busca não devolveu linha.

No worktree da `builder/bob-the-builder`, o `python3 .claude/skills/notes-checker/scripts/check_notes.py` deu 0 erros e 3 avisos `review-without-number`, os mesmos de antes.

### Fora deste PR

Não abri issue. Continuam como follow-up a meeting-runner, que precisa capturar a recusa, e o `_safe_name`, que junta "Ana Paula" e "Ana-Paula" no mesmo home.

## Rodada 6

Partiu de `4365fb69330764e25ce0e53a9c19f7489d16f5ab`. A ponta do workflow é `744b373ecf8cef12594d0ffd09fdf29ea4abd204`. O agente falso da meeting-runner está em `e317433521babb6846a41067ebdd8745213e37ba`, na `builder/bob-the-builder`. Autor e committer dos dois: Bob The Builder `<bob@brza.dev>`. Sem `--force` e sem merge. A `master` dos dois repositórios não foi movida. A do workflow continua `dc81199155ba96fcb015b2e9841cba85c34cd969`.

### Triagem

| Severidade | O que entrou | Onde |
| :--------- | :----------- | :--- |
| Baixa | o agente falso cria `.config/cursor/chats/<bucket>/<sid>` antes de devolver o `session_id`. Os cinco testes que quebravam na ponta anterior voltam a passar | `e317433` |
| Baixa | o `send` confere o diretório de novo depois do flock, antes de subir o agent. O store que some entre a primeira checagem e o lock recusa, e o agent não sobe | `744b373` |
| Baixa | leitura que falha, como `chats/` em `0000`, recusa sem tirar o `session_id`. Ausência (`ENOENT`) continua tirando o id | `744b373` |

O teste do lock apaga o diretório dentro de `_acquire_home_lock`, depois da primeira checagem. Sem a segunda, o agent sobe e o `send` devolve sucesso. Com ela, a recusa é `cloud: a sessão expirou ou foi fechada; abra uma nova.` e o id sai do `persona.json`.

`chats/` em `0000` recusa com `cloud: não deu para ler o diretório do chat da sessão.` O `session_id` fica. A mutação que transforma o erro de `listdir` em `True` morre: o turno segue e a recusa vira a da sobra no home, não a linha da leitura.

Também ficaram fixados o TTL padrão de 24 h, o `configure_stdio` em UTF-8 e a leitura do título com `ú`, `ç` e `ã` sob `LC_ALL=C` e `PYTHONIOENCODING=cp1252`. O alvo de um symlink do diretório de locks em `0700` continua recusado, e o alvo fica vazio.

### Mutações

| Mutação | Resultado | O que o teste mostrou |
| :------ | :-------- | :-------------------- |
| a segunda conferência vira `pass` | morreu | `test_send_rechecks_the_store_after_the_lock_and_does_not_spawn`: `CloudTurnError not raised` |
| o `OSError` do `listdir` devolve `True` | morreu | `test_send_refuses_an_unreadable_chat_root_and_keeps_the_id`: a mensagem foi a da sobra no home, não a da leitura |

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest tests.cli.test_cloud_runtime tests.cli.test_agent_runtime
```

84 testes, OK. `test_cloud_runtime` tem 74 e `test_agent_runtime` tem 10.

### Prova do identificador

Dois turnos pela CLI real, modelo `grok-4.7-low`, modo `ask`. A palavra de verificação foi gerada no processo e não entra neste registro. `CURSOR_API_KEY` só no filho, vindo de `BRZA_CURSOR_API_KEY`. Sem `--api-key` e sem `env.sh`.

| campo | valor |
| :---- | :---- |
| session_id | `c0e2c30b-7d19-4177-99b6-6f455693b8d3` |
| rc open / send / close | 0 / 0 / 0 |
| a palavra bateu no segundo turno | sim |
| leak_count | 0 |
| ocorrências no `persona.json` | 0 |
| ocorrências no resto do home, depois do `--final` | 0 |
| ocorrências por diretório, depois do `--final` | `.=0` |
| arquivos depois de `close --final` | `persona.json` |
| ocorrências no home do pai | 0 |
| ocorrências no workspace | 0 |
| permissão depois do turno e do `--final` | 0 divergências |
| pai com `CURSOR_API_KEY` | ausente |
| filho com `CURSOR_API_KEY`, sem `BRZA_CURSOR_API_KEY`, hash igual, argv sem a chave | sim, nos dois turnos |
| `/tmp/brza-proof-r6` | apagado depois do registro |

### Paridade, gitleaks, notes-checker e o studio

`tests/cli` e `tests/hooks` contra a master `dc81199155ba96fcb015b2e9841cba85c34cd969`. Os ids que imprimiram resultado fecham em diferença vazia.

| Conjunto | Branch | Master |
| :------- | -----: | -----: |
| falha | 27 | 27 |
| erro | 44 | 44 |
| skip | 16 | 16 |

`test_brza_doctor`, `test_brza_note`, `test_brza_scripts` e `test_brza_sync` param no mesmo ponto dos dois lados (`rc` 124). `test_cloud_runtime` tem 0 falhas dos dois lados. A contagem 35 / 50 / 16 da rodada 4 inclui testes desses quatro módulos que esta máquina não termina.

`gitleaks detect --source . --log-opts='origin/master..HEAD' --redact --no-banner`: nenhum vazamento, saída 0. O relatório contou 12 commits; `git rev-list --count origin/master..HEAD` deu 13.

```bash
python3 tests/notes-checker/run.py
```

Saída 0. `26 casos` e `15 casos de feedback`, todos passaram.

```bash
git grep -n -e cloud_runtime -e keep_home
```

No `brza-studio`, contra a `master` `4989924b1b6dc08393a44e0ae079a6013d2d88ec`, a busca não devolveu linha.

No worktree da `builder/bob-the-builder`, o `python3 .claude/skills/notes-checker/scripts/check_notes.py` deu 0 erros e 3 avisos `review-without-number`, os mesmos de antes.

### Fora deste PR

Não abri issue. Continuam como follow-up a meeting-runner, que precisa capturar a recusa, e o `_safe_name`, que junta "Ana Paula" e "Ana-Paula" no mesmo home. Um título já gravado em mojibake continua como está.

## Rodada 7

Partiu de `744b373ecf8cef12594d0ffd09fdf29ea4abd204`. A ponta do workflow é `fc7ac1bb07b730986e6c59b35183049138c40a59`. O agente falso da meeting-runner está em `18a2487bb28443ad19064b14798fa7cb30a2c154`, na `builder/bob-the-builder`. Autor e committer dos dois: Bob The Builder `<bob@brza.dev>`. Sem `--force` e sem merge. A `master` dos dois repositórios não foi movida. A do workflow continua `dc81199155ba96fcb015b2e9841cba85c34cd969`.

A triagem da rodada 6, na tabela acima, fica em Baixa nos três itens.

### Triagem

| Severidade | O que entrou | Onde |
| :--------- | :----------- | :--- |
| trava o merge | `_is_real_dir` só trata `ENOENT`, `ENOTDIR` e `ELOOP` como ausência. `EACCES`, `EIO` e outro erro de leitura recusam numa linha e o `session_id` fica | `fc7ac1b` |
| não trava | no `--resume`, o agente falso só grava `agent.json` se o diretório do chat já existir. O teste apaga o store entre as rodadas e exige a recusa numa linha | `18a2487` |

`chats/` em `0000` continua no caminho do `listdir`. Esta rodada cobre o `lstat`: o bucket em `0000`, `.config/cursor` em `0000`, `.config` em `0000` e `chats/` só com leitura (`0400`). Os quatro recusam com `cloud: não deu para ler o diretório do chat da sessão.` O `session_id` fica e o agent não sobe.

### Mutações

| Mutação | Resultado | O que o teste mostrou |
| :------ | :-------- | :-------------------- |
| qualquer `OSError` do `lstat` devolve ausência | morreu | `test_send_keeps_the_id_when_a_parent_cannot_be_searched`: os quatro casos devolveram `cloud: a sessão expirou ou foi fechada; abra uma nova.`, não a linha da leitura. `test_is_real_dir_treats_only_absence_as_missing`: `EACCES` (13) e `EIO` (5) não subiram `CloudTurnError` |

```bash
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest tests.cli.test_cloud_runtime tests.cli.test_agent_runtime
```

86 testes, OK. `test_cloud_runtime` tem 76 e `test_agent_runtime` tem 10.

### Prova do identificador

Dois turnos pela CLI real, modelo `grok-4.7-low`, modo `ask`. A palavra de verificação foi gerada no processo e não entra neste registro. `CURSOR_API_KEY` só no filho, vindo de `BRZA_CURSOR_API_KEY`. Sem `--api-key` e sem `env.sh`.

| campo | valor |
| :---- | :---- |
| session_id | `f6a78c13-66c0-4fb4-a040-80e456be700a` |
| rc open / send / close | 0 / 0 / 0 |
| a palavra bateu no segundo turno | sim |
| leak_count | 0 |
| ocorrências no `persona.json` | 0 |
| ocorrências no resto do home, depois do `--final` | 0 |
| ocorrências por diretório, depois do `--final` | `.=0` |
| arquivos depois de `close --final` | `persona.json` |
| ocorrências no home do pai | 0 |
| ocorrências no workspace | 0 |
| permissão depois do turno e do `--final` | 0 divergências |
| pai com `CURSOR_API_KEY` | ausente |
| filho com `CURSOR_API_KEY`, sem `BRZA_CURSOR_API_KEY`, hash igual, argv sem a chave | sim, nos dois turnos |
| `/tmp/brza-proof-r7` | apagado depois do registro |

### Paridade, gitleaks, notes-checker e o studio

`tests/cli` e `tests/hooks` contra a master `dc81199155ba96fcb015b2e9841cba85c34cd969`. Os ids que imprimiram resultado fecham em diferença vazia.

| Conjunto | Branch | Master |
| :------- | -----: | -----: |
| falha | 27 | 27 |
| erro | 44 | 44 |
| skip | 16 | 16 |

`test_brza_doctor`, `test_brza_note`, `test_brza_scripts` e `test_brza_sync` param no mesmo ponto dos dois lados (`rc` 124). `test_cloud_runtime` tem 0 falhas dos dois lados. A contagem 35 / 50 / 16 da rodada 4 inclui testes desses quatro módulos que esta máquina não termina.

`gitleaks detect --source . --log-opts='origin/master..HEAD' --redact --no-banner`: nenhum vazamento, saída 0. O relatório contou 13 commits; `git rev-list --count origin/master..HEAD` deu 14.

```bash
python3 tests/notes-checker/run.py
```

Saída 0. `26 casos` e `15 casos de feedback`, todos passaram.

```bash
git grep -n -e cloud_runtime -e keep_home
```

No `brza-studio`, contra a `master` `4989924b1b6dc08393a44e0ae079a6013d2d88ec`, a busca não devolveu linha.

### Fora deste PR

Não abri issue. Continuam como follow-up a meeting-runner, que precisa capturar a recusa, e o `_safe_name`, que junta "Ana Paula" e "Ana-Paula" no mesmo home. Um título já gravado em mojibake continua como está.

## Compatibilidade

O `brza-studio` não referencia `cloud_runtime`, `keep_home` nem `brza-workflow`.

A meeting-runner, em `scripts/tests/test_cloud_transport.py`, com o agente falso de `18a2487bb28443ad19064b14798fa7cb30a2c154`. Contra a ponta `fc7ac1bb07b730986e6c59b35183049138c40a59`: 19 testes, 1 falha. Contra a master `dc81199155ba96fcb015b2e9841cba85c34cd969`: 19 testes, 2 falhas. A ata não traz o SHA porque `packages/client/bin/cloud_runtime.py` já existe em `origin/master`, e `workflow_sha` devolve vazio. Essa falha é a mesma dos dois lados: `test_round_opens_then_sends_and_writes_the_marker`. Na master, `test_a_store_removed_between_rounds_refuses_on_one_line` também falha, com `CloudTurnError not raised`: o `send` da master não recusa quando o store some. Na ponta, esse teste passa. Os outros 18 da ponta passam, inclusive `test_cloud_cli_does_not_call_studio`, `test_mid_round_is_error_omits_the_marker_and_returns_nonzero`, `test_mid_round_timeout_omits_the_marker_and_names_the_persona`, `test_reviewer_name_with_proposer_role_still_calls_the_agent` e `test_send_session_id_must_match_the_open`. A captura da recusa na meeting-runner ficou fora deste PR.

## Fora do workspace

- **O quê e onde:** push normal de `builder/pln-026-gate3` no `brza-workflow`, ponta `b6ae277a8e1594b528daf47130d9a445abac3e0c`. A `master` não foi movida. O [PR 5](https://github.com/brz-anderson/brza-workflow/pull/5) ficou aberto, sem merge.
- **O risco:** quem mergear leva a recusa quando o estado da CLI no home da persona contém a chave, o store só da sessão ativa, e o `close --final` apagando `.config/cursor/chats`.
- **Estado:** foi a ponta da rodada 2. A rodada 3 move a ponta.
- **Como desfazer:** `git revert` de `b6ae277a8e1594b528daf47130d9a445abac3e0c`, `e2cbabe0c223b2d66d4f26b458228222c893bb89`, `38bfec4bdb833af221362cc4dcf46e38379ccb43`, `0e3deb721a33f0fff81e82bbd93d62ef8409a439` e `git revert -m 1` de `9a7507dff2bf19e6166d92d2924bda3186fc24cb`, com push normal. Sem `--force` e sem push na `master`.

- **O quê e onde:** a prova usou a CLI em `/tmp/cursor-cli/dist-package/cursor-agent` e homes em `/tmp/brza-proof` e `/tmp/brza-plant`. Nada foi instalado no home do usuário. A sentinela plantada não é a chave.
- **O risco:** diretório temporário com o store do chat de prova, sem a chave na varredura.
- **Estado:** temporário, fora do git.
- **Como desfazer:** apagar `/tmp/brza-proof`, `/tmp/brza-plant` e `/tmp/brza-chats-backup`. O backup foi apagado nesta rodada. O home da prova do identificador, em `/tmp/brza-proof-r2`, também foi apagado depois do registro.

- **O quê e onde:** push normal de `builder/pln-026-gate3` no `brza-workflow`, ponta `ef43b2171bbcc8cd29d88ff8bfb348f460ae4f12`. A `master` não foi movida. O [PR 5](https://github.com/brz-anderson/brza-workflow/pull/5) fica aberto, sem merge.
- **O risco:** quem mergear leva a lista do home. Entre turnos ficam o `persona.json`, os symlinks de cache e o diretório da sessão ativa. O `close --final` deixa só o `persona.json`. Store de persona órfã sem lock sai pelo TTL de 24 h.
- **Estado:** foi a ponta da rodada 3. A rodada 4 move a ponta.
- **Como desfazer:** `git revert` de `ef43b2171bbcc8cd29d88ff8bfb348f460ae4f12`, com push normal. Sem `--force` e sem push na `master`.

- **O quê e onde:** a prova da rodada 3 usou a CLI em `/tmp/cursor-cli/dist-package/cursor-agent` e o home em `/tmp/brza-proof-r3`. Nada foi instalado no home do usuário.
- **O risco:** o identificador passou pelo transcript da sessão e saiu no `close --final`. A varredura da chave deu 0.
- **Estado:** o diretório foi apagado depois do registro.
- **Como desfazer:** apagar `/tmp/brza-proof-r3`, se ainda existir.

- **O quê e onde:** push normal de `builder/pln-026-gate3` no `brza-workflow`, ponta `fd94a6f520859db85b336b755b4cc55611657f0d`. A `master` não foi movida. O [PR 5](https://github.com/brz-anderson/brza-workflow/pull/5) fica aberto, sem merge.
- **O risco:** quem mergear leva o lock exclusivo da órfã, o TTL entre 60 s e 7 d, e a sobra de uma persona que não recusa a outra.
- **Estado:** foi a ponta da rodada 4. A rodada 5 move a ponta.
- **Como desfazer:** `git revert` de `fd94a6f520859db85b336b755b4cc55611657f0d` e de `fbfaf2644616088e273cf4d1199bfc2a0cd5d403`, com push normal. Sem `--force` e sem push na `master`.

- **O quê e onde:** a prova da rodada 4 usou a CLI em `/tmp/cursor-cli/dist-package/cursor-agent` e o home em `/tmp/brza-proof-r4`. Nada foi instalado no home do usuário.
- **O risco:** o identificador passou pelo transcript da sessão e saiu no `close --final`. A varredura da chave deu 0.
- **Estado:** o diretório foi apagado depois do registro.
- **Como desfazer:** apagar `/tmp/brza-proof-r4`, se ainda existir.

- **O quê e onde:** push normal de `builder/pln-026-gate3` no `brza-workflow`, ponta `4365fb69330764e25ce0e53a9c19f7489d16f5ab`. A `master` não foi movida. O [PR 5](https://github.com/brz-anderson/brza-workflow/pull/5) fica aberto, sem merge.
- **O risco:** quem mergear leva a recusa do `send` quando o chat da sessão sumiu, o TTL mínimo de 1 h, o diretório de locks fechado e o título lido em UTF-8.
- **Estado:** foi a ponta da rodada 5. A rodada 6 move a ponta.
- **Como desfazer:** `git revert` de `4365fb69330764e25ce0e53a9c19f7489d16f5ab` e de `44e94fa2c9841d40c38f2bd263e666a5679a69c1`, com push normal. Sem `--force` e sem push na `master`.

- **O quê e onde:** a prova da rodada 5 instalou a CLI da Cursor `2026.12.02-8b70b6c` em `/home/ubuntu/.local/share/cursor-agent`, com links em `/home/ubuntu/.local/bin/agent` e `cursor-agent`. O home da prova foi `/tmp/brza-proof-r5`.
- **O risco:** binário a mais no home deste ambiente. A palavra de verificação passou pelo transcript e saiu no `close --final`. A varredura da chave deu 0.
- **Estado:** a CLI ficou instalada. O diretório da prova foi apagado depois do registro.
- **Como desfazer:** apagar `/home/ubuntu/.local/share/cursor-agent`, `/home/ubuntu/.local/bin/agent` e `/home/ubuntu/.local/bin/cursor-agent`. Apagar `/tmp/brza-proof-r5`, se ainda existir.

- **O quê e onde:** push normal de `builder/pln-026-gate3` no `brza-workflow`, ponta `744b373ecf8cef12594d0ffd09fdf29ea4abd204`. A `master` não foi movida. O [PR 5](https://github.com/brz-anderson/brza-workflow/pull/5) fica aberto, sem merge. Na `builder/bob-the-builder`, o agente falso da meeting-runner está em `e317433521babb6846a41067ebdd8745213e37ba`.
- **O risco:** quem mergear o workflow leva a segunda conferência do chat, com o lock já seguro, e a recusa que preserva o id quando `chats/` não pode ser lido.
- **Estado:** foi a ponta da rodada 6. A rodada 7 move a ponta.
- **Como desfazer:** `git revert` de `744b373ecf8cef12594d0ffd09fdf29ea4abd204`, com push normal. Sem `--force` e sem push na `master`.

- **O quê e onde:** a prova da rodada 6 usou a CLI em `/home/ubuntu/.local/bin/agent` e o home em `/tmp/brza-proof-r6`. Nada novo foi instalado.
- **O risco:** a palavra de verificação passou pelo transcript e saiu no `close --final`. A varredura da chave deu 0.
- **Estado:** o diretório foi apagado depois do registro.
- **Como desfazer:** apagar `/tmp/brza-proof-r6`, se ainda existir.

- **O quê e onde:** push normal de `builder/pln-026-gate3` no `brza-workflow`, ponta `fc7ac1bb07b730986e6c59b35183049138c40a59`. A `master` não foi movida. O [PR 5](https://github.com/brz-anderson/brza-workflow/pull/5) fica aberto, sem merge. Na `builder/bob-the-builder`, o agente falso da meeting-runner está em `18a2487bb28443ad19064b14798fa7cb30a2c154`.
- **O risco:** quem mergear o workflow leva a recusa que preserva o id quando a leitura do diretório do chat falha por permissão, `EIO` ou outro erro que não é ausência.
- **Estado:** ativo no `origin`, ponta `fc7ac1bb07b730986e6c59b35183049138c40a59`.
- **Como desfazer:** `git revert` de `fc7ac1bb07b730986e6c59b35183049138c40a59`, com push normal. Sem `--force` e sem push na `master`.

- **O quê e onde:** a prova da rodada 7 usou a CLI em `/home/ubuntu/.local/bin/agent` e o home em `/tmp/brza-proof-r7`. Nada novo foi instalado.
- **O risco:** a palavra de verificação passou pelo transcript e saiu no `close --final`. A varredura da chave deu 0.
- **Estado:** o diretório foi apagado depois do registro.
- **Como desfazer:** apagar `/tmp/brza-proof-r7`, se ainda existir.
