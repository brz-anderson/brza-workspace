---
scope:
  - workspace
tags:
  - tooling
refs:
  - PLN-027
---

# O P2 do PLN-027 inventaria o que sobe das três skills e do skillkit

Inventário arquivo por arquivo da `workstream/playground` `ed4bb7e9862d807e8fbafed0b425af45ff927496`. Cobre `meeting-runner` (76), `plan-runner` (39), `screen-artboards` (22) e `.claude/scripts/` (13: o `skillkit`, o README e os testes do kit). Nenhum arquivo nomeia Bob. Nenhum importa `CloudRuntime`. O `brza-workflow` não foi editado.

O markdown da norma usa placeholder do manifesto. O Python do `core/` não pode levar `{{ }}`: o teste de ouro recusa placeholder de `workspace`, `author` e `code` em `.py`. Onde o script precisa do dono ou do repositório, lê o manifesto em execução.

Contagem: 46 sobem como estão, 96 sobem generalizados, 7 ficam de fora. Um arquivo pede decisão e não entra nessa conta.

## Contagem

| Pasta | Como está | Generalizado | Fora | Decisão |
| :-- | --: | --: | --: | --: |
| meeting-runner | 22 | 54 | 0 | 0 |
| plan-runner | 5 | 27 | 7 | 0 |
| screen-artboards | 12 | 9 | 0 | 1 |
| skillkit e testes do kit | 7 | 6 | 0 | 0 |

## O que pede decisão

`.claude/skills/screen-artboards/scripts/packs/brza-studio.json` é o snapshot das cores deste produto, com sha256 e `origin.file` em `~/Projects/brza-studio`. Não cabe no `core/` com esse nome: o json não é renderizado, então um placeholder não seria trocado, e o arquivo com o nome deste produto iria a todo workspace.

Recomendação do inventário, para a R2: o snapshot fica de fora. No lugar sobe um `packs/example.json` mínimo, sem caminho de máquina e sem as cores desta casa. A outra saída é pôr as cores atuais nesse exemplo, ainda sem caminho e sem sha de máquina. Até a R2, o P6 não copia o snapshot. O `neutral.json` sobe como está. O `tokens.py` sobe generalizado nos dois casos.

## Arquivo por arquivo

### meeting-runner

- `.claude/skills/meeting-runner/SKILL.md` — **generalizado.** Anderson vira {{workspace.owner}}. O nome do repositório de workflow sai do texto. Playground vira {{workspace.branch}}. Carvão em Brasa e MCP remoto saem. A citação de plano deste workspace sai. A palavra workstream fica.
- `.claude/skills/meeting-runner/evals/evals.json` — **generalizado.** Anderson vira um dono genérico. Brza-workspace sai do texto. O checkout deixa de ser .worktrees/playground. Carvão em Brasa e MCP remoto saem.
- `.claude/skills/meeting-runner/references/briefing.md` — **generalizado.** Anderson vira {{workspace.owner}}. O nome do repositório de workflow sai do texto. Carvão em Brasa e MCP remoto saem. A palavra workstream fica.
- `.claude/skills/meeting-runner/references/closing.md` — **generalizado.** Anderson vira {{workspace.owner}}. Carvão em Brasa e MCP remoto saem. A citação de plano deste workspace sai. A palavra workstream fica.
- `.claude/skills/meeting-runner/references/narration.md` — **generalizado.** Anderson vira {{workspace.owner}}. Carvão em Brasa e MCP remoto saem. A citação de plano deste workspace sai.
- `.claude/skills/meeting-runner/references/persona-worklog.md` — **generalizado.** Anderson vira {{workspace.owner}}. Carvão em Brasa e MCP remoto saem.
- `.claude/skills/meeting-runner/references/persona.md` — **generalizado.** Anderson vira {{workspace.owner}}. O checkout deixa de ser .worktrees/playground. Carvão em Brasa e MCP remoto saem.
- `.claude/skills/meeting-runner/references/proposal.md` — **generalizado.** Anderson vira {{workspace.owner}}. Carvão em Brasa e MCP remoto saem.
- `.claude/skills/meeting-runner/references/round-request.md` — **generalizado.** Anderson vira {{workspace.owner}}. Carvão em Brasa e MCP remoto saem.
- `.claude/skills/meeting-runner/references/synthesis.md` — **generalizado.** Anderson vira {{workspace.owner}}. Carvão em Brasa e MCP remoto saem. A citação de plano deste workspace sai.
- `.claude/skills/meeting-runner/scripts/_kit.py` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/meeting-runner/scripts/check_briefing.py` — **generalizado.** O exemplo de rótulo que não é número de fato deixa de usar o número de um plano deste workspace. A regex fica.
- `.claude/skills/meeting-runner/scripts/common.py` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/meeting-runner/scripts/launch_persona.py` — **generalizado.** A docstring e a mensagem de via removida deixam de citar plano. O comentário do checkout deixa de usar .worktrees/playground.
- `.claude/skills/meeting-runner/scripts/panel.py` — **generalizado.** O título «Para Anderson decidir» passa a ler workspace.owner do manifesto em execução. O .py não leva placeholder.
- `.claude/skills/meeting-runner/scripts/runtime_memory_check.py` — **generalizado.** A docstring deixa de citar plano. A palavra workstream fica: é o termo da norma.
- `.claude/skills/meeting-runner/scripts/sessions_map.py` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/meeting-runner/scripts/tally.py` — **generalizado.** O exemplo de manifesto troca o decisor, o id da reunião (MCP remoto) e o checkout .worktrees/playground por valores genéricos.
- `.claude/skills/meeting-runner/scripts/tests/_paths.py` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/codex/2026/11/07/rollout-2026-11-07T21-19-25-prov-atalho.jsonl` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/codex/2026/11/07/rollout-2026-11-07T21-19-25-prov-regua.jsonl` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/estado-r3.json` — **generalizado.** Anderson vira um dono genérico. Carvão em Brasa e MCP remoto saem.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/measurements-mini.jsonl` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/p7/briefing.md` — **generalizado.** Anderson vira um dono genérico. Brza-studio deixa de ser nome fixo. O nome do repositório de workflow sai do texto. ~/Projects sai. O checkout deixa de ser .worktrees/playground. A citação de plano deste workspace sai.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/p7/estado-r3.json` — **generalizado.** Anderson vira um dono genérico. Brza-studio deixa de ser nome fixo.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/p7/launch-prumo.log` — **generalizado.** Brza-workspace sai do texto. O caminho absoluto de /Users sai. O checkout deixa de ser .worktrees/playground.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/p7/launch-relance.log` — **generalizado.** Brza-workspace sai do texto. O caminho absoluto de /Users sai. O checkout deixa de ser .worktrees/playground.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/p7/launch-trava.log` — **generalizado.** Brza-workspace sai do texto. O caminho absoluto de /Users sai. O checkout deixa de ser .worktrees/playground.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/p7/reuniao.json` — **generalizado.** Anderson vira um dono genérico. O checkout deixa de ser .worktrees/playground.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/p7/rodada-2.md` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/p7/rodada-3.md` — **generalizado.** Anderson vira um dono genérico.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/p7/sintese-3.json` — **generalizado.** Brza-studio deixa de ser nome fixo.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/p7/worklogs/prumo.md` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/p7/worklogs/relance.md` — **generalizado.** Anderson vira um dono genérico.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/p7/worklogs/trava-commitado.md` — **generalizado.** Anderson vira um dono genérico. Brza-studio deixa de ser nome fixo.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/p7/worklogs/trava.md` — **generalizado.** Anderson vira um dono genérico. Brza-studio deixa de ser nome fixo.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/reuniao-carvao.json` — **generalizado.** Anderson vira um dono genérico. O checkout deixa de ser .worktrees/playground. Carvão em Brasa e MCP remoto saem.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/reuniao-mcp-remoto.json` — **generalizado.** Anderson vira um dono genérico. O checkout deixa de ser .worktrees/playground. Carvão em Brasa e MCP remoto saem.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/review/b.md` — **generalizado.** A citação de plano deste workspace sai.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/review/b2.md` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/sessions-mini.jsonl` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/tev1/estado-r1.json` — **generalizado.** Anderson vira um dono genérico.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/tev1/estado-r2.json` — **generalizado.** Anderson vira um dono genérico.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/tev1/estado-r3.json` — **generalizado.** Anderson vira um dono genérico.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/tev1/estado-r4.json` — **generalizado.** Anderson vira um dono genérico.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/tev1/estado-r5.json` — **generalizado.** Anderson vira um dono genérico. O nome do repositório de workflow sai do texto. A citação de plano deste workspace sai.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/tev1/reuniao.json` — **generalizado.** Anderson vira um dono genérico. O checkout deixa de ser .worktrees/playground.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/tev1/sintese-1.json` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/tev1/sintese-2.json` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/tev1/sintese-3.json` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/tev1/sintese-4.json` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/tev1/sintese-5.json` — **generalizado.** O nome do repositório de workflow sai do texto. A citação de plano deste workspace sai.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/tev1/sintese-final.json` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/v2/logs/pln017-smoke-close.log` — **generalizado.** O nome do arquivo deixa de citar o plano da reunião. O conteúdo fica.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/v2/logs/pln017-smoke-initial-wait.log` — **generalizado.** Anderson vira um dono genérico. Brza-studio deixa de ser nome fixo. O caminho absoluto de /Users sai. O checkout deixa de ser .worktrees/playground. A citação de plano deste workspace sai.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/v2/logs/pln017-smoke-open.log` — **generalizado.** Brza-workspace sai do texto. O caminho absoluto de /Users sai. A citação de plano deste workspace sai.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/v2/logs/pln017-smoke-send.log` — **generalizado.** O nome do arquivo deixa de citar o plano da reunião. O conteúdo fica.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/v2/logs/pln017-smoke-usage-after-release.log` — **generalizado.** O nome do arquivo deixa de citar o plano da reunião. O conteúdo fica.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/v2/mailbox-all.json` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/v2/pure-claude-after-deadline.json` — **generalizado.** Brza-workspace sai do texto. O caminho absoluto de /Users sai.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/v2/pure-claude-show.json` — **generalizado.** Brza-workspace sai do texto. O caminho absoluto de /Users sai.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/v2/pure-grok-show.json` — **generalizado.** Brza-workspace sai do texto. O caminho absoluto de /Users sai.
- `.claude/skills/meeting-runner/scripts/tests/fixtures/v2/smoke-sessions.jsonl` — **generalizado.** Brza-workspace sai do texto. O caminho absoluto de /Users sai.
- `.claude/skills/meeting-runner/scripts/tests/p7.py` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/meeting-runner/scripts/tests/test_check_briefing.py` — **generalizado.** O nome do repositório de workflow sai do texto. ~/Projects sai. A citação de plano deste workspace sai.
- `.claude/skills/meeting-runner/scripts/tests/test_integration_v2.py` — **generalizado.** O nome do repositório de workflow sai do texto. ~/Projects sai. O checkout deixa de ser .worktrees/playground.
- `.claude/skills/meeting-runner/scripts/tests/test_launch_persona.py` — **generalizado.** O checkout deixa de ser .worktrees/playground. A citação de plano deste workspace sai.
- `.claude/skills/meeting-runner/scripts/tests/test_painel_automatico.py` — **generalizado.** Anderson vira um dono genérico.
- `.claude/skills/meeting-runner/scripts/tests/test_panel.py` — **generalizado.** Anderson vira um dono genérico.
- `.claude/skills/meeting-runner/scripts/tests/test_panel_v2.py` — **generalizado.** Anderson vira um dono genérico.
- `.claude/skills/meeting-runner/scripts/tests/test_runtime_memory_check.py` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/meeting-runner/scripts/tests/test_sessions_map.py` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/meeting-runner/scripts/tests/test_tally.py` — **generalizado.** O checkout deixa de ser .worktrees/playground. Carvão em Brasa e MCP remoto saem.
- `.claude/skills/meeting-runner/scripts/tests/test_tally_v2.py` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/meeting-runner/scripts/tests/test_wait_round.py` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/meeting-runner/scripts/wait_round.py` — **generalizado.** A docstring deixa de citar plano. O comportamento fica.

### plan-runner

- `.claude/skills/plan-runner/SKILL.md` — **generalizado.** Anderson vira {{workspace.owner}}. Brza-studio vira {{code.name}}. Brza-workspace vira {{workspace.name}}. ~/Projects sai. Playground vira {{workspace.branch}}. A citação de plano deste workspace sai. A palavra workstream fica.
- `.claude/skills/plan-runner/evals/evals.json` — **generalizado.** Anderson vira um dono genérico. Brza-studio deixa de ser nome fixo.
- `.claude/skills/plan-runner/references/close.md` — **generalizado.** Anderson vira {{workspace.owner}}. Brza-studio vira {{code.name}}.
- `.claude/skills/plan-runner/references/conduct.md` — **generalizado.** Anderson vira {{workspace.owner}}. Brza-studio vira {{code.name}}. A palavra workstream fica.
- `.claude/skills/plan-runner/references/consultants.md` — **generalizado.** Anderson vira {{workspace.owner}}. A citação de plano deste workspace sai.
- `.claude/skills/plan-runner/references/design.md` — **generalizado.** Anderson vira {{workspace.owner}}. Brza-studio vira {{code.name}}. A citação de plano deste workspace sai.
- `.claude/skills/plan-runner/references/narration.md` — **generalizado.** Anderson vira {{workspace.owner}}. A citação de plano deste workspace sai.
- `.claude/skills/plan-runner/references/open-and-plan.md` — **generalizado.** Anderson vira {{workspace.owner}}. Brza-studio vira {{code.name}}. A citação de plano deste workspace sai. A palavra workstream fica.
- `.claude/skills/plan-runner/references/plan-template.md` — **generalizado.** Anderson vira {{workspace.owner}}. Brza-studio vira {{code.name}}.
- `.claude/skills/plan-runner/references/review.md` — **generalizado.** Anderson vira {{workspace.owner}}. Brza-studio vira {{code.name}}.
- `.claude/skills/plan-runner/references/step-request.md` — **generalizado.** Anderson vira {{workspace.owner}}. Brza-studio vira {{code.name}}. Brza-workspace vira {{workspace.name}}. A citação de plano deste workspace sai. A palavra workstream fica.
- `.claude/skills/plan-runner/scripts/_kit.py` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/plan-runner/scripts/close_check.py` — **generalizado.** A docstring deixa de citar plano. A marca do repositório de código na evidência passa a usar code.name do manifesto. O for-each-ref de workstream fica.
- `.claude/skills/plan-runner/scripts/consult.py` — **generalizado.** A docstring deixa de citar plano. Onde o texto nomeia o dono, o Python lê workspace.owner do manifesto.
- `.claude/skills/plan-runner/scripts/executor.py` — **generalizado.** A docstring deixa de citar plano. brza-workspace, brza-studio e o checkout irmão brza-studio/.worktrees passam a workspace.name, code.name e code.path lidos do manifesto em execução.
- `.claude/skills/plan-runner/scripts/plan_md.py` — **generalizado.** A docstring deixa de citar plano. O comportamento fica.
- `.claude/skills/plan-runner/scripts/plan_panel.py` — **generalizado.** A docstring deixa de citar plano. O comportamento fica.
- `.claude/skills/plan-runner/scripts/plan_state.py` — **generalizado.** A docstring deixa de citar plano. O comportamento fica.
- `.claude/skills/plan-runner/scripts/round_log.py` — **generalizado.** A docstring deixa de citar plano. O exemplo «workstream playground» vira um workstream genérico.
- `.claude/skills/plan-runner/scripts/step_request.py` — **generalizado.** A docstring deixa de citar plano. O checkout deixa de ser o irmão fixo brza-studio/.worktrees e passa a code.path do manifesto. As frases brza-workspace, brza-studio e Anderson passam a workspace.name, code.name e workspace.owner.
- `.claude/skills/plan-runner/scripts/tests/_exec.py` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/plan-runner/scripts/tests/_paths.py` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/plan-runner/scripts/tests/fixtures/quota-real.json` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/plan-runner/scripts/tests/fixtures/raiz/plans/PLN-017-a-reuniao-multiagente-como-fluxo-replicavel/PLN-017-design-cli.md` — **fora.** Cópia das notas deste workspace (planos da reunião e do plano coordenado). O teste que lia a pasta passa a montar o plano com plan_tmp.
- `.claude/skills/plan-runner/scripts/tests/fixtures/raiz/plans/PLN-017-a-reuniao-multiagente-como-fluxo-replicavel/PLN-017-design-painel.md` — **fora.** Cópia das notas deste workspace (planos da reunião e do plano coordenado). O teste que lia a pasta passa a montar o plano com plan_tmp.
- `.claude/skills/plan-runner/scripts/tests/fixtures/raiz/plans/PLN-017-a-reuniao-multiagente-como-fluxo-replicavel/PLN-017-design-skill.md` — **fora.** Cópia das notas deste workspace (planos da reunião e do plano coordenado). O teste que lia a pasta passa a montar o plano com plan_tmp.
- `.claude/skills/plan-runner/scripts/tests/fixtures/raiz/plans/PLN-017-a-reuniao-multiagente-como-fluxo-replicavel/PLN-017-design.md` — **fora.** Cópia das notas deste workspace (planos da reunião e do plano coordenado). O teste que lia a pasta passa a montar o plano com plan_tmp.
- `.claude/skills/plan-runner/scripts/tests/fixtures/raiz/plans/PLN-017-a-reuniao-multiagente-como-fluxo-replicavel/PLN-017-plan.md` — **fora.** Cópia das notas deste workspace (planos da reunião e do plano coordenado). O teste que lia a pasta passa a montar o plano com plan_tmp.
- `.claude/skills/plan-runner/scripts/tests/fixtures/raiz/plans/PLN-021-o-plano-coordenado-e-os-artboards/PLN-021-design.md` — **fora.** Cópia das notas deste workspace (planos da reunião e do plano coordenado). O teste que lia a pasta passa a montar o plano com plan_tmp.
- `.claude/skills/plan-runner/scripts/tests/fixtures/raiz/plans/PLN-021-o-plano-coordenado-e-os-artboards/PLN-021-plan.md` — **fora.** Cópia das notas deste workspace (planos da reunião e do plano coordenado). O teste que lia a pasta passa a montar o plano com plan_tmp.
- `.claude/skills/plan-runner/scripts/tests/mini.py` — **generalizado.** Anderson vira um dono genérico. O checkout deixa de ser .worktrees/playground.
- `.claude/skills/plan-runner/scripts/tests/test_close_check.py` — **generalizado.** Brza-studio deixa de ser nome fixo. Brza-workspace sai do texto. A citação de plano deste workspace sai.
- `.claude/skills/plan-runner/scripts/tests/test_consult.py` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/plan-runner/scripts/tests/test_executor.py` — **generalizado.** Brza-studio deixa de ser nome fixo. Brza-workspace sai do texto.
- `.claude/skills/plan-runner/scripts/tests/test_plan_md.py` — **generalizado.** Anderson vira um dono genérico. A citação de plano deste workspace sai.
- `.claude/skills/plan-runner/scripts/tests/test_plan_panel.py` — **generalizado.** Anderson vira um dono genérico.
- `.claude/skills/plan-runner/scripts/tests/test_plan_state.py` — **generalizado.** Anderson vira um dono genérico. Brza-workspace sai do texto. A citação de plano deste workspace sai.
- `.claude/skills/plan-runner/scripts/tests/test_round_log.py` — **generalizado.** O checkout deixa de ser .worktrees/playground. A citação de plano deste workspace sai.
- `.claude/skills/plan-runner/scripts/tests/test_step_request.py` — **generalizado.** Brza-studio deixa de ser nome fixo. Brza-workspace sai do texto. O checkout deixa de ser .worktrees/playground. A citação de plano deste workspace sai.

### screen-artboards

- `.claude/skills/screen-artboards/SKILL.md` — **generalizado.** Anderson vira {{workspace.owner}}. O pacote deixa de se chamar brza-studio: a norma traz neutral e example, e o pacote do código sai do extract. A citação de plano sai.
- `.claude/skills/screen-artboards/evals/evals.json` — **generalizado.** O eval deixa de exigir o id de pacote brza-studio.
- `.claude/skills/screen-artboards/references/chat-rules.md` — **generalizado.** O exemplo deixa de fixar o pacote brza-studio.
- `.claude/skills/screen-artboards/references/design-round.md` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/screen-artboards/references/frames.md` — **generalizado.** A citação de plano sai. O exemplo de pacote deixa de ser brza-studio.
- `.claude/skills/screen-artboards/references/tokens.md` — **generalizado.** A citação de plano sai. ~/Projects/brza-studio vira o code.path do manifesto, passado ao extract. O id brza-studio deixa de ser o único pacote.
- `.claude/skills/screen-artboards/scripts/_kit.py` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/screen-artboards/scripts/artboard.py` — **generalizado.** O atalho pack id igual a brza-studio vira o campo live_chat_tokens do pacote. O desktop deixa de depender do nome deste produto.
- `.claude/skills/screen-artboards/scripts/frames/android.html` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/screen-artboards/scripts/frames/browser.html` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/screen-artboards/scripts/frames/iphone.html` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/screen-artboards/scripts/frames/macos.html` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/screen-artboards/scripts/frames/windows.html` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/screen-artboards/scripts/packs/brza-studio.json` — **decisão.** Snapshot das cores, dos sha256 e de ~/Projects deste produto. O json do core não é renderizado. A saída fica na D2 do plano.
- `.claude/skills/screen-artboards/scripts/packs/neutral.json` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/screen-artboards/scripts/tests/_paths.py` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/screen-artboards/scripts/tests/fixtures/mini-deriva.css` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/screen-artboards/scripts/tests/fixtures/mini-theme.ts` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/screen-artboards/scripts/tests/fixtures/mini.css` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/skills/screen-artboards/scripts/tests/test_artboard.py` — **generalizado.** A asserção deixa de exigir o id brza-studio e passa a exigir o campo live_chat_tokens, ou o pacote de exemplo.
- `.claude/skills/screen-artboards/scripts/tests/test_tokens.py` — **generalizado.** A asserção deixa de exigir o id brza-studio.
- `.claude/skills/screen-artboards/scripts/tokens.py` — **generalizado.** BRZA_SOURCES com ~/Projects/brza-studio sai. O extract usa --src ou code.path do manifesto, e o ramo que só existe para o id brza-studio sai. Os nomes extras deste CSS passam a vir do pacote, não de constante com o nome do produto.

### skillkit e testes do kit

- `.claude/scripts/README.md` — **generalizado.** A prosa deixa de dizer playground e deixa de citar plano. O contrato do kit fica.
- `.claude/scripts/skillkit/__init__.py` — **generalizado.** A docstring deixa de dizer que o código é da playground e deixa de citar plano.
- `.claude/scripts/skillkit/measure.py` — **generalizado.** A docstring deixa de citar plano. O comportamento fica.
- `.claude/scripts/skillkit/paths.py` — **generalizado.** A docstring deixa de citar plano. O comportamento fica.
- `.claude/scripts/skillkit/sessions_cli.py` — **generalizado.** A docstring deixa de citar plano. O comportamento fica.
- `.claude/scripts/skillkit/sessions_map.py` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/scripts/skillkit/visual.py` — **generalizado.** A docstring deixa de citar plano. O comportamento fica.
- `.claude/scripts/tests/_paths.py` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/scripts/tests/test_measure.py` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/scripts/tests/test_paths.py` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/scripts/tests/test_sessions_cli.py` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/scripts/tests/test_sessions_map.py` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.
- `.claude/scripts/tests/test_visual.py` — **como está.** Não nomeia dono, casa, caminho de máquina, branch playground nem plano deste workspace.

## O que esta sessão não fez

Não abriu PR e não executou o P3. A proposta de contagem das reuniões e dos planos está no [PLN-027: O plan-runner coordenado, a meeting-runner e a screen-artboards entram na norma sem o que é só deste workspace](../../plans/PLN-027-plan-runner-e-meeting-runner-na-norma/PLN-027-plan.md), na D5, e ainda não foi confirmada.

