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

## Rodada 2

O PR continua em **Requer alterações** até o revisor reverificar. A correção partiu de `c983178`.

- A1: o estado é o token inteiro. `verified_pending`, `verified-nao` e `verified2` recusam. Teste `test_review_record.py::test_state_token_is_compared_whole`. Mutante: cortar o token no primeiro símbolo.
- A2: Alta ou Média sem o campo recusa; `importante` com `bloqueante: sim` bloqueia fora de `REV-026` e `REV-027`; a isenção fica só nesses dois; Baixa com `bloqueante: sim` não bloqueia e é acusada. Testes `test_high_and_medium_without_the_blocking_field_fail_closed`, `test_importante_with_sim_blocks_outside_legacy_reviews`, `test_baixa_with_sim_does_not_block_and_is_accused`. Mutantes: campo ausente vira não bloqueante; importante fora do legado não bloqueia; Baixa com sim não é acusada.
- A3: bloqueante em `deferred` ou `false` só fecha com `aceite: Anderson` e `issue:` existente. Teste `test_blocking_deferred_and_false_need_acceptance_and_an_issue`. Mutante: esses estados liberam o bloqueante.
- A4: JSON inválido falha numa linha e não sobrescreve; a migração grava com lock e rename. Testes `test_invalid_json_is_one_line_and_does_not_overwrite` e `test_migration_locks_and_renames_atomically`. Mutantes: JSON inválido vira `{}` e é gravado; migração sem lock.
- A5: parecer sem `### A<n>` recusa, salvo a linha `sem achados`. Teste `test_review_without_findings_needs_the_mark`. Mutante: some a marca.
- A6: a seta é linear. Teste `test_arrow_on_a_long_line_stays_fast`, 20 mil espaços, teto de 0,5 s, e o código da função não usa regex. Mutante: a seta volta a ser regex.
- A7: o mapa dos estados está em `references/review.md`, sem renomear. `fixed` ↔ `fixed_unverified`, `verified` ↔ `verified_fixed`, `false` ↔ `disputed`, `deferred` ↔ `accepted_risk`. `open` não tem nome na nota. `stale` não é gravado.
- A9: os dois manifestos passam pelo checador. Iguais, acusa só o caminho antigo deste plano. Divergentes, a linha manda a coordenação apagar o arquivo antes de fechar. Outro plano não trava. Teste `test_both_names_go_through_the_checker`. Mutantes: mensagem some; outro plano trava.
- A11: rótulo desconhecido não vira Baixa; só `###` abre achado; `bloqueante: simulado` não é `sim`; `legacy-manifest` continua erro. Testes `test_unknown_severity_label_is_not_baixa`, `test_only_a_third_level_heading_starts_a_finding`, `test_blocking_value_is_the_whole_token`, `test_plan_state.py::test_legacy_manifest_of_this_plan_is_an_error`.
- A12: `tokens` é `null` ou inteiro `>= 0`. `True`, `False` e `-1` recusam. Teste `test_tokens_are_null_or_a_non_negative_integer`. Mutante: bool e negativo passam.
- O `check_notes.py` avisa `finding-without-state`, `verified-without-evidence` e `fixed-without-sha`. Testes em `notes-checker/scripts/tests/test_finding_rules.py`.

A10, a leitura fora da raiz por `../`, fica para a entrega 2. O chamador de `append_review_event` também.

plan-runner: 248 testes, todos verdes. meeting-runner, de novo, na raiz de cada checkout: 304 testes, 5 falhas e 6 skips, listas iguais em `5aee136` e na ponta. O revisor viu 0 falhas e 6 skips; as 5 falhas se reproduzem aqui e são do ambiente. `REV-026*` e `REV-027*` não foram reescritos.

## Rodada 3

O PR continua em **Requer alterações** até o revisor reverificar.

A opção do R1: nenhum texto do parecer prova o aceite. Qualquer texto no REV forja o aceite, e isso fica para o verbo da entrega 2. Bloqueante em `deferred`, em `false` e na entrada `accepted_risk` (o mapa grava `deferred`) não fecha nesta entrega. A recusa é uma linha que aponta esse verbo. O caminho `aceite:` mais issue saiu. S1, a conferência de que a issue existe, saiu junto com esse caminho.

Onde ficou cada Média:

- A isenção do `finding-without-state` entra neste PR. Vale só para `work/reviews/REV-026-pln-021-p1-a-p7.md` e `work/reviews/REV-027-pln-021-p11.md`. Em `5aee136` esses dois arquivos tinham 0 avisos. Com a isenção, continuam com 0.
- O parser linear da seta (A6) entra neste PR. `arrow_destination` percorre a linha com `find` e `strip`, sem regex. O teste usa 200 mil espaços e o teto de 1 s. O mutante que volta `re.search` morre.
- A PLN-017 foi medida antes de qualquer mudança. No clone `--single-branch` de `workstream/playground` em `5aee136`, `test_pln017_closed_finds_the_evidence_and_the_hours` passa. No clone `--single-branch` da ponta `80edbdf`, falha: espera `review-empty` de `REV-023`, e esse parecer só aparece quando o git enxerga outras branches locais. A regressão é deste PR. A correção entra aqui: o parecer fica no fixture `tests/fixtures/raiz/work/reviews/REV-023-pln-017-meeting-runner-v2-final.md`, e o teste deixa de depender de branch local.

- R1 `deferred`: `test_review_record.py::test_blocking_deferred_never_closes_even_with_acceptance_and_issue`. Mutante: tirar `deferred` do conjunto que recusa.
- R1 `false`: `test_blocking_false_never_closes_even_with_acceptance_and_issue`. Mutante: tirar `false` do conjunto.
- R1 `accepted_risk`: `test_blocking_accepted_risk_never_closes_even_with_acceptance_and_issue`. Mutante: tirar o alias do mapa. Os três trazem `aceite: Anderson` e a issue `a-boa`, e mesmo assim recusam.
- R2: `test_link_label_does_not_exempt_the_old_map`, `test_rev_026_qualquer_is_not_exempt`, `test_rev_02_prefix_is_not_exempt`, `test_only_the_two_on_disk_names_are_exempt`. Mutantes: isentar pelo rótulo `REV-027`, por prefixo `REV-026` e por prefixo `REV-02`. O de `REV-02` é o S2.
- R3: `test_high_or_medium_with_nao_and_no_state_is_refused`. Mutante: Alta ou Média com `bloqueante: não` e sem estado fecha. `test_item2_targets` deixou de fixar esse fechamento.
- `finding-without-state`: `test_finding_rules.py::test_legacy_files_skip_finding_without_state`. Mutante: a isenção some.

plan-runner neste workspace: 255 testes, verdes. No clone `--single-branch` da ponta, com estes arquivos, também 255, verdes. meeting-runner, de novo, na raiz de cada checkout: 304 testes, 5 falhas e 6 skips, listas iguais em `5aee136` e na ponta. `REV-026*` e `REV-027*` não foram reescritos.
