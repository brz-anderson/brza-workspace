---
name: brza-on-windows-runs-on-local-shims
description: Neste Windows, o brza e os hooks rodam por shims locais (~/.local/bin/brza, ~/bin/python3, ~/.brza/winshim/fcntl.py) até o núcleo cobrir o Windows
metadata:
  type: project
---

Desde 2026-12-03, o `brza` roda neste Windows por três shims fora do repositório: `~/.local/bin/brza` (o despachante
`brza <sub>`), `~/bin/python3` (o `python3` do PATH era o atalho da Microsoft Store, e os hooks e os shebangs falhavam
calados) e `~/.brza/winshim/fcntl.py` (o `flock` do `brza-sessions` sobre o `msvcrt`). A `BRZA_PYTHON` aponta para
`C:/Python314/python.exe`.

**Why:** o núcleo do `brza-workflow` só cobre o macOS; o porte foi pedido à sessão `retomar-checador-norma-trava`.

**How to apply:** falta de `.measurements/`, hook que não roda ou `brza` que some neste Windows: confira primeiro os
shims. O `brza sessions` abre o worker, mas não dá o título nem confirma o `--wait`; confira pelo
`orca orchestration worker-list`. Quando o núcleo cobrir o Windows, os shims saem e esta memória também.
