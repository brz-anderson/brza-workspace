---
status: open
phase: interview
origin: request
description: O plan-runner coordenado e a meeting-runner da playground entram no core do brza-workflow, sem caminho, persona, plano ou nome que sejam só deste workspace.
ready: "não — a R1 não foi respondida; a meeting-runner está em zero de duas reuniões reais sem desvio, e o critério do plan-runner não foi fixado"
estimate_h: 10.5
executed_h: 0
remaining_h: 10.5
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

# PLN-027: O plan-runner coordenado e a meeting-runner entram na norma sem o que é só deste workspace

- **Retomar:** a investigação está no Terreno. Próximo: Anderson responde a R1. P3, P4 e P5 não abrem PR antes dessa resposta. Nenhum PR no `brza-workflow` foi aberto nesta sessão.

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
| `Pedido 4` (plano, passos, revisão, compatibilidade, PR sem merge) | Cada passo de código tem aceite de revisão xhigh, checagem contra a `master` dos consumidores e PR sem merge pelo agente | P3, P4, P5 | o diff do PR e o comando do aceite |
| `Pedido 5` (questões abertas) | A R1 está sem resposta, com opção, custo e quando se paga | R1 | este arquivo, seção Desenho |
| `Pedido 6` (código futuro sem citar plano) | Docstring e comentário do PR não nomeiam plano, passo nem decisão | P3, P4, P5 | `git grep` no diff do PR |

### Fora de escopo

- **Implementar em repositório de produto nesta rodada e nas seguintes deste plano.** O `brza-studio` entra só na checagem de compatibilidade, contra a `master`, sem patch.
- **Merge pelo agente.** O PR fica aberto. Quem integra na `master` do `brza-workflow` é Anderson.
- **A skill `screen-artboards`.** Está na playground e o `plan-runner` de lá a chama. Não entra neste pedido. A R1.4 diz se sobe junto ou se o `plan-runner` no `core/` segue sem ela.
- **O transporte `cloud`.** Não está na fonte confirmada. Mora na `builder/bob-the-builder`. A R1.3 diz se entra.
- **A correção do gate 3.** Os commits estão na branch `builder/pln-026-gate3` do `brza-workflow`. Este plano não a reescreve.
- **A colisão dos dois `PLN-026`.** Um na `builder/bob-the-builder`, outro na `workstream/studio`. O número deste plano é o seguinte livre, `PLN-027`.
- **Outra empresa.** Nenhum nome, remoto ou caminho fora de `brza-workspace`, `brza-workflow` e `brza-studio`.

## Restrições

- **A fonte das duas skills é só `workstream/playground` em `ed4bb7e`.** A cópia da `builder/bob-the-builder` não é fonte.
- **Comentário e docstring do código que os passos gravarem descrevem o comportamento.** Não citam plano, passo nem decisão.
- **O índice `.brza/index.jsonl` da `master` não é editado por esta sessão.** O número `PLN-027` é o maior ausente nas refs e no índice; `brza note plan-open` escreveria na `master`.

## Pré-requisitos

- **A `master` do `brza-workflow` é `dc81199155ba96fcb015b2e9841cba85c34cd969`, e `6a8ec5fe8010b216200f80308cea762b4e053e66` é ancestral.** Conferido em 2026-12-01. Sem isso, P3 não abre: o PR sairia de uma `master` anterior aos PRs #1, #2 e #3.
- **O gate 3 não está nessa `master`.** Não trava P4. Trava só a opção da R1.3 que leva o transporte `cloud`.
- **O critério de promoção da meeting-runner não está cumprido.** P4 e P5 esperam a R1. Se a resposta for esperar as reuniões, os PRs não abrem.

## Desenho

### O que este desenho assume

- **Fonte:** as duas skills saem de `workstream/playground` `ed4bb7e`, como Anderson confirmou em 2026-12-01.
- **Destino dos arquivos:** `core/` do `brza-workflow`, renderizado pelo `brza sync`. `templates/` não ganha cópia: o init escreveria uma skill que o sync depois não atualiza.
- **PR:** cada passo de código abre um PR contra a `master` do `brza-workflow`. O agente não faz merge.
- **Prova de cada PR:** revisão xhigh do diff, e a checagem de compatibilidade do passo, contra a `master` do `brza-studio` e contra o render do `core/` no consumidor que o teste de ouro já trava (`brza-workspace`).
- **Código futuro:** docstring e comentário não citam plano, passo nem decisão.

### Terreno

#### Onde cada skill está

- **As duas estão na `workstream/playground`, ponta `ed4bb7e9862d807e8fbafed0b425af45ff927496`.** `meeting-runner` tem 76 arquivos em `.claude/skills/meeting-runner/`. `plan-runner` tem 39 em `.claude/skills/plan-runner/`. O último commit de cada `SKILL.md` é `614ed4f` e `cc593858`.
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
- **Persona é o papel do protocolo, e também exemplo desta casa.** `references/persona.md` é molde (`‹Nome›`). A `SKILL.md` ancora o fluxo nas reuniões de 2026-11-07. Isso não entra na norma como história deste workspace. O contrato `brza sessions`, o mapa `.sessions/sessions.jsonl` e as variáveis `ORCA_*` são interface do cliente, e ficam, com o nome do workspace trocado pelo manifesto (`{{workspace.name}}`, `{{code.name}}`, `{{code.path}}`, `{{workspace.owner}}`).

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

### D1 — As duas skills e o skillkit no `core/` — `brza-workflow/core/.claude/` (P3, P4, P5)

- **Origem:** o pedido de 2026-12-01 e o import que `_kit.py` já faz.
- **Contexto:** a v1 do `plan-runner` já ocupa o nome no `core/`. A meeting-runner é pasta nova. O `skillkit` precisa existir no caminho que o `_kit.py` calcula, senão a skill não sobe sozinha.

#### Como fica

```text
core/.claude/scripts/skillkit/          # measure, paths, sessions_cli, sessions_map, visual
core/.claude/skills/meeting-runner/     # a pasta da playground, já generalizada
core/.claude/skills/plan-runner/        # substitui os cinco arquivos da v1
```

`templates/` permanece sem essas pastas. `packages/client/` não recebe cópia da skill. O `brza-studio` não recebe arquivo.

#### Em aberto

1. **O `skillkit` fica em `core/.claude/scripts/`, no caminho que `_kit.py` já calcula** (recomendado). Custo: um diretório a mais no sync. Se paga: no primeiro import, sem reescrever o cálculo do caminho.
2. **Uma cópia do kit dentro de cada skill.** Custo: duas bibliotecas para o mesmo contrato. Se paga: nunca, porque a correção de uma não chega na outra.

### D2 — O que a generalização tira (P2, e o diff de P3–P5)

- **Origem:** o pedido, "não podem ir para a norma".
- **Contexto:** o Terreno lista o que é desta casa. O PR que copia sem esta lista leva playground, plano e caminho para todo workspace que fizer `brza sync`.

#### Como fica

Entra no `core/` só o que vale para qualquer workspace, com `{{workspace.name}}`, `{{code.name}}`, `{{code.path}}` e `{{workspace.owner}}` onde o texto da v1 já usa o manifesto. Saem: `workstream/playground`, `.worktrees/playground`, `~/Projects/brza-workflow`, o irmão fixo `brza-studio` quando o manifesto já tem `{{code.path}}`, citação de `PLN-*` em comentário e docstring, fixtures que são cópia de plano deste workspace, e a história das reuniões de 2026-11-07 como abertura da skill. Ficam o contrato `brza sessions`, as variáveis `ORCA_*` e `BRZA_*` que são interface, e o papel "persona" como função do protocolo, sem nome de pessoa desta casa.

#### Em aberto

A lista fechada, arquivo por arquivo, é o P2. A R1 não escolhe item desta lista: o pedido já tirou da norma o que é workspace, branch, plano, persona ou Bob.

### D3 — Cada passo de código é um PR, com a mesma prova (P3, P4, P5)

- **Origem:** o pedido de 2026-12-01.
- **Contexto:** a `master` do workflow já recebeu três PRs. O próximo não pode misturar `skillkit`, meeting-runner e a troca do `plan-runner` num diff só.

#### Como fica

Três PRs, nesta ordem, cada um contra a `master` vigente no dia em que abre. O agente não faz merge. O aceite de cada um é o do passo: revisão xhigh sem achado em aberto; `tests/hooks/test_golden_render.py` no branch do PR; `git grep` de `meeting-runner`, `plan-runner` e `skillkit` na `master` do `brza-studio` continua vazio; os verbos de `brza sessions` que o script chama existem em `packages/client/bin/brza-sessions` dessa `master`.

### D4 — O que falta para a subida, e o gate 3 (P4, P5)

- **Origem:** PLN-017/R2.1, a issue `2ccb347`, PLN-021 fora de escopo, e o gate 3 em `0f391f4`.
- **Contexto:** escrever o plano não cumpre a régua. Abrir o PR da skill antes da resposta publica o protótipo na `master` no momento em que alguém mergir.

#### Em aberto

1. **Meeting-runner: esperar duas reuniões reais sem desvio, pela issue, com a contagem ainda em zero. Smoke não conta** (recomendado). Custo: P4 não abre até a segunda reunião estar registrada. Se paga: quando essa reunião fechar, o `core/` não herda um fluxo que a própria régua ainda não viu sem desvio.
2. **Dispensar a régua por frase nesta R1 e abrir P4 com zero reuniões.** Custo: a issue `2ccb347` deixa de ser a trava, e o `core/` recebe a skill antes do uso real. Se paga: agora, se a publicação do texto for o objetivo e o uso real vier depois.
3. **Plan-runner: a R1 fixa a mesma régua, dois planos reais sem desvio, e P5 espera os dois** (recomendado). Custo: a v1 permanece no `core/` até esses planos. Se paga: na promoção, com o número que o PLN-021 deixou para uma rodada.
4. **Plan-runner: dispensar e trocar a v1 no mesmo momento da meeting-runner.** Custo: todo workspace que sincroniza passa a coordenar plano por `brza sessions` sem um plano real sem desvio. Se paga: agora, se a troca da v1 for o objetivo.
5. **O transporte `cloud` não entra. A fonte é a playground, e o gate 3 não está na `master`** (recomendado). Custo: `--transport cloud` continua só na `builder/bob-the-builder`. Se paga: agora, porque P4 não depende de `0f391f4`.
6. **O transporte `cloud` entra num PR posterior, só depois de `0f391f4` estar na `master`.** Custo: mais um PR, em cima do runtime. Se paga: quando o cloud for norma, com o close que recusa chat e chave sobrando.
7. **`screen-artboards` não sobe. O `plan-runner` no `core/` não exige a pasta** (recomendado). Custo: protótipo de tela continua na playground. Se paga: agora, o pedido nomeou duas skills.
8. **`screen-artboards` sobe no mesmo conjunto.** Custo: generalizar também `scripts/packs/brza-studio.json` e as molduras. Se paga: se o desenho de tela tiver de funcionar no dia em que o `plan-runner` chegar ao `core/`.

## Passos

### P1 — Responder a R1

Executa D4 · executor: Anderson

- [ ] **1. A resposta literal das oito opções, quais valem juntas** — meeting-runner, plan-runner, transporte `cloud` e `screen-artboards` não se excluem entre si; dentro de cada par, uma opção.
- [ ] **2. Gravar a resposta na Entrevista**, com a data e a sessão, e reescrever `ready`.

### P2 — Fechar o inventário do que não entra

Executa D2 · executor: a sessão que conduz, no `brza-workspace`

Estimado: 1.5 h · Executado: — h

- [ ] **1. Uma linha por arquivo da playground que carrega caminho, plano, persona, playground ou Bob**, com a linha.
- [ ] **2. A lista entra no D2**, no lugar da versão curta.
- [ ] **3. O checador sai sem erro.**

**Aceite:** `python3 .claude/skills/notes-checker/scripts/check_notes.py` → erros: 0. Este passo não abre PR.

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

- [ ] **1. Não abrir antes da R1.** Se a resposta for esperar as duas reuniões, o passo fica parado.
- [ ] **2. Levar `.claude/skills/meeting-runner/` da playground**, sem `cloud_transport.py`, sem fixture de plano deste workspace, com o manifesto no lugar do nome da casa.
- [ ] **3. Os testes chamam o `brza-sessions` do checkout do workflow**, não `~/Projects/brza-workflow`.
- [ ] **4. Revisão xhigh, o teste de ouro, e `git grep -n meeting-runner` vazio na `master` do `brza-studio`.** Os verbos que `launch_persona.py` monta existem em `packages/client/bin/brza-sessions` da `master`.
- [ ] **5. Abrir o PR contra a `master`. Não mergir.**

**Aceite:** a pasta existe no PR e não existe na `master` de hoje; o diff não importa `CloudRuntime`; revisão xhigh sem achado em aberto.

### P5 — O plan-runner do `core/` passa a ser o da playground

Executa D1 · executor: sessão no `brza-workflow`, PR contra a `master`

Estimado: 4 h · Executado: — h

- [ ] **1. Não abrir antes da R1.** Se a régua for dois planos reais, o passo espera esses planos.
- [ ] **2. Substituir `core/.claude/skills/plan-runner/` pela pasta da playground**, generalizada. Não deixar as duas versões com o mesmo nome.
- [ ] **3. Sem a `screen-artboards`, a skill não falha na abertura** — salvo a R1.4 ter escolhido subir as duas juntas, e nesse caso a pasta entra neste PR, também generalizada.
- [ ] **4. Atualizar o teste de ouro** (`tests/hooks/fixtures/golden/` e `golden_differences.py`) para o texto novo.
- [ ] **5. Revisão xhigh.** Na `master` do `brza-studio`, `meeting-runner` e `plan-runner` seguem ausentes. `brza tree` e `brza sessions`, que `executor.py` chama, existem na `master` do workflow.
- [ ] **6. Abrir o PR contra a `master`. Não mergir.**

**Aceite:** um workspace renderizado a partir do PR deixa de ver a v1; o teste de ouro passa; revisão xhigh sem achado em aberto.

## Regressão

- **A v1 do `plan-runner` é o que o `brza sync` entrega hoje.** Depois do P5, o workspace passa a coordenar o plano por `brza sessions`. A conferência é o `tests.hooks.test_golden_render` no PR do P5, mais um render com o manifesto do `brza-workspace`.
- **Consumidor sem a skill no disco.** A `master` do `brza-studio` (`4989924b1b`) não tem as pastas. Cada PR confere que continua assim: a compatibilidade é o CLI do `packages/client`, não um arquivo novo no app.
- **Meeting-runner ausente no `core/`.** O P4 é pasta nova. O teste de ouro tem de passar com ela renderizada, e o `brza sync` de um workspace que não a editou à mão não pode recusar o arquivo.

## Worklogs

- 2026-12-01 — Terreno e R1 escritos; P1 à espera de Anderson. Nenhum PR no `brza-workflow`.
  [O PLN-027 registra a promoção do plan-runner e da meeting-runner](../../work/worklogs/2026-12-01-pln-027-promocao-plan-runner-e-meeting-runner.md)

## Documentação

- `brza-workflow/core/.claude/skills/plan-runner/`, `meeting-runner/` e `core/.claude/scripts/skillkit/` — o que P3, P4 e P5 gravam, ainda sem PR.

## Fechamento

- [ ] Todo passo `[x]` com evidência, ou `[-]` com motivo.
- [ ] Todo achado com destino que existe.
- [ ] Um resumo por PR do `brza-workflow` da entrega, com o link do plano.
- [ ] O durável saiu para o `core/` e está em `## Documentação`.
- [ ] As decisões que o plano respondeu estão `done`, citando a rodada.
- [ ] `status: done`, `phase: closed` e `completed` no frontmatter.
