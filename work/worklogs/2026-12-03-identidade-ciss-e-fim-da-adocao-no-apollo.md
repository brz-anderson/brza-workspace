---
scope:
  - workspace
  - tools-kit
tags:
  - tooling
refs:
  - issue:brza-note-no-windows-perde-o-marco-da-tarefa
sessions:
  - 08919446-de24-4072-8d3e-0b55cb697497
---

# A identidade CISS no apollo-workspace e o fim da adoção do brza lá

Segue o [A rodada do núcleo, o plano do apollo saneado e a adoção do brza no apollo-workspace](2026-12-03-rodada-do-nucleo-e-adocao-do-brza-no-apollo.md).

## O que foi feito

1. **A issue foi mandada à sessão do núcleo.** A issue:brza-note-no-windows-perde-o-marco-da-tarefa foi a
   `retomar-checador-norma-trava` (`ctx_bc1a7eaa0c3c`, mensagem `msg_efd738e16d57`), por ordem de Anderson ("manda a
   issue à sessão do núcleo"). Ela leva os quatro pontos e os dois consertos propostos: o `.as_posix()` no `relative()`
   e o `encoding='utf-8'` no mapa de sessões. Os pontos entram junto do porte ao Windows que a sessão já faz.
2. **A sessão do apollo fechou as três pendências**, sem push, porque o apollo não tem remote:
   - **A memória dos papéis** foi commitada.
   - **O `pubspec.yaml`, o `analysis_options.yaml` e o `.mcp.json` saíram** do workstream.
   - **O plano do apollo se dividiu** em `-interview` (98 linhas), `-review` (293) e `-test` (107). O `-plan` ficou com
     386 linhas, porque o passo aberto ficou inteiro nele.
   - **A adoção se concluiu pela `master`.** Entraram o manifesto, o índice, o `README.md` e a `rules/workspace.md`.
     Depois rodaram o `brza register` e o `brza sync --core-only`, com 31 arquivos do `brza-workflow@dc81199`. Por fim,
     o merge levou a norma ao workstream, e as 155 skills e scripts que são só do playground daqui foram commitados à
     parte.
   - **O `brza note commit` passou a funcionar lá.**

   A coordenação do plano do apollo commitou depois da divisão, por cima dela. O aviso de que ela precisa reler o plano
   está no worklog do apollo.
3. **A identidade ficou CISS.** A sessão do apollo trouxe a divergência: o manifesto e o `CLAUDE.md` renderizado dizem
   CISS, e o `env` do workstream forçava o `brz-anderson`. A memória `ciss-identity-for-template-and-app` de lá dizia
   `brz-anderson` no workspace e CISS só no código. Depois da rodada, a sessão do apollo:
   - tirou o `GIT_AUTHOR_*` e o `GIT_COMMITTER_*` do `settings.json` do workstream;
   - reescreveu com `anderson.brzezinski <anderson.brzezinski@ciss.com.br>`, autor e committer, os 12 commits do dia
     depois da adoção, 10 no workstream e 2 na `master`, com o merge apontando a `master` nova. Entre eles está o
     commit da coordenação, de `647524d` a `ed0f625`;
   - atualizou a memória.

   Conferi o `git diff` entre as refs de backup e as novas: saiu vazio nas duas branches. Depois apaguei as refs.
4. **A rodada de conferência** foi registrada pela sessão do apollo no worklog de lá (`0601f9b`).

## Decidido

- **A identidade no apollo**, 2026-12-03, Anderson, literal: "CISS em tudo". Isso reverte a resposta que, num plano de
  lá, de 18/11, separava o `brz-anderson` no workspace e a CISS no código. A opção recomendada era o `brz-anderson` no
  manifesto.
- **O histórico antigo**, literal: "Deixar como está (Recomendado)". Os 33 commits do dia anteriores à adoção e os de
  10/11 a 02/12 seguem com o `brz-anderson`.
- **As escolhas de execução da sessão do apollo**, literal: ".gitignore do núcleo + exclude,settings da master só nos
  hooks,Sem work/ e wiki/ na master". As três ficam.
- **As refs de backup da reescrita**, literal: "Apagar (Recomendado)".

A primeira pergunta das escolhas voltou sem marca e foi refeita. A resposta acima é a da segunda vez.

## Fora do workspace

- **No `apollo-workspace`**, apaguei as refs `refs/backup/identidade-2026-12-03/master` e
  `refs/backup/identidade-2026-12-03/workstream-playground`, com `git update-ref -d`. Os commits antigos ficam no
  reflog.
- **Correio:**
  - a issue à sessão do núcleo;
  - a rodada da identidade e a de conferência ao worker do apollo, reaberto como `ctx_089d8f8db129` e
    `ctx_63988854c316`.
- **O que o worker do apollo mudou fora do git de lá** está no worklog dele: o `~/.config/brza/workspaces.toml`, pelo
  `brza register`, e o `.git/info/exclude`.

## Custo da tarefa

Corrido 18 min — agente 5 min, quem pediu 14 min, pausa 0 s · US$ 1,21 (turnos 1,21, subagentes 0,00) · máquina não medida · 5 turnos, 1 sessão · até 12:23 de 2026-12-03, pelo `brza note commit`
