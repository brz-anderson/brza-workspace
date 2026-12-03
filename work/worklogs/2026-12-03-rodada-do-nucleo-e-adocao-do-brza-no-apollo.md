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

# A rodada do núcleo, o plano do apollo saneado e a adoção do brza no apollo-workspace

Segue o [O Retomar do PLN-042 do apollo-workspace fora da norma, e o brza instalado neste Windows](2026-12-03-retomar-do-pln-042-do-apollo-e-brza-no-windows.md).
O plano em execução do playground do apollo, aquele cujo `Retomar` virou diário, aparece aqui como "o plano do apollo".

## O que foi feito

1. **A Rodada 1 da sessão do núcleo** (`retomar-checador-norma-trava`, `ctx_bc1a7eaa0c3c`, no `brza-workflow`) foi
   levada a Anderson e respondida. Os passos de P1 a P6 seguem na branch `builder/retomar-e-windows`. Push e PR só com
   a confirmação de Anderson.
2. **O saneamento do plano do apollo terminou.** O worker `pln-042-sanear-retomar` (`ctx_9e179da3eed8`) fechou com o
   `worker_done`, depois de três commits no `workstream/playground` de lá:
   - `5725300`: o `Retomar` em 3 linhas, com 311 caracteres, e os worklogs da coordenação de 01/12 e 02/12;
   - `dfc57a7`: a memória;
   - `e4f348e`: os passos convertidos ao checklist, de P1 a P16.

   O `plan_state.py` acha 17 passos, 16 feitos, e aponta o P16 como próximo. O `check_notes.py` dá 0 erros. As respostas
   de Anderson no chat do worker estão no worklog dele. O plano ficou com 790 linhas, acima do teto de ~400 do molde.
3. **A sessão nova no apollo**, `apollo-adocao-e-divisao-pln-042` (`ctx_e4ab5f1ae309`), foi aberta pelo `brza sessions`
   com o Fable 5.2, o padrão do Orca, porque o comando saiu sem `--model`. O pedido cobre três pontos: a adoção do
   `brza` pela metade no índice, a divisão do plano do apollo e o `brza note commit`, que lá não funciona. O
   levantamento dela achou:
   - **A adoção são duas cópias à mão do playground daqui.** A primeira, de 10/11, saiu da sessão `3e52e9f2`, a pedido
     de Anderson, por `tar` e `git add -A`, sem commit. A segunda, de 01/12, saiu da sessão `2c9736d0`: são 60 arquivos
     de skills, sem `git add`. Nenhuma das duas usou o `brza init` nem o `brza sync`.
   - **A norma copiada não é a do núcleo nem a do apollo.** Só 31 dos 189 arquivos são do núcleo, e o `core.lock`
     copiado aponta `b2b497d`. A norma copiada é a do `brza-workspace` já renderizada.
   - **A causa da remoção não foi achada.** O `pubspec.yaml`, o `analysis_options.yaml` e o `.mcp.json` sumiram entre
     10/11 e 11/11, e o ferramental Dart não migrou.
   - **O `brza` cai neste Windows sem `PYTHONUTF8=1`.** O `brza sync` dá `UnicodeEncodeError` (cp1252).

   A sessão do apollo trouxe a Rodada 1 por correio. Levei o texto a Anderson e mandei as respostas de volta
   (`msg_1a0bcfebcb30`), porque a pergunta original tinha voltado ao worker sem resposta.
4. **Achados do porte ao Windows**, durante este fechamento:
   - **O `brza note commit` de um worklog dado por caminho não acha o worklog.** O `relative()` devolve o caminho com
     `\`, que não casa com o `WORKLOG_NOTE`. Por isso o `8a172e7` saiu sem `sessions:`, `## Custo da tarefa` e evento
     `task`. O contorno é dar o diretório `work/worklogs`: o `requested_worklogs` usa o `as_posix()` nesse ramo. O
     marco da tarefa anterior saiu assim, no `3616cf1`.
   - **O marco do `3616cf1`, com `--until 11:22`, gravou a `## Custo da tarefa` com 0 turnos.** Logo depois, o
     `--pending` disse "nada a fechar", embora houvesse turnos depois das 11:22. A causa não foi investigada.
   - **O mapa de sessões do `brza sessions` sai em cp1252.** Com `PYTHONUTF8=1`, o `brza note commit` cai no
     `UnicodeDecodeError` ao ler o mapa. Sem a variável, quem cai é o `summarize_measurements.py --pending`, com
     `UnicodeEncodeError` na saída.

   O que falta está em issue:brza-note-no-windows-perde-o-marco-da-tarefa.

## Decidido

- **O núcleo, Rodada 1**, 2026-12-03, Anderson, literal:
  - R1.1, o teto do `Retomar` no `check_notes.py`: "400 caracteres". A opção recomendada era 600.
  - R1.2, os planos abertos que já passam do teto: "Erro desde já (Recomendado)".
  - R1.3, a trava de worklog no `brza note commit`: "Recusa: N=10 e dia virado (Recomendado)".
  - R1.4, o porte ao Windows nesta entrega: "fcntl do brza-sessions (Recomendado),Comando brza e shebang
    (Recomendado),Named-pipe no rpc".
- **O apollo, Rodada 1**, 2026-12-03, Anderson, literal:
  - a adoção: "Concluir pela master (Recomendado)";
  - os três arquivos apagados: "Commitar a remoção". A opção recomendada era restaurá-los do HEAD;
  - os não rastreados: "Apagar sem .gitignore". A opção recomendada também os ignorava;
  - o corte do plano do apollo: "3 sufixos, -plan ~340 (Recomendado)".

## Fora do workspace

- **Uma sessão do Orca aberta:** o worker `apollo-adocao-e-divisao-pln-042`, no worktree `playground` do
  `apollo-workspace`.
- **Correio aos workers:** as respostas da Rodada 1 do núcleo e as do apollo.

## Custo da tarefa

Corrido 4 min — agente 4 min, quem pediu 0 s, pausa 0 s · US$ 0,86 (turnos 0,86, subagentes 0,00) · máquina não medida · 1 turno, 1 sessão · até 12:04 de 2026-12-03, pelo `brza note commit`
