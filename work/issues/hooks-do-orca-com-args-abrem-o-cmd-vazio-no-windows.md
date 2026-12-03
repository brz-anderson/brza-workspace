---
status: open
description: Os hooks que o Orca grava na configuração de usuário do Claude Code põem o orca-agent-hook.exe no campo args, que o Claude Code 2.1.335 ignora no Windows, e cada evento abre um cmd.exe vazio que lê o JSON do evento como comando.
scope:
  - tools-kit
priority: low
opened: 2026-12-03
tags:
  - tooling
---

# Os hooks do Orca com args abrem o cmd.exe vazio no Windows

O `settings.json` do perfil do Orca (`%APPDATA%/orca/claude-profiles/<id>/home/settings.json`) e o
`~/.claude/settings.json` têm cerca de 18 hooks, de `SessionStart` a `PostToolBatch`, com
`"command": "C:\\WINDOWS\\System32\\cmd.exe"` e o resto no campo `args`:
`/d /v:off /c 2>nul …\.orca\agent-hooks\orca-agent-hook.exe claude || (echo {}& exit 0)`.

O Claude Code 2.1.335 deste Windows roda só o `command`: abre o `cmd.exe` interativo, que imprime o cabeçalho
"Microsoft Windows [versão…]" e lê o JSON do evento como comando. O cabeçalho aparece na saída do `UserPromptSubmit` de
todo prompt. O `orca-agent-hook.exe`, que é o que daria ao Orca o estado do agente, nunca roda.

Não se apaga à mão: o Orca regrava os hooks. O conserto é do Orca, com o comando inteiro no `command`, ou do Claude Code,
aceitando o `args`. Encontrada no diagnóstico do
[O Retomar do PLN-042 do apollo-workspace fora da norma, e o brza instalado neste Windows](../worklogs/2026-12-03-retomar-do-pln-042-do-apollo-e-brza-no-windows.md).
