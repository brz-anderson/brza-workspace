---
status: done
---

# REV-901: formato novo

### A1 — O defeito que já foi revisto

> bug · Alta · bloqueante: sim · confiança 90 · estado: verified · rodada: 1 · → corrigido aqui

**Evidência:** `a.py:1`

### A2 — Pode seguir sem travar

> lacuna · Média · bloqueante: não · confiança 85 · estado: deferred · rodada: 1 · → descartado

**Evidência:** `a.py:2`

### A3 — Baixa não bloqueia

> bug · Baixa · bloqueante: não · confiança 95 · estado: open · rodada: 2 · → falso

**Por que é falso:** o comando sai 0.

**Evidência:** `a.py:3`

### A4 — Adiado mesmo bloqueante

> bug · Alta · bloqueante: sim · confiança 80 · estado: deferred · aceite: Anderson · issue: a-boa · rodada: 1 · → descartado

**Evidência:** `a.py:4`

### A5 — Seria bloqueante, e é falso

> bug · Alta · bloqueante: sim · confiança 95 · estado: false · aceite: Anderson · issue: a-boa · rodada: 1 · → falso

**Por que é falso:** não reproduz.

**Evidência:** `a.py:5`
