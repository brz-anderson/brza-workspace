---
scope:
  - workspace
tags:
  - tooling
---

# Pull do playground sobre a história reescrita e as skills do playground levadas ao apollo-workspace

## O que foi feito

1. **Pull do `workstream/playground`.** O `git pull --ff-only` recusou, porque o `origin` reescreveu toda a
   história, com as menções ao projeto externo trocadas por "projeto-externo": `HEAD` e
   `origin/workstream/playground` ficaram sem base comum, com 470 commits só no local e 550 só no remote. O commit
   local `3d4b3a4` corresponde ao `7fa08c1` reescrito, e a diferença entre os dois é só a troca de texto em 11 arquivos. O
   worktree não tinha nada fora do remote antigo, nem mudança local, e foi alinhado com
   `git reset --hard origin/workstream/playground`: o `HEAD` foi de `3d4b3a4` para `ed4bb7e`, 76 commits adiante.
   O `3d4b3a4` segue no reflog.
2. **As skills do playground no `apollo-workspace`.** O worktree `playground` de lá tinha copiado o `plan-runner`, o
   `meeting-runner`, a `screen-artboards` e o `.claude/scripts` deste workstream no `503eca5` (2026-11-10): 145 de
   155 arquivos batem com ele. Desde então mudaram aqui 59 arquivos e nasceu 1 (`quota-real.json`), com o P11, o P13 e
   a correção do `--apply` do PLN-021. Lá, nenhum desses 60 foi editado; só nasceram arquivos próprios
   (`plan_resume.dart`, `delivery-summary.md`, `readme-template.md` e três `.dart` em `.claude/scripts`), que não
   citam função nem opção renomeada no P11. Os 60 foram copiados da versão daqui, em CRLF como o resto daquele
   repositório, e conferidos pelo `git hash-object`: os 60 batem com os blobs daqui.
3. **Testes no apollo depois da cópia.** `.claude/scripts/tests`: 56 testes, verdes. `plan-runner` (215), `meeting-runner`
   (293) e `screen-artboards` (56) têm 4, 31 e 1 falhas, as mesmas, teste a teste, das suítes rodadas aqui neste Windows:
   shell, til, `brza tree` e medição.

4. **Os checkouts locais dos `brza-*` atualizados.** O `brza-workflow` foi de `a666e78` a `dc81199` (111 commits) e o
   `brza-studio` foi a `4989924b1b6` (8079 commits), os dois por fast-forward e sem mudança local; o fetch do remote
   `upstream` do `brza-studio` falhou, e o do `origin` não. A `master` do `brza-workspace` estava sem base comum com a
   reescrita: 193 commits só no local, todos com par no `origin/master` pela data do autor, 13 deles com a mensagem também
   reescrita. Sem mudança local, foi alinhada com `git reset --hard origin/master` e ficou em `fbb0fcd`.
5. **O commit deste worklog saiu pelo git, sem o `brza note commit`.** O `brza` não está no PATH desta máquina, e o
   `brza-note` do `brza-workflow` atual recusou por 12 erros do checador que já estavam na árvore do `origin`:
   - 11 links para notas do `studio`, do `tools-kit` e do `workspace`, que existem nas branches do `origin`, mas cujo
     worktree não existe aqui. O fallback por branch do `check_notes.py` mede o caminho a partir da raiz do worktree
     (`_repo_path`), e o worktree irmão cai em `../`, que ele descarta.
   - 1 link do PLN-021 (linha 737) para `2026-11-12-pln021-codex-sites-coordenacao.md`, que nunca existiu em branch
     nenhuma; o link nasceu no `6355894`.

   Rodada respondida por Anderson: "Commit direto pelo git". Por isso o worklog não leva `sessions:`, `refs:` nem a
   `## Custo da tarefa`.

## Fora do workspace

- **O quê e onde:** 60 arquivos de `.claude/skills/plan-runner`, `.claude/skills/meeting-runner`,
  `.claude/skills/screen-artboards` e `.claude/scripts`, escritos no worktree
  `C:\Projects\CISSWorkspace\apollo-workspace\.worktrees\playground`, sem `git add` nem commit.
  **O risco:** a sessão que trabalha naquele worktree pode commitar a cópia junto do que já estava em stage desde 2026-11-09
  (215 arquivos do `brza sync`, entre eles o `.brza/core.lock` e os agentes), ou um `git add -A` lá pode levá-la sem
  revisão. **Estado:** ativo; os arquivos aparecem como `M`, `AM` ou `MM` e um `??`, à espera de commit pela
  identidade daquele repositório. **Como desfazer:** naquele worktree,
  `git checkout -- .claude/skills/plan-runner .claude/skills/meeting-runner .claude/skills/screen-artboards .claude/scripts`
  devolve a versão do stage, e o `quota-real.json` novo sai com `rm`.

- **O quê e onde:** fast-forward da `master` do checkout `C:\brz-anderson\brza-workflow`, de `a666e78` a `dc81199`.
  **O risco:** nenhum para o trabalho, porque o checkout estava limpo; o `bin/` dele passa a ser o atual. **Estado:**
  ativo. **Como desfazer:** `git reset --hard a666e78` naquele checkout.

## O que ficou aberto

- O fallback do checador para worktree irmão, no `brza-workflow`, e o link quebrado do PLN-021: enquanto não forem
  corrigidos, todo `brza note commit` do `playground` nesta máquina recusa.
- O `brza` não está instalado no PATH deste Windows.
