---
scope:
  - brza-workflow
  - workspace
tags:
  - tooling
---

# O conflito da pr-b fecha no merge com a pr-a rebasada

O [PR 2](https://github.com/brz-anderson/brza-workflow/pull/2) do [PLN-026: brza sessions e meeting-runner funcionam na cloud](../../plans/PLN-026-sessoes-e-meeting-runner-na-cloud/PLN-026-plan.md) estava `dirty`. Depois do merge do PR 1 na `master` `6a8ec5fe8010b216200f80308cea762b4e053e66`, o GitHub reescreveu `builder/pln-026-pr-a`. A ponta nova é `9b107857296c927e061646e8ecdd4224b811cdbd`. A `builder/pln-026-pr-b` ainda continha a pr-a antiga `05cef20d8cc45c48e273d9a6249f1d7b40eb90da`. O merge-base das duas pontas voltou a ser a master antiga `45e60134a503aa23523d12e53a5a416d5af1e210`, e o `git merge --no-ff` achou quatro conflitos. A `master` não foi editada.

## Resolução

Nos quatro arquivos, o blob da pr-a nova é o mesmo da pr-a antiga. A pr-b já tinha esse conteúdo e os commits seguintes, que substituem o stub. Cada hunk foi conferido: o lado `theirs` não traz comportamento que falte no lado `ours`. A resolução ficou com a pr-b (`git checkout --ours` e `git add`). O diff do merge `090ea7810b288a394c71fc2bc87f2e0aaa4b1c96` contra o primeiro pai `60076cc64cb885181e0f4a2faec8729fa76077f4` é o conjunto de arquivos que a master ganhou no PR 1, oito arquivos, +234/−9.

| Arquivo | Conflito | Resolução |
| :------ | :------- | :-------- |
| `packages/client/bin/agent_runtime.py` | add/add, 3 hunks | pr-b: `hint` em `MissingCapability` e `CloudRuntime(..., keep_home=True)` |
| `packages/client/bin/cloud_runtime.py` | add/add, 2 hunks | pr-b: `open`/`send`, persona e `open_argv` com `mode` |
| `packages/client/bin/brza-sessions` | content, 6 hunks | pr-b: `diag-cloud --mode` e `cloud_send` |
| `tests/cli/test_brza_sessions.py` | content, 3 hunks | pr-b: a chave sai do ambiente do teste e entram os testes de send/diag |

O que entrou da pr-a rebasada, fora desses quatro:

| Arquivo | Mudança |
| :------ | :------ |
| `core/.claude/skills/notes-checker/SKILL.md` | vindo do PR 1 |
| `core/.claude/skills/notes-checker/scripts/check_notes.py` | vindo do PR 1 |
| `core/work/README.md` | vindo do PR 1 |
| `templates/README.md` | vindo do PR 1 |
| `templates/work/feedbacks/.gitkeep` | arquivo novo, vindo do PR 1 |
| `tests/cli/test_brza_init.py` | vindo do PR 1 |
| `tests/hooks/golden_differences.py` | vindo do PR 1 |
| `tests/notes-checker/run.py` | vindo do PR 1 |

Autor e committer do merge: Bob The Builder `<bob@brza.dev>`. Pais: `60076cc64cb885181e0f4a2faec8729fa76077f4` e `9b107857296c927e061646e8ecdd4224b811cdbd`.

## Provas

A suíte pedida, no merge e de novo depois dos testes novos: `tests.cli.test_cloud_runtime`, `tests.cli.test_agent_runtime`, `tests.cli.test_brza_sessions.CloudPortTest` e `tests.cli.test_brza_doctor.DoctorTest.test_false_key_is_not_printed_passed_or_stored_in_the_parent`. No `090ea78`, 54 testes, OK, 1,393 s. No `c4b4e2b`, 55 testes, OK, 1,262 s. O teste a mais é o da ausência de ADR.

Paridade contra a master `6a8ec5f`, no `090ea78`. A diferença dos ids de falha, arquivo por arquivo, é vazia. Os testes a mais na branch passam.

| Suíte | Branch | Master | Ids de falha |
| :---- | :----- | :----- | :----------- |
| `tests/cli` | `ran=660 ok=557 fail=38 error=53 skip=12`, 91 ids | `ran=600 ok=497 fail=38 error=53 skip=12`, 91 ids | diferença vazia; 28 blocos seguintes repetiram o mesmo conjunto |
| `tests/hooks` | `ran=373 ok=367 fail=2 error=0 skip=4` | `ran=363 ok=357 fail=2 error=0 skip=4` | os dois ids são os mesmos subtestes de `test_golden_render.py` (`path='AGENTS.md'`) |
| `tests/notes-checker/run.py` | exit 0, 6927 bytes | exit 0, os mesmos 6927 bytes | `26 casos, todos passaram` e `15 casos de feedback, todos passaram` |

Os dois commits posteriores ao `090ea78` só mexem em teste (`tests/cli/test_cloud_runtime.py` e `tests/cli/test_agent_runtime.py`). A suíte de 55 confirma que esses testes passam. `ByExecutionTest.test_token_total_sums_the_measure_object_without_the_cache_windows` e `ByExecutionTest.test_the_agent_is_the_runtime_when_the_turn_has_no_agent` rodaram de novo no `c4b4e2b`: 2 testes, OK, 0,032 s.

## Threads

As cinco threads estavam abertas. O comportamento já estava nos commits citados. Dois testes não travavam o ponto: o send a frio não checava `--workspace`, e nada travava a ausência de ADR. Esses dois testes entraram agora. Resposta em cada thread e `isResolved: true` confirmado na consulta `pullRequest.reviewThreads`. Não sobrou thread aberta nos PRs 2 e 3.

| Thread | PR | Veredito | SHA | Teste | Resolvida |
| :----- | :- | :------- | :-- | :---- | :-------- |
| `r4574814695` | 2 | já resolvido; a asserção de `--workspace` entrou agora | comportamento `cbf20f78779a`; asserção `73c5a43c073e` | `CloudRuntimeTest.test_cold_ask_send_keeps_the_mode_from_the_persona_file` | sim |
| `r4574814701` | 2 | já resolvido | `cbf20f78779a` | `CloudRuntimeTest.test_a_failed_communicate_kills_the_agent_after_the_key_file_exists` | sim |
| `r4574861239` | 3 | já resolvido | `d91e6ac788f8` | `ByExecutionTest.test_token_total_sums_the_measure_object_without_the_cache_windows` (espera 47) | sim |
| `r4574861243` | 3 | já resolvido | `d91e6ac788f8` | `ByExecutionTest.test_the_agent_is_the_runtime_when_the_turn_has_no_agent` (`grok`, e `ausente` sem os dois campos) | sim |
| `r4615998992` | 3 | já resolvido; o teste que trava a ausência entrou agora | remoção `9b107857296c`; teste `b26bc72415ce` | `ContractTest.test_the_port_sources_do_not_name_an_adr` | sim |

O `b26bc72415ce3e06b3e57c23830d774494219396` está na pr-a. O merge `c4b4e2bcb396f5943999b12656038403eb6b5da7` o traz para a pr-b. Autor e committer dos dois, e do `73c5a43c073e819381d0ff37c0b11e016c016a94`: Bob The Builder `<bob@brza.dev>`.

## Push

`git push` sem `--force`. A pr-a foi de `9b10785` a `b26bc72`. A pr-b foi de `60076cc` a `c4b4e2b`. A `master` continua `6a8ec5fe8010b216200f80308cea762b4e053e66`.

O PR 2 ficou `mergeable: true` e `mergeable_state: clean`, head `c4b4e2bcb396f5943999b12656038403eb6b5da7`, base `builder/pln-026-pr-a` em `b26bc72415ce3e06b3e57c23830d774494219396`. O PR 3 também ficou `clean`, head `b26bc72415ce3e06b3e57c23830d774494219396`.

## Fora do workspace

- **O quê e onde:** commits e push no `brza-workflow`, branches `builder/pln-026-pr-b` (`c4b4e2bcb396f5943999b12656038403eb6b5da7`) e `builder/pln-026-pr-a` (`b26bc72415ce3e06b3e57c23830d774494219396`). A `master` não foi movida.
- **O risco:** quem mergear o PR 2 leva a pr-a rebasada, os arquivos do PR 1 e os dois testes novos. O comportamento de produto desses dois testes já estava nos commits anteriores.
- **Estado:** ativo no `origin`.
- **Como desfazer:** `git revert -m 1` dos merges `090ea7810b288a394c71fc2bc87f2e0aaa4b1c96` e `c4b4e2bcb396f5943999b12656038403eb6b5da7`, e `git revert` de `73c5a43c073e819381d0ff37c0b11e016c016a94` e `b26bc72415ce3e06b3e57c23830d774494219396`, com push normal. Sem `--force`.
