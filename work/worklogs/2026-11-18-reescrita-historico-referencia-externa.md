---
scope:
  - workspace
tags:
  - tooling
---

# A reescrita do histórico tirou a referência externa

Em 18/11/2026 o histórico do `brza-workspace` foi reescrito para tirar uma referência a um projeto de fora do domínio BrzA. Este registro guarda contagens, a fonte e os SHAs novos que estão no git público. A fonte da operação é o relatório do agente da reescrita. O que o git ainda mostra foi conferido em 01/12/2026.

## Reescrita

A ferramenta foi o `git-filter-repo` 2.47, com `--sensitive-data-removal`, em arquivos e em mensagens de commit. O relatório conta 1107 commits reescritos, com autor e datas preservados.

Os pais dos 12 commits `docs: atualiza SHAs citados após reescrita do histórico` alcançam 1108 commits. Um deles é o merge do PR #4, `36fc0343d796544c4922a78e64a2af4d9d539760`, com data de committer 18/11/2026 19:07 -0300. Esse merge é posterior aos commits da remoção na ponta. 1108 menos esse merge dá 1107, que é a contagem do relatório.

O commit-map tinha 1108 linhas, segundo o relatório. O arquivo foi apagado; a contagem de linhas não foi refeita.

## Publicação

O relatório registra push com `--force-with-lease` em 13 branches, inclusive a `master`. Nenhuma lease falhou. A autorização foi explícita, do Anderson. Esse push não foi refeito aqui.

O commit `docs: atualiza SHAs citados após reescrita do histórico` está, hoje, em 12 branches do `origin`. A branch do PR #4 já não está no remoto.

## SHAs citados

O relatório diz que as notas citavam 366 SHAs antigos em 112 arquivos (3126 citações: 227 no índice, 153 em 81 worklogs, 88 em 23 planos e 24 em 7 issues). Cada citação foi trocada pelo SHA novo de mesmo comprimento.

Nos 12 commits de atualização, os caminhos distintos de notas são 112: 1 índice, 81 worklogs, 23 planos e 7 issues. Os commits distintos, juntando abreviações do mesmo commit, são 366. Desses, 227 estão no índice da `master`, 153 nos worklogs, 88 nos planos e 24 nas issues. O mesmo commit entra em mais de um grupo. Essas contagens batem com o relatório.

A leitura dos objetos, cada caminho uma vez, conta 1007 trocas de token: 601 no índice, 236 nos worklogs, 142 nos planos e 28 nas issues. O 3126 do relatório não sai dessa leitura. A contagem que fica é 1007.

## Ponta e atualização

O [PR #4](https://github.com/brz-anderson/brza-workspace/pull/4) tirou a referência na ponta e foi mergeado em 18/11/2026. O merge é `36fc0343d796544c4922a78e64a2af4d9d539760`. O segundo pai é `e9b2d9f70397c26dca7870d5e2a41e3a6097cc9d`, um dos 12 commits `docs: remove referência a projeto externo` de 18/11/2026 17:09 UTC.

O [PR #5](https://github.com/brz-anderson/brza-workspace/pull/5) atualiza os SHAs citados. O Anderson mergeou em 18/11/2026. O merge é `63a39bf9bad87fde2471aecb27b7bc31ec67cf96` e inclui `4f9764113348593dfe17dd7b1f73048e4a0abcc4`.

As outras branches de trabalho receberam um commit com a mensagem `docs: atualiza SHAs citados após reescrita do histórico`. Na `builder/bob-the-builder` é `711e04719bbadf9df331fbf6700a49131c5deeaf`.

| Branch | Commit novo |
| :----- | :---------- |
| `master` | `4f9764113348593dfe17dd7b1f73048e4a0abcc4` |
| `builder/bob-the-builder` | `711e04719bbadf9df331fbf6700a49131c5deeaf` |
| `workstream/brand` | `1b2d6e0ba8052ef7d6e46569a896b65af15aeb3e` |
| `workstream/logi-options` | `729e5fb4b642836b18d05d96adbc154df4eefcca` |
| `workstream/playground` | `b7b3baa9d91bd5d3423f18c3e8608827a2634bcc` |
| `workstream/sdd-process` | `fa5784bcd6882e6daa9f952569e4c7c4a44f1fea` |
| `workstream/studio` | `1ef10c444f6ac3515ab21bb702fd9887eb753aa6` |
| `workstream/tools-kit` | `c2ac30db14d9571af208b1699fd66294bd92b565` |
| `workstream/workspace` | `298fb2eafc595ab8c831d4ae3584b643c91fe830` |
| `cursor/aplicar-recomendados-r1-plugins-85ba` | `a49332d2bd98c476a0de1e84ca5fd8c71b95536c` |
| `cursor/fix-brza-jira-acli-brew-c1d7` | `7fea7ef7c5c69f146a9b1bb11305b12b91de907f` |
| `cursor/prioridade-issues-context7-85ba` | `d5ebc132956e4df5e08dbb73e1e9de508590793e` |

## Verificação de ausência

O relatório diz que, num clone novo, `git log -p` deu 0 ocorrências e `git grep` em todas as revisões deu 0. Essa busca não foi refeita aqui.

## Fora do workspace

- **O quê e onde:** em 18/11/2026, por ordem do Anderson, o backup do histórico antigo (bundle privado) foi apagado.
- **O risco:** sem esse bundle, Bob não recupera o histórico antigo por essa cópia. Refs de PRs antigos no GitHub podem reter objetos até um GC do GitHub.
- **Estado:** apagado em 18/11/2026.
- **Como desfazer:** não há cópia privada conhecida para restaurar.

- **O quê e onde:** em 01/12/2026, por ordem do Anderson, o mapa de SHAs antigos para novos (commit-map, 1108 linhas) foi apagado do armazenamento privado do agente da reescrita.
- **O risco:** sem o mapa, a correspondência entre o SHA antigo e o novo deixa de estar nesse armazenamento.
- **Estado:** apagado em 01/12/2026.
- **Como desfazer:** não há cópia privada conhecida para restaurar.

- **O quê e onde:** em 01/12/2026, também por ordem do Anderson, foram apagados os outros 95 arquivos de relatório da reescrita no mesmo armazenamento: saídas do `git-filter-repo`, fsck, gitleaks, checagens de notas e o diff redigido do índice. O armazenamento ficou vazio.
- **O risco:** os relatórios da reescrita deixam de existir nesse armazenamento. Bob não conhece outra cópia do histórico antigo. Refs de PRs antigos no GitHub podem reter objetos até um GC do GitHub.
- **Estado:** armazenamento vazio desde 01/12/2026.
- **Como desfazer:** não há cópia privada conhecida para restaurar.
