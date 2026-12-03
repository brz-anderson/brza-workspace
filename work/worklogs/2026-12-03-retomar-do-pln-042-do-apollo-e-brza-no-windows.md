---
scope:
  - workspace
  - tools-kit
tags:
  - tooling
refs:
  - PLN-021
  - issue:hooks-do-orca-com-args-abrem-o-cmd-vazio-no-windows
sessions:
  - 08919446-de24-4072-8d3e-0b55cb697497
---

# O Retomar do PLN-042 do apollo-workspace fora da norma, e o brza instalado neste Windows

## O que foi feito

1. **Diagnóstico do `Retomar` do PLN-042 do playground do `apollo-workspace`.** Medido nos 160 commits do
   `PLN-042-plan.md`: de 360 caracteres em 01/12, 10:06, a 62.960 em 03/12, 10:50, nas linhas 22 a 135, com a linha
   23 sozinha em 52.874. Até 01/12, 17:27, ele ficou entre 360 e 1.050 caracteres e era reescrito; dali a 02/12, 16:01,
   cresceu com as listas "Vão ao V14" da sessão do protótipo; depois virou diário com hora, acrescentado na mesma linha
   física. As causas, da mais forte à mais fraca:
   - a coordenação passou cerca de 41 h e uns 150 commits sem fechar a tarefa num worklog (o primeiro é de `3242b81`,
     03/12, 03:13), e o histórico, que o molde manda ao `## Worklogs`, foi ao `Retomar`;
   - as rodadas da fase de execução não têm lugar no plano, e o passo V16 diz "pelas respostas literais do `Retomar`";
   - duas sessões, a coordenação e a do protótipo, escreveram no mesmo `Retomar`;
   - o `conduct.md:105` só manda reescrevê-lo no fim da sessão, e a coordenação commitou a cada evento;
   - nada mecânico barra: o `check_notes.py:601` só confere o prefixo, o teto de ~400 linhas não vê a linha gigante, o
     `post_edit.dart` (Prettier) não está ligado no `settings.json`, e o `plan_state.py` acha 0 passos na tabela de
     passos do plano;
   - a regra "uma linha, reescrito no lugar, nunca empilhado" só está no `plan-template.md:66-69`.
2. **A medição nunca rodou neste Windows.** Nenhum workspace da máquina tinha `.measurements/`: todo hook chama
   `${BRZA_PYTHON:-python3}` com `|| true`, a `BRZA_PYTHON` não existia e o `python3` do PATH é o atalho da Microsoft
   Store, que sai com 49. O `compact_guard.py` e o `fact_audit.py` também nunca rodaram, o que reforça a primeira causa
   do item 1. Com o `python`, o `measure.py` grava e acha o workstream (testado com `MEASURE_DIR` no scratch). Depois dos
   shims abaixo, o `.measurements/` deste workspace nasceu às 11:15.
3. **O `brza` instalado.** O `brza-workflow` já estava em `dc81199`, igual ao `origin/master`. O
   `brza-install --all --client` criou os 12 links `brza-*` em `~/.local/bin`. O resto do porte ao Windows ficou em
   shims locais, listados em "Fora do workspace".
4. **As duas sessões abertas pelo `brza sessions`**, como workers do Orca, com Opus:
   - `pln-042-sanear-retomar`, no worktree `playground` do `apollo-workspace` (`ctx_9e179da3eed8`): leva o diário a
     worklogs da coordenação de 01/12 e 02/12, as rodadas ao worklog da revisão das 24 diferenças e ao V16, e reescreve
     o `Retomar` em até 3 linhas, com aprovação de Anderson antes do commit;
   - `retomar-checador-norma-trava`, no `brza-workflow` (`ctx_bc1a7eaa0c3c`): o checador que barra o `Retomar` longo, a
     norma explícita, a trava de worklog no `brza note commit` e o Python dos hooks no Windows. Depois, por mensagem
     (`msg_bfa1f2f47168`), os três pontos do porte ao Windows: o comando `brza`, o shebang `python3` e a leitura do
     runtime do Orca pelo `brza sessions`.

   O `brza sessions` abriu as duas, mas não deu o título à aba nem confirmou o `--wait`, porque não lê o
   `orca-runtime.json` do Windows (só `named-pipe` e `websocket`); a confirmação foi pelo
   `orca orchestration worker-list`.

5. **O checador saneado nesta máquina.** O `brza note commit` deste worklog recusou pelos mesmos 12 erros do worklog de
   01/12. Criei os worktrees `studio`, `tools-kit` e `workspace` a partir do `origin`, liguei a memória deles com o
   `brza note memory-setup`, e o PLN-021 perdeu o link para `2026-11-12-pln021-codex-sites-coordenacao.md`, que nunca
   existiu, nas linhas 712 e 737: ficou o rótulo, com "(o worklog dela nunca foi gravado)". O checador ficou em 0 erros.
   O commit `8a172e7` saiu sem o `sessions:`, a `## Custo da tarefa` e o evento `task`; o marco da tarefa veio no commit
   seguinte, com `--until 11:22`.

## Decidido

- **As medidas contra o `Retomar` longo**, rodada de 2026-12-03, Anderson, literal: "Checador barra (Recomendado),Norma
  explícita,Trava de worklog". "Um dono do Retomar" ficou de fora.
- **O PLN-042**, mesma rodada, literal: "Sanear agora (Recomendado)".
- **O Python dos hooks**, literal: "As duas frentes (Recomendado)": a `BRZA_PYTHON` nesta máquina e a correção no núcleo.
- **Os hooks `cmd.exe` da configuração de usuário**, literal: "Investigar a origem (Recomendado)". A origem é o Orca; o
  que falta está em issue:hooks-do-orca-com-args-abrem-o-cmd-vazio-no-windows.
- **O commit recusado pelo checador**, literal: "Sanear e usar o brza (Recomendado)".

## Fora do workspace

- **Variável de usuário do Windows** `BRZA_PYTHON=C:/Python314/python.exe`, por
  `[Environment]::SetEnvironmentVariable(..., 'User')`. Vale para processos novos: o Orca precisa ser reaberto.
- **`~/.local/bin/brza-*`**: 12 links para o `C:/brz-anderson/brza-workflow`, pelo `brza-install --all --client`.
- **`~/.local/bin/brza`**: shim bash que roda o `brza-<sub>` do PATH com o `BRZA_PYTHON` e põe o
  `~/.brza/winshim` no PYTHONPATH.
- **`~/bin/python3`**: shim bash que chama o `C:/Python314/python.exe`; faz rodar o shebang dos `brza-*` e os hooks.
- **`~/.brza/winshim/fcntl.py`**: o `flock` sobre o `msvcrt.locking`, para o `brza-sessions`.
- **Duas sessões do Orca abertas** (os workers do item 4) e o mapa `C:/brz-anderson/brza-workspace/.sessions/`, fora do
  git.

Os shims saem quando o núcleo do `brza-workflow` cobrir o Windows; até lá, é candidato à norma do cliente o porte ao
Windows, que está no pedido da sessão do núcleo.

## Custo da tarefa

Corrido 0 s — agente 0 s, quem pediu 0 s, pausa 0 s · US$ 0,00 (turnos 0,00, subagentes 0,00) · máquina não medida · 0 turnos, 1 sessão · até 11:22 de 2026-12-03, pelo `brza note commit`
