---
scope:
  - workspace
tags:
  - planning
  - tooling
---

# PLN-027: a base da revisão no plan-runner

Entrega 1 de 3. A base de dados e de estado do ciclo de revisão da skill `plan-runner`, sem abrir sessão de revisão.
Branch `builder/plan-runner-review-loop-e1`, a partir de `workstream/playground` em `5aee136`.

## O que se fez

- O manifesto `.sessions/pln-nnn/execucao.json` passa a se chamar `execution.json`. Se só existir o nome antigo, a leitura avisa numa linha, grava o nome novo e deixa o antigo no disco. O fallback sai quando nenhum `.sessions/*/` tiver `execucao.json`; enquanto algum restar, o `close_check.py` e o `plan_state.py` acusam o caminho, numa linha.
- Cada achado do parecer ganha `id`, `severity` (`high`, `medium`, `low`, exibidos como Alta, Média e Baixa), `blocking`, `confidence`, `destination`, `state` (`open`, `fixed`, `verified`, `false`, `deferred`) e `round`. O estado fica no parecer e é espelhado em `findings` no `execution.json`.
- `review_log` guarda `review_requested`, `review_verdict`, `finding_state_changed` e `round_closed`, cada um com `timestamp`, `round` e `tokens`. `tokens` fica null até o runtime informar o consumo, e esse null não trava.
- O mapa lê o parecer antigo sem reescrevê-lo: `importante` vira Alta não bloqueante e `sugestão` vira Baixa. Gravidade ausente ou desconhecida, no formato novo ou no antigo, recusa o fechamento numa linha e não vira Baixa. Achado bloqueante em `open` ou `fixed`, ou sem estado, não fecha até `verified`.
- `work/reviews/REV-026*` e `work/reviews/REV-027*` não foram reescritos. Nenhuma linha nova de gravidade ou de bloqueio aparece neles.
- A seta no título não cobre o destino da citação. Quando a citação traz `→`, esse é o destino, e `→ falso` vira `state: false`. Sem seta na citação, vale a do título. `REV-027/A2` e `REV-027/A30` deixam de falhar por isso. `REV-027/A11` continua com o destino `issue (já existia antes do P11)`, que o checador não reconhece.

## Mapa de nomes

| Nome antigo | Nome gravado |
| :-- | :-- |
| `execucao.json` | `execution.json` |
| `importante` | `severity: high`, `blocking: false`, rótulo Alta |
| `sugestão` | `severity: low`, `blocking: false`, rótulo Baixa |
| `aberto` | `state: open` |
| `corrigido` | `state: fixed` |
| `verificado` | `state: verified` |
| `falso` (estado, ou destino sem estado) | `state: false` |
| `adiado` | `state: deferred` |
| timestamp do evento | `timestamp` |
| consumo ainda não informado | `tokens: null` |

## Commits

- `8372db664f66e454ed95ab2a2d401bf0b10bb7a3` — renomeia o manifesto do plano para `execution.json`
- `26cfa3f2ae845e1700ecea25e0ab9b0688e304a1` — lê gravidade e estado do achado e recusa o fechamento fechado

Autor dos dois: Bob The Builder, bob@brza.dev.

## Testes

Antes, em `5aee136`:

```bash
python3 -I -m unittest discover -s .claude/skills/plan-runner/scripts/tests -q
```

215 testes, todos verdes.

```bash
python3 -I -m unittest discover -s .claude/skills/meeting-runner/scripts/tests -q
```

304 testes, 5 falhas e 6 pulados. As falhas já estavam lá: `test_so_o_que_mudou_depois_do_inicio`, `test_open_do_v2_so_com_provider_session_vale_como_sessao_do_claude`, `test_open_sem_id_session_depois_send_turn_e_close_a_persona_claude_e_medida`, `test_settle_relê_ate_o_turno_chegar` e `test_cabecalho_da_coluna_de_custo_leva_o_rotulo`.

Depois, na ponta desta entrega:

```bash
python3 -I -m unittest discover -s .claude/skills/plan-runner/scripts/tests -q
```

232 testes, todos verdes.

A meeting-runner repetiu o mesmo resultado: 304 testes, as mesmas 5 falhas e 6 pulados. Nenhum teste abre sessão real.

No `github.com/brz-anderson/brza-studio`, branch `master` (clone raso), a busca por `plan-runner`, `execucao` e `execution.json` não achou linha. O fluxo de lá não usa estes scripts.

## Mutações

Cada mutante foi aplicado no código e a suíte correspondente rodou em seguida. O arquivo voltou ao original depois de cada um. Todos morreram:

| Mutante | Resultado |
| :-- | :-- |
| bloqueante em `open` passa | morreu |
| bloqueante em `fixed` passa | morreu |
| qualquer bloqueante passa | morreu |
| severidade desconhecida vira `low` | morreu |
| severidade ausente é ignorada | morreu |
| severidade desconhecida é ignorada | morreu |
| `importante` passa a bloquear | morreu |
| Baixa com `bloqueante: sim` passa a bloquear | morreu |
| estado desconhecido é ignorado | morreu |
| `tokens` null recusa o evento | morreu |
| leitura do nome antigo não avisa | morreu |

Nenhum destes sobreviveu.

## Isolamento e segredos

A busca pedida nas linhas adicionadas do diff contra `origin/workstream/playground` saiu vazia. O comando não é repetido aqui para a própria nota não reintroduzir os termos procurados.

```bash
gitleaks detect --source . --log-opts='origin/workstream/playground..HEAD' --redact
```

gitleaks 8.30.1: 2 commits, cerca de 41 KB, `no leaks found`.

## Fora desta entrega

Ficou de fora, de propósito: `review open|wait|verdict`, o limite de 3 rodadas, a sessão nova, o gate por passo, o Bugbot e a instrumentação de tokens. Esta entrega só grava o estado e o registro; `tokens` permanece null.

## Nomenclatura e veredito

Nenhuma norma escrita deste repositório cobre as duas metades juntas: gravar identificador e valor em inglês e exibir um rótulo em pt-BR, como `severity: high` mostrado como Alta. Não há citação para essa frase.

O que existe, e não chega nisso:

- `work/README.md`, seção "As propriedades": chave de campo e valor de vocabulário fechado (`status`, `type`, `priority`, `tags`) são identificador em inglês. Não fala de rótulo de exibição.
- `AGENTS.md`, na abertura sob o H1 "AGENTS.md — brza-workspace": chave de dado em inglês, e o pt-BR fica no texto que volta ao usuário. Não fala de um rótulo separado para o valor gravado.

O primeiro parecer deste PR saiu com o rótulo "aprovado com condições". O Anderson corrigiu o rótulo em 03/12, às 15h23 BRT. O vocabulário passa a ser o do GitHub: **Aprovado** quando não há bloqueante aberto, **Requer alterações** quando há, **Reprovado** só quando o PR não pode entrar de jeito nenhum, por risco de segurança ou por um problema grave que faria mal se fosse aceito. Em `85a6109` e em `ad4bf20` o PR está em **Requer alterações**, com A1, A2, A3 e A8 abertos. O schema de veredito do código não muda nesta entrega.

A entrega 2 vai gravar o veredito como `approved`, `changes_requested` ou `rejected`, exibido como Aprovado, Requer alterações e Reprovado. O validador vai recusar qualquer outro valor, inclusive as formas em português.
