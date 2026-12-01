---
status: in_progress
phase: execution
origin: request
description: O plan-runner coordenado, a meeting-runner e a screen-artboards da playground entram no core do brza-workflow, sem caminho, plano ou nome que sejam só deste workspace.
ready: "não — P4 espera duas reuniões reais sem desvio (0/2) e P5 e P6 esperam dois planos reais sem desvio (0/2); isso trava esses três passos. O P3 está livre e não foi aberto. A D5, de como contar, ainda não foi confirmada"
estimate_h: 14
executed_h: 2
remaining_h: 12
priority: medium
scope:
  - workspace
  - brza-workflow
opened: 2026-12-01
owner: Anderson
tags:
  - tooling
  - planning
---

# PLN-027: O plan-runner coordenado, a meeting-runner e a screen-artboards entram na norma sem o que é só deste workspace

- **Retomar:** a R1 está respondida e o P2 fechou no inventário. Próximo: o P3, que esta sessão não abre. P4 está em 0/2 reuniões reais sem desvio. P5 e P6 estão em 0/2 planos reais sem desvio. A D5 propõe como contar, e ainda não foi confirmada.

## Pedido

- **Origem:** pedido livre, na sessão de 2026-12-01, com a confirmação da fonte no mesmo dia. A issue [A meeting-runner chega ao core depois de duas reuniões sem desvio](../../work/issues/promocao-da-meeting-runner-apos-duas-reunioes-sem-desvio.md) e os planos [PLN-017: A reunião multiagente com personas roda como fluxo replicável: skill, `brza sessions` e painel no chat](../PLN-017-a-reuniao-multiagente-como-fluxo-replicavel/PLN-017-plan.md) e [PLN-021: O plano roda por uma sessão coordenadora, com scripts de apoio e artboards de tela](../PLN-021-o-plano-coordenado-e-os-artboards/PLN-021-plan.md) são a régua já escrita; não são a origem.

"O Anderson quer subir as skills plan-runner e meeting-runner para a norma. NESTA RODADA, NÃO implemente nada nos repos de produto. Só investigue e escreva o plano."

"O Anderson confirmou: as duas skills, plan-runner e meeting-runner, estão na `workstream/playground` do brza-workspace. Use essa branch como fonte das duas."

O plano pede, no mesmo pedido: achar arquivos e dependências que não podem ir à norma; a regra de promoção e o que falta, com caminho e SHA; o estado da `master` do `brza-workflow` depois dos PRs #1, #2 e #3, e se a correção do gate 3 (`session-state`) bloqueia; passos pequenos, critério de aceite por passo, revisão xhigh e checagem de compatibilidade com o `brza-studio` e os outros consumidores contra a `master` em cada passo; PRs contra a `master` do `brza-workflow`, sem merge pelo agente; questões abertas; comentário e docstring do código futuro sem citar plano, passo ou decisão.

### Cobertura

| Origem | Critério de aceite | Passo | Teste (nível) |
| :----- | :----------------- | :---- | :------------ |
| `Pedido 1` (onde está cada skill e o que não sobe) | As duas skills e o `skillkit` estão no Terreno, com a dependência que a norma não pode carregar | Terreno | `git show ed4bb7e:<caminho>` (conferência do SHA) |
| `Pedido 2` (regra de promoção) | O critério, a contagem e o que falta estão no D4, cada um com caminho e SHA | D4 | a issue e os planos citados, no SHA do Terreno |
| `Pedido 3` (master e gate 3) | A `master` `dc81199` contém os três PRs, e o D4 diz se o gate 3 bloqueia a fonte da playground | D4 | `git merge-base --is-ancestor` e `gh pr list` (conferência do SHA) |
| `Pedido 4` (plano, passos, revisão, compatibilidade, PR sem merge) | Cada passo de código tem aceite de revisão xhigh, checagem contra a `master` dos consumidores e PR sem merge pelo agente | P3, P4, P5, P6 | o diff do PR e o comando do aceite |
| `Pedido 5` (questões abertas) | A R1 está respondida em 2026-12-01, 11h55, na Entrevista | R1 | este arquivo, seção Entrevista |
| `Pedido 6` (código futuro sem citar plano) | Docstring e comentário do PR não nomeiam plano, passo nem decisão | P3, P4, P5, P6 | `git grep` no diff do PR |

### Fora de escopo

- **Implementar em repositório de produto nesta rodada e nas seguintes deste plano.** O `brza-studio` entra só na checagem de compatibilidade, contra a `master`, sem patch.
- **Merge pelo agente.** O PR fica aberto. Quem integra na `master` do `brza-workflow` é Anderson.
- **O transporte `cloud`.** A R1.3 o deixou de fora. Continua só na `builder/bob-the-builder`, em `cloud_transport.py`. Este plano não o promove.
- **A correção do gate 3.** Os commits estão na branch `builder/pln-026-gate3` do `brza-workflow`. Este plano não a reescreve.
- **A colisão dos dois `PLN-026`.** Um na `builder/bob-the-builder`, outro na `workstream/studio`. O número deste plano é o seguinte livre, `PLN-027`.
- **Outra empresa.** Nenhum nome, remoto ou caminho fora de `brza-workspace`, `brza-workflow` e `brza-studio`.

## Restrições

- **A fonte das duas skills é só `workstream/playground` em `ed4bb7e`.** A cópia da `builder/bob-the-builder` não é fonte.
- **Comentário e docstring do código que os passos gravarem descrevem o comportamento.** Não citam plano, passo nem decisão.
- **O índice `.brza/index.jsonl` da `master` não é editado por esta sessão.** O número `PLN-027` é o maior ausente nas refs e no índice; `brza note plan-open` escreveria na `master`.

## Pré-requisitos

- **A `master` do `brza-workflow` é `dc81199155ba96fcb015b2e9841cba85c34cd969`, e `6a8ec5fe8010b216200f80308cea762b4e053e66` é ancestral.** Conferido em 2026-12-01. Sem isso, P3 não abre: o PR sairia de uma `master` anterior aos PRs #1, #2 e #3.
- **O gate 3 não está nessa `master`.** Não trava este plano: a R1.3 deixou o transporte `cloud` de fora, e a fonte da playground não chama `CloudRuntime`.
- **Duas reuniões reais sem desvio, contadas como a D5 propõe e Anderson confirmar.** P4 não abre com a contagem em zero. Smoke não conta.
- **Dois planos reais sem desvio, pela mesma régua.** P5 e P6 não abrem com a contagem em zero. Os dois passos são o mesmo conjunto: nenhum PR dos dois mergido antes de o outro estar aberto.

## Entrevista

### Rodada 1 — o que entra na norma, e com qual régua (enviada 2026-12-01)

**Apresentado antes:** o Terreno. As duas skills saem da `workstream/playground` `ed4bb7e`. A meeting-runner está em zero de duas reuniões reais sem desvio. O plan-runner não tinha número fixado. O transporte `cloud` não está nessa fonte. A `screen-artboards` está na playground e o `plan-runner` de lá a chama.

Respondida em 2026-12-01, 11h55, por Anderson.

1. **Meeting-runner.** Opções, com o preço apresentado:
   - esperar duas reuniões reais sem desvio, pela issue, com a contagem ainda em zero; smoke não conta (recomendada) — custo: o P4 não abre até a segunda reunião estar registrada; se paga: quando essa reunião fechar, o `core/` não herda um fluxo que a própria régua ainda não viu sem desvio;
   - dispensar a régua por frase nesta R1 e abrir o P4 com zero reuniões — custo: a issue deixa de ser a trava, e o `core/` recebe a skill antes do uso real; se paga: agora, se a publicação do texto for o objetivo e o uso real vier depois.

   **Decidido — esperar.** "A meeting-runner espera as duas reuniões reais sem desvio."

2. **Plan-runner.** Opções, com o preço apresentado:
   - a R1 fixa a mesma régua, dois planos reais sem desvio, e o P5 espera os dois (recomendada) — custo: a v1 permanece no `core/` até esses planos; se paga: na promoção, com o número que o plano do protótipo deixou para uma rodada;
   - dispensar e trocar a v1 no mesmo momento da meeting-runner — custo: todo workspace que sincroniza passa a coordenar plano por `brza sessions` sem um plano real sem desvio; se paga: agora, se a troca da v1 for o objetivo.

   **Decidido — a mesma régua.** "A plan-runner ganha a mesma régua, dois planos reais sem desvio."

3. **Transporte `cloud`.** Opções, com o preço apresentado:
   - não entra; a fonte é a playground, e o gate 3 não está na `master` (recomendada) — custo: `--transport cloud` continua só na `builder/bob-the-builder`; se paga: agora, porque o P4 não depende do gate 3;
   - entra num PR posterior, só depois de `0f391f4` estar na `master` — custo: mais um PR, em cima do runtime; se paga: quando o cloud for norma, com o close que recusa chat e chave sobrando.

   **Decidido — não entra agora.** "O transporte cloud não entra agora."

4. **`screen-artboards`.** Opções, com o preço apresentado:
   - não sobe; o `plan-runner` no `core/` não exige a pasta (recomendada) — custo: protótipo de tela continua na playground; se paga: agora, o pedido nomeou duas skills;
   - sobe no mesmo conjunto — custo: generalizar também `scripts/packs/brza-studio.json` e o extrator; se paga: se o desenho de tela tiver de funcionar no dia em que o `plan-runner` chegar ao `core/`.

   **Decidido — sobe junto.** "A screen-artboards sobe junto, no mesmo conjunto." O pacote `brza-studio.json` entra no inventário. A forma do pacote que sobe está na D2 e pede a R2.

## Desenho

### O que este desenho assume

- **R1.1:** a meeting-runner espera duas reuniões reais sem desvio. O P4 não abre antes.
- **R1.2:** o plan-runner tem a mesma régua, dois planos reais sem desvio. O P5 não abre antes.
- **R1.3:** o transporte `cloud` não entra neste plano.
- **R1.4:** a `screen-artboards` sobe no mesmo conjunto do plan-runner, no P6. O P6 espera a mesma régua do P5.
- **Fonte:** as três skills e o `skillkit` saem de `workstream/playground` `ed4bb7e`, como Anderson confirmou em 2026-12-01.
- **Destino dos arquivos:** `core/` do `brza-workflow`, renderizado pelo `brza sync`. `templates/` não ganha cópia: o init escreveria uma skill que o sync depois não atualiza.
- **PR:** cada passo de código abre um PR contra a `master` do `brza-workflow`. O agente não faz merge.
- **Prova de cada PR:** revisão xhigh do diff, e a checagem de compatibilidade do passo, contra a `master` do `brza-studio` e contra o render do `core/` no consumidor que o teste de ouro já trava (`brza-workspace`).
- **Código futuro:** docstring e comentário não citam plano, passo nem decisão.

### Terreno

#### Onde cada skill está

- **As três estão na `workstream/playground`, ponta `ed4bb7e9862d807e8fbafed0b425af45ff927496`.** `meeting-runner` tem 76 arquivos. `plan-runner` tem 39. `screen-artboards` tem 22; o último commit da `SKILL.md` dela é `c84e802`. O último commit de cada `SKILL.md` das duas primeiras é `614ed4f` e `cc593858`.
- **A `plan-runner` também está no `core/` do `brza-workflow`, na `master` `dc81199`.** São cinco arquivos: `SKILL.md`, `close.md`, `conduct.md`, `open-and-plan.md`, `plan-template.md`. É a v1, a que o `brza sync` já distribui. A da playground é outra: traz `scripts/`, `evals/` e as references `consultants.md`, `design.md`, `narration.md`, `review.md`, `step-request.md`.
- **A `meeting-runner` não está no `brza-workflow`.** `git ls-tree` da `master` `dc81199` não tem a pasta.
- **A `builder/bob-the-builder` (`0bd5d66`) tem as duas, e não é a fonte.** O diff contra a playground tira o `plan-runner` coordenado (os scripts somem) e acrescenta só na meeting-runner `scripts/cloud_transport.py` e `scripts/tests/test_cloud_transport.py`.
- **O `brza-studio` na `master` `4989924b1b` não contém nenhuma das duas, nem `skillkit`.** A checagem de compatibilidade é de contrato, não de arquivo vendido.

#### O que as duas importam e não pode ir como está

- **`skillkit`, sete arquivos, em `.claude/scripts/skillkit/` mais `.claude/scripts/README.md`.** Não está dentro da pasta da skill. `_kit.py` põe `../../../scripts` no `sys.path`, ou o que `SKILLKIT` apontar (`.claude/skills/meeting-runner/scripts/_kit.py` e o gêmeo do `plan-runner`). O pacote se apresenta como código da playground (`skillkit/__init__.py`, commit `503eca5d`). Sem essa pasta, o import `skillkit` quebra. Módulos: `measure.py`, `paths.py`, `sessions_cli.py`, `sessions_map.py`, `visual.py`.
- **`brza sessions` v2, por subprocesso, não por biblioteca.** `launch_persona.py` monta `brza sessions <sessão> --agent --checkout --prompt-file` e `brza sessions send`. O `--status` lê `brza orchestration worker-show`. `panel.py` chama `brza sessions list --json` e `brza shot`. O `plan-runner` chama ainda `brza tree`, `brza quota` e `brza sessions` em `executor.py` e `consult.py`.
- **Não há `CloudRuntime`, `AgentRuntime` nem `--transport cloud` nessa fonte.** O grep nessas pastas, fora de fixture, não acha esses nomes. O transporte cloud está só na bob: `cloud_transport.py` importa `packages/client/bin/cloud_runtime.py` e a porta `agent_runtime` pelo `BRZA_WORKFLOW_DIR`.
- **Chaves de ambiente que o código lê:** `BRZA_BIN`, `SKILLKIT`, `ORCA_CHAT_SCRATCH_DIR`, `MR_SCRIPTS`, `MR_ROOT`, `PR_SCRIPTS`. Não há segredo gravado. O teste de integração fixa `BRZA_REGISTRY` em `/nonexistent/brza/workspaces.toml`.
- **Caminho de máquina.** `scripts/tests/test_integration_v2.py` aponta `~/Projects/brza-workflow/packages/client/bin/brza-sessions`. `step_request.py` monta o checkout como irmão `brza-studio/.worktrees/`. `launch_persona.py` e `tally.py` usam `.worktrees/playground`.
- **O que nomeia esta casa.** A `SKILL.md` da meeting-runner diz protótipo na `workstream/playground` e cita `PLN-017/R2.1`. A do `plan-runner` diz o mesmo com `PLN-021/R3.1`. As fixtures de `plan-runner/scripts/tests/fixtures/raiz/plans/` são cópia dos planos PLN-017 e PLN-021. O `evals.json` da meeting-runner fala em `brza-workspace` e worktree playground. `round_log.py` reescreve a frase "sessão do workstream playground".
- **Persona é o papel do protocolo, e também exemplo desta casa.** `references/persona.md` é molde (`‹Nome›`). A `SKILL.md` ancora o fluxo nas reuniões de 2026-11-07. Isso não entra na norma como história deste workspace. O contrato `brza sessions`, o mapa `.sessions/sessions.jsonl` e as variáveis `ORCA_*` são interface do cliente, e ficam. No markdown, o nome do workspace vai ao placeholder do manifesto (`{{workspace.name}}`, `{{code.name}}`, `{{code.path}}`, `{{workspace.owner}}`). No Python, não: o teste de ouro do `core/` recusa `{{ }}` em `.py`. O script lê o manifesto em execução.

#### A regra de promoção

- **Não há ADR.** Não há arquivo de ADR na playground nem decisão em `work/decisions/` cujo assunto seja a promoção destas skills. A nota aberta da bob, [Uma reunião SMOKE conta como o entregável das 19h do PLN-026?](../../work/decisions/pln026-justificativa-o-que-conta-como-entregavel.md), pergunta o que conta como entregável do PLN-026; não muda a régua.
- **Meeting-runner: duas reuniões reais sem desvio de fluxo.** Decidido na PLN-017/R2.1 (`PLN-017-plan.md`, commit `b7b3baa`). A issue `work/issues/promocao-da-meeting-runner-apos-duas-reunioes-sem-desvio.md` (commit `2ccb347`) repete: contar só reunião real pela integração v2, com painel e encerramento; smoke não conta; testes não substituem reunião. **Contagem escrita: zero.** A P7 teve 19 desvios e usou scripts v1. O `REV-023` registra que nenhuma reunião real rodou pelos verbos v2.
- **As atas SMOKE do PLN-026 não entram nessa contagem.** O plano da bob (`275fe8a`, ponta da branch `0bd5d66`) marca as atas de 2026-11-14 como SMOKE e diz que não contam. Não há, na playground, registro posterior que tire a contagem de zero.
- **Plan-runner: a promoção está fora do PLN-021, e o número não foi fixado.** `PLN-021-plan.md` (commit `b7b3baa`) põe no fora de escopo: a subida ao `core/` vem depois de o protótipo conduzir planos reais sem desvio, "como na meeting-runner (PLN-017/R2.1); o critério de promoção é da rodada que o fixar." Essa rodada não está no plano. O que está cumprido é o protótipo na branch, não a régua.
- **Zonas.** `brza-workflow/README.md` na `master` `dc81199`: `core/` vai ao workspace pelo `brza sync`, renderizado; `templates/` só no `brza init`; `packages/client/` só com `packages = ["client"]` (é onde estão `brza-sessions`, `cloud_runtime.py` e `agent_runtime.py`); `packages/mcp/` e `bin/` não são copiados. `core/work/README.md` chama de zonas `work/` e `wiki/`; isso é a norma das notas, não o pacote que o workflow distribui. O teste de ouro `tests/hooks/test_golden_render.py` confere o `core/` renderizado contra a norma do `brza-workspace`.

#### A master depois dos PRs #1, #2 e #3

- **`6a8ec5f` é o merge do PR #1** (`cursor/pln-025-feedbacks-f7d0`, gênero `work/feedbacks/` no checador), em 2026-12-01.
- **`dc81199` é o merge do PR #2** (`builder/pln-026-pr-b`). O PR #3 (`builder/pln-026-pr-a`, cabeça `b26bc72`) está mergido no mesmo commit: `b26bc72` é ancestral de `dc81199`. Os dois PRs estão `MERGED`. Não há outro PR aberto no `brza-workflow`.
- **O que essa master já tem, e o que a fonte usa.** `packages/client/bin/cloud_runtime.py` e `agent_runtime.py` estão na `master`. A fonte da playground não os importa. O `brza sessions` que os scripts chamam já era o do pacote `client` antes destes PRs.
- **O gate 3 não está na master e não tem PR.** A branch `builder/pln-026-gate3` termina em `0f391f49c80155669996c7de627863ca913bfd25` (`d9de6ee` abaixo). Não é ancestral de `dc81199`. `gh pr list` e a API de pulls não têm PR com essa cabeça. O diff contra a `master` são `cloud_runtime.py` e `tests/cli/test_cloud_runtime.py`: o close passa a recusar o turno se chat, `auth.json` ou arquivo com a chave continuarem no home da persona. O teste guarda `.config/cursor/session-state` e exige que esse arquivo não contenha a chave. **Não bloqueia a promoção da fonte da playground**, que não chama `CloudRuntime`. **Bloqueia incluir o transporte `cloud` da bob** enquanto esses commits não estiverem na `master`: esse transporte depende do `close` do runtime.

### D1 — As três skills e o skillkit no `core/` — `brza-workflow/core/.claude/` (P3, P4, P5, P6)

- **Origem:** o pedido de 2026-12-01 e o import que `_kit.py` já faz.
- **Contexto:** a v1 do `plan-runner` já ocupa o nome no `core/`. A meeting-runner é pasta nova. O `skillkit` precisa existir no caminho que o `_kit.py` calcula, senão a skill não sobe sozinha.

#### Como fica

```text
core/.claude/scripts/skillkit/          # measure, paths, sessions_cli, sessions_map, visual
core/.claude/skills/meeting-runner/     # a pasta da playground, já generalizada
core/.claude/skills/plan-runner/        # substitui os cinco arquivos da v1
core/.claude/skills/screen-artboards/   # a pasta da playground, já generalizada, no mesmo conjunto do plan-runner
```

`templates/` permanece sem essas pastas. `packages/client/` não recebe cópia da skill. O `brza-studio` não recebe arquivo.

#### Em aberto

1. **O `skillkit` fica em `core/.claude/scripts/`, no caminho que `_kit.py` já calcula** (recomendado). Custo: um diretório a mais no sync. Se paga: no primeiro import, sem reescrever o cálculo do caminho.
2. **Uma cópia do kit dentro de cada skill.** Custo: duas bibliotecas para o mesmo contrato. Se paga: nunca, porque a correção de uma não chega na outra.

### D2 — O que a generalização tira (P2, e o diff de P3–P6)

- **Origem:** o pedido, "não podem ir para a norma", e a R1.4, que inclui a `screen-artboards` e o pacote.
- **Contexto:** o PR que copia sem esta lista leva playground, plano e caminho para todo workspace que fizer `brza sync`.

#### Como fica

A lista arquivo por arquivo está no worklog do P2. Contagem, em 150 arquivos da ponta `ed4bb7e`: 46 sobem como estão, 96 sobem generalizados, 7 ficam de fora. Nenhum nomeia Bob. Nenhum importa `CloudRuntime`.

| Pasta | Como está | Generalizado | Fora | Decisão |
| :-- | --: | --: | --: | --: |
| `meeting-runner` | 22 | 54 | 0 | 0 |
| `plan-runner` | 5 | 27 | 7 | 0 |
| `screen-artboards` | 12 | 9 | 0 | 1 |
| `skillkit` e os testes do kit | 7 | 6 | 0 | 0 |

- **Como está:** não nomeia dono, casa, caminho de máquina, branch `playground` nem plano deste workspace. Entram aqui as molduras HTML, o `neutral.json`, o `quota-real.json` e o contrato (`persona`, `brza sessions`, `ORCA_*`, `BRZA_*`, `SKILLKIT`, `.sessions/sessions.jsonl`).
- **Generalizado:** no markdown, dono e repositório viram placeholder do manifesto, e a citação de plano e as reuniões de 2026-11-07 saem. No Python, a docstring deixa de citar plano, e dono, `code.name`, `code.path` e `workspace.name` são lidos do manifesto em execução. O atalho `pack id == brza-studio` em `artboard.py` vira o campo `live_chat_tokens` do pacote. `tokens.py` perde `BRZA_SOURCES` (`~/Projects/brza-studio/...`). `executor.py` e `step_request.py` deixam de montar o irmão fixo `brza-studio/.worktrees`.
- **Fora:** os sete arquivos em `plan-runner/scripts/tests/fixtures/raiz/plans/`, cópia das notas deste workspace. O teste passa a montar o plano com `plan_tmp`.

#### Em aberto

1. **O snapshot `packs/brza-studio.json` fica de fora. No lugar sobe um `packs/example.json` mínimo, sem caminho de máquina e sem as cores desta casa** (recomendado). Custo: o exemplo não parece o Studio; cada workspace gera o pacote dele com `tokens.py extract`. Se paga: agora, porque o json do `core/` não é renderizado e um arquivo com o nome e as cores deste produto iria a todo workspace.
2. **O mesmo `example.json`, com as cores atuais do snapshot, sem `~/Projects` e sem sha256 de máquina.** Custo: a paleta deste produto entra na norma com outro nome. Se paga: nunca para os outros consumidores; só se um protótipo precisar dessas cores antes do `extract`.

### D3 — Cada passo de código é um PR, com a mesma prova (P3, P4, P5, P6)

- **Origem:** o pedido de 2026-12-01.
- **Contexto:** a `master` do workflow já recebeu três PRs. O próximo não pode misturar `skillkit`, meeting-runner e a troca do `plan-runner` num diff só.

#### Como fica

Quatro PRs, nesta ordem, cada um contra a `master` vigente no dia em que abre: `skillkit`, meeting-runner, plan-runner, `screen-artboards`. O P5 e o P6 são o mesmo conjunto: os dois PRs abrem juntos, e nenhum dos dois é mergido antes de o outro estar aberto. O agente não faz merge. O aceite de cada um é o do passo: revisão xhigh sem achado em aberto; `tests/hooks/test_golden_render.py` no branch do PR; `git grep` de `meeting-runner`, `plan-runner`, `screen-artboards` e `skillkit` na `master` do `brza-studio` continua vazio; os verbos de `brza sessions` que o script chama existem em `packages/client/bin/brza-sessions` dessa `master`.

### D4 — As réguas que travam P4, P5 e P6 (R1)

- **Origem:** a R1, em 2026-12-01, 11h55.
- **Contexto:** escrever o plano não cumpre a régua. A contagem escrita continua zero.

#### Como fica

- **P4** abre só com duas reuniões reais sem desvio, registradas como a D5. Smoke não conta. A contagem de hoje é 0/2.
- **P5 e P6** abrem só com dois planos reais sem desvio, a mesma régua. A contagem de hoje é 0/2. Os dois são o mesmo conjunto.
- **O transporte `cloud` não entra.** O gate 3 (`0f391f4`, sem PR) não trava estes passos.

- **Descartada:** dispensar a régua da meeting-runner e abrir o P4 com zero reuniões. A R1.1 escolheu esperar.
- **Descartada:** trocar a v1 do plan-runner sem dois planos reais. A R1.2 escolheu a mesma régua.
- **Descartada:** levar o transporte `cloud` num PR posterior. A R1.3 o deixou de fora agora.
- **Descartada:** deixar a `screen-artboards` na playground. A R1.4 a incluiu no conjunto.

### D5 — Como contar reunião real e plano real sem desvio (P4, P5, P6)

- **Origem:** a R1.1 e a R1.2, que fixam a régua e não dizem onde a conta é escrita.
- **Contexto:** a contagem escrita hoje é zero. A P7 teve 19 desvios de fluxo e usou scripts v1, então não conta. Ata marcada SMOKE não conta. Teste de unidade não conta.

#### Como fica

Proposta, ainda sem confirmação de Anderson:

- **Onde se registra.** No worklog da coordenação, no mesmo dia, três campos: o SHA das skills usadas, a lista de desvios de fluxo (vazia se não houve) e a frase de Anderson, `conta` ou `não conta`. O `Retomar` deste plano repete o contador, `reuniões a/2` e `planos b/2`. Sem a frase, a coordenação propõe e o contador não anda.
- **Reunião real.** Personas abertas pela meeting-runner v2 (`launch_persona.py` e `brza sessions`), com painel e encerramento, assunto que não é prova da própria skill.
- **Plano real.** Um plano conduzido pela plan-runner v2, com `executor.py` abrindo a sessão do passo, assunto que não é só calibrar a skill. Plano escrito à mão na sessão não conta.
- **Desvio.** Saída do protocolo da skill, registrada como X no worklog da coordenação: abertura, transporte, painel, síntese, encerramento, espera da rodada, ou a sessão executora do passo. Não é desvio a discordância de conteúdo entre personas, nem o desvio do produto dentro do passo.
- **Quem confirma.** Anderson, na frase do worklog da coordenação, no mesmo dia.

#### Em aberto

1. **Contar assim, no worklog da coordenação e no `Retomar` deste plano** (recomendado). Custo: uma frase de Anderson por reunião ou plano. Se paga: na primeira que se queira contar, antes de o P4 ou o P5 abrirem.
2. **Contar só na issue de promoção, sem linha neste plano.** Custo: o contador fica fora do plano que trava o P4 e o P5. Se paga: nunca, enquanto este plano seguir aberto até as duas contagens.

## Passos

### P1 — Responder a R1

Executa D4 · executor: Anderson

- [x] **1. A resposta literal das quatro perguntas, quais valem juntas** — meeting-runner, plan-runner, transporte `cloud` e `screen-artboards` não se excluem entre si; dentro de cada par, uma opção.
- [x] **2. Gravar a resposta na Entrevista**, com a data e a sessão, e reescrever `ready`.

**Evidência:** Anderson, 2026-12-01, 11h55. As quatro frases estão na Entrevista.

### P2 — Fechar o inventário do que não entra

Executa D2 · executor: a sessão que conduz, no `brza-workspace`

Estimado: 2 h · Executado: 2 h

O estimado era 1.5 h. A R1.4 alargou o passo para as três skills e o `skillkit`, antes de fechar. Sem hook de medição nesta sessão: o executado é esse estimado alargado.

- [x] **1. Uma linha por arquivo da playground**, com a saída: sobe como está, sobe generalizado, ou fica de fora.
- [x] **2. A lista arquivo por arquivo está no worklog do P2**, e o D2 guarda a contagem e o que pede decisão. O plano passaria de ~400 linhas com as 150 linhas no D2.
- [x] **3. O checador sai sem erro.**

**Aceite:** `python3 .claude/skills/notes-checker/scripts/check_notes.py` → erros: 0. Este passo não abre PR.

**Evidência:** [O P2 do PLN-027 inventaria o que sobe das três skills e do skillkit](../../work/worklogs/2026-12-01-pln-027-inventario-p2.md). Checador desta sessão, erros: 0. Nenhum arquivo do `brza-workflow` foi editado.

### P3 — O `skillkit` no `core/`

Executa D1 · executor: sessão no `brza-workflow`, branch própria, PR contra a `master`

Estimado: 2 h · Executado: — h

- [ ] **1. Copiar `.claude/scripts/skillkit/` da playground `ed4bb7e` para `core/.claude/scripts/skillkit/`**, já sem playground, `PLN-*` e caminho de máquina. Docstring descreve a biblioteca, sem plano.
- [ ] **2. Testes do kit no `tests/` do `brza-workflow`**, sem `~/Projects`.
- [ ] **3. Revisão xhigh do diff**, achado em aberto volta ao PR.
- [ ] **4. Compatibilidade:** `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest tests.hooks.test_golden_render` no branch; `git grep -n skillkit` na `master` do `brza-studio` continua vazio.
- [ ] **5. Abrir o PR contra a `master`. Não mergir.**

**Aceite:** o PR aberto, o teste de ouro verde, a revisão xhigh sem achado em aberto.

### P4 — A meeting-runner no `core/`, sem transporte cloud

Executa D1 · executor: sessão no `brza-workflow`, PR contra a `master`

Estimado: 3 h · Executado: — h

- [ ] **1. Não abrir antes das duas reuniões reais sem desvio.** A régua é a R1.1. A contagem anda como a D5, depois que Anderson a confirmar. Hoje está em 0/2.
- [ ] **2. Levar `.claude/skills/meeting-runner/` da playground**, sem `cloud_transport.py`, sem fixture de plano deste workspace, com o manifesto no lugar do nome da casa.
- [ ] **3. Os testes chamam o `brza-sessions` do checkout do workflow**, não `~/Projects/brza-workflow`.
- [ ] **4. Revisão xhigh, o teste de ouro, e `git grep -n meeting-runner` vazio na `master` do `brza-studio`.** Os verbos que `launch_persona.py` monta existem em `packages/client/bin/brza-sessions` da `master`.
- [ ] **5. Abrir o PR contra a `master`. Não mergir.**

**Aceite:** a pasta existe no PR e não existe na `master` de hoje; o diff não importa `CloudRuntime`; revisão xhigh sem achado em aberto.

### P5 — O plan-runner do `core/` passa a ser o da playground

Executa D1 · executor: sessão no `brza-workflow`, PR contra a `master`

Estimado: 4 h · Executado: — h

- [ ] **1. Não abrir antes de dois planos reais sem desvio.** A régua é a R1.2. A contagem anda como a D5, depois que Anderson a confirmar. Hoje está em 0/2. O PR abre junto com o do P6.
- [ ] **2. Substituir `core/.claude/skills/plan-runner/` pela pasta da playground**, generalizada. Não deixar as duas versões com o mesmo nome.
- [ ] **3. A pasta da `screen-artboards` não entra neste PR.** Entra no P6, no mesmo conjunto. Este PR não é mergido antes de o PR do P6 estar aberto.
- [ ] **4. Atualizar o teste de ouro** (`tests/hooks/fixtures/golden/` e `golden_differences.py`) para o texto novo.
- [ ] **5. Revisão xhigh.** Na `master` do `brza-studio`, `meeting-runner` e `plan-runner` seguem ausentes. `brza tree` e `brza sessions`, que `executor.py` chama, existem na `master` do workflow.
- [ ] **6. Abrir o PR contra a `master`. Não mergir.**

**Aceite:** um workspace renderizado a partir do PR deixa de ver a v1; o teste de ouro passa; revisão xhigh sem achado em aberto.

### P6 — A screen-artboards no mesmo conjunto do plan-runner

Executa D1, D2 · executor: sessão no `brza-workflow`, PR contra a `master`

Estimado: 3 h · Executado: — h

- [ ] **1. Não abrir antes de dois planos reais sem desvio**, a mesma régua do P5. O PR abre junto com o do P5.
- [ ] **2. Levar `.claude/skills/screen-artboards/` da playground `ed4bb7e`**, generalizada como o inventário. O `.py` lê o manifesto em execução e não leva placeholder. `artboard.py` troca o atalho do id `brza-studio` pelo campo `live_chat_tokens`. `tokens.py` perde `BRZA_SOURCES`.
- [ ] **3. O pacote `brza-studio.json` segue a R2.** Até lá, o PR não copia o snapshot. O `neutral.json` sobe como está. Se a R2 escolher o exemplo mínimo, o PR grava `packs/example.json` sem caminho de máquina e sem as cores desta casa.
- [ ] **4. Revisão xhigh, o teste de ouro, e `git grep -n screen-artboards` vazio na `master` do `brza-studio`.**
- [ ] **5. Abrir o PR contra a `master`. Não mergir.** Nenhum dos dois PRs do conjunto é mergido antes de o outro estar aberto.

**Aceite:** a pasta existe no PR; o diff não contém `~/Projects/brza-studio` nem o id fixo `brza-studio` como ramo do extrator; revisão xhigh sem achado em aberto.

## Regressão

- **A v1 do `plan-runner` é o que o `brza sync` entrega hoje.** Depois do P5, o workspace passa a coordenar o plano por `brza sessions`. A conferência é o `tests.hooks.test_golden_render` no PR do P5, mais um render com o manifesto do `brza-workspace`.
- **Consumidor sem a skill no disco.** A `master` do `brza-studio` (`4989924b1b`) não tem as pastas. Cada PR confere que continua assim: a compatibilidade é o CLI do `packages/client`, não um arquivo novo no app.
- **Meeting-runner ausente no `core/`.** O P4 é pasta nova. O teste de ouro tem de passar com ela renderizada, e o `brza sync` de um workspace que não a editou à mão não pode recusar o arquivo.
- **A v1 do `plan-runner` não chama `screen-artboards`.** Depois do P6, a pasta existe no `core/`. O teste de ouro do P6 confere o render, e o PR não copia o snapshot `brza-studio.json` antes da R2.

## Worklogs

- 2026-12-01 — Terreno e R1 escritos; P1 à espera de Anderson. Nenhum PR no `brza-workflow`.
  [O PLN-027 registra a promoção do plan-runner e da meeting-runner](../../work/worklogs/2026-12-01-pln-027-promocao-plan-runner-e-meeting-runner.md)
- 2026-12-01 — R1 gravada; P2 fechado no inventário. P3 não foi aberto.
  [O P2 do PLN-027 inventaria o que sobe das três skills e do skillkit](../../work/worklogs/2026-12-01-pln-027-inventario-p2.md)

## Decisões

- R1.1, 2026-12-01, 11h55, Anderson — a meeting-runner espera duas reuniões reais sem desvio. Registrada na Entrevista. Sem nota em `work/decisions/`: a nota nasce quando o durável for para o `core/`.
- R1.2, 2026-12-01, 11h55, Anderson — o plan-runner ganha a mesma régua, dois planos reais sem desvio. Registrada na Entrevista. Sem nota em `work/decisions/`.
- R1.3, 2026-12-01, 11h55, Anderson — o transporte cloud não entra agora. Registrada na Entrevista. Sem nota em `work/decisions/`.
- R1.4, 2026-12-01, 11h55, Anderson — a screen-artboards sobe junto, no mesmo conjunto. Registrada na Entrevista. Sem nota em `work/decisions/`.

## Documentação

- `brza-workflow/core/.claude/skills/plan-runner/`, `meeting-runner/`, `screen-artboards/` e `core/.claude/scripts/skillkit/` — o que P3, P4, P5 e P6 gravam, ainda sem PR.

## Fechamento

- [ ] Todo passo `[x]` com evidência, ou `[-]` com motivo.
- [ ] Todo achado com destino que existe.
- [ ] Um resumo por PR do `brza-workflow` da entrega, com o link do plano.
- [ ] O durável saiu para o `core/` e está em `## Documentação`.
- [ ] As decisões que o plano respondeu estão `done`, citando a rodada.
- [ ] `status: done`, `phase: closed` e `completed` no frontmatter.
