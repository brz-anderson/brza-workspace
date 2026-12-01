---
scope:
  - workspace
  - brza-workflow
tags:
  - tooling
refs:
  - PLN-027
  - PLN-026
  - PLN-021
  - PLN-017
  - issue:promocao-da-meeting-runner-apos-duas-reunioes-sem-desvio
---

# O PLN-027 registra a promoção do plan-runner e da meeting-runner

Investigação e o plano, sem implementação no `brza-workflow` nem no `brza-studio`. A fonte das duas skills é `workstream/playground` `ed4bb7e9862d807e8fbafed0b425af45ff927496`, como Anderson confirmou em 2026-12-01.

## O que foi lido

- A `meeting-runner` (76 arquivos) e a `plan-runner` coordenada (39) estão nessa ponta. O `skillkit` está em `.claude/scripts/skillkit/`, fora das pastas, e as duas skills o importam por `_kit.py`.
- A `meeting-runner` dessa ponta chama `brza sessions`. Não tem `CloudRuntime`, `AgentRuntime` nem `--transport cloud`. Esse transporte está só na `builder/bob-the-builder` `0bd5d66`, em `cloud_transport.py`.
- O critério da meeting-runner continua o da issue [A meeting-runner chega ao core depois de duas reuniões sem desvio](../issues/promocao-da-meeting-runner-apos-duas-reunioes-sem-desvio.md): duas reuniões reais sem desvio; smoke não conta; contagem zero. As atas SMOKE do PLN-026 não entram. O PLN-021 deixa a promoção do `plan-runner` fora de escopo e não fixa o número.
- A `master` do `brza-workflow` é `dc81199155ba96fcb015b2e9841cba85c34cd969`, com os PRs #1, #2 e #3 mergidos. O gate 3 está em `builder/pln-026-gate3` `0f391f49c80155669996c7de627863ca913bfd25`, sem PR, e não bloqueia a fonte da playground.

## O que ficou aberto

Nesta sessão a R1 ficou sem resposta. A resposta e o inventário do P2 estão no [PLN-027: O plan-runner coordenado, a meeting-runner e a screen-artboards entram na norma sem o que é só deste workspace](../../plans/PLN-027-plan-runner-e-meeting-runner-na-norma/PLN-027-plan.md) e no [O P2 do PLN-027 inventaria o que sobe das três skills e do skillkit](2026-12-01-pln-027-inventario-p2.md). Nenhum PR foi aberto.

O número `PLN-027` não foi reservado no `.brza/index.jsonl` da `master`: `brza note plan-open` escreveria nela, e esta sessão não mexe na `master`.
