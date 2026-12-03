# Como mostrar as opções no chat

Estas regras valem quando a skill mostra alternativas de tela no chat, para a escolha ser pelo que se vê. Elas complementam `chat-rules.md` e `design-round.md`: aquelas cobrem o arquivo, o tamanho e a montagem da rodada; esta cobre a página em si — componentes, caixa, escala e conferência.

## Componentes reais

A página usa o bundle CSS do design system, sem os `@import`, e os tokens CSS, os dois embutidos num `<style>`. A Inter entra por `<link>` e é a única fonte externa. O tema vai por `data-theme` no contêiner raiz do tema.

Ícones que no bundle são fonte (o nome do glifo como texto) viram SVG inline, por um script com `MutationObserver` e `setInterval`. O SVG usa `viewBox="0 -960 960 960"` e vem de `@material-symbols/svg-400/rounded/<nome>[-fill].svg` no jsDelivr. O chat bloqueia `@import`, Google Fonts e `data:font/woff2`; sem essa troca, o ícone some.

Quando o componente de botão recebe o texto pela prop `label`, e não como filho, a página faz o mesmo.

## Uma caixa por opção, lado a lado

Cada opção vai numa caixa com `border:1px solid var(--border,#e5e5e5)`, `border-radius:12px` e `padding:12px`. O título é `<letra> <nome>`, com uma linha de descrição. As colunas têm o mesmo `min-height`, para os artboards alinharem.

## Recomendada com destaque leve

Na opção recomendada:

- `border-color:color-mix(in srgb,var(--primary,#2563eb) 55%,transparent)`
- `box-shadow:0 0 0 3px color-mix(in srgb,var(--primary,#2563eb) 10%,transparent)`

Nunca use borda grossa: o peso visual passa da recomendação para a moldura.

## Texto auxiliar claro

O título da opção fica em `#f5f5f5`. A descrição e as notas ficam em `#d4d4d4`. Cinza-escuro some no fundo cinza do chat. A borda das caixas clareia para `rgba(255,255,255,.18)`.

## Sem fundo

O `body` é transparente, sem padding, sem cabeçalho e sem palco colorido em volta. O texto da rodada fica no chat, não na página.

## Resoluções dos artboards mobile

Os artboards mobile têm três resoluções, em dp:

- **Padrão:** 390 × 844
- **Menor:** 320 × 640
- **Maior:** 440 × 956

No chat, a página renderiza sempre a padrão. A menor ou a maior só entra quando alguém pedir. A tela é desenhada nessa resolução; a escala da página, que nunca passa de 1:1, é que a faz caber na largura do chat.

## Sem rolagem, ocupando a largura

Defina `html,body{overflow:hidden}`. A grade usa colunas de largura fixa (`repeat(N,<largura da caixa>)`), `width:max-content`, `padding:4px` (para o halo da recomendada) e `transform-origin:0 0`, dentro de um `.fit`. A largura da caixa acompanha o artboard da página — 390 dp na padrão, ou os dois temas no `.pair` — mais o padding e a borda; 330 px fica menor que a padrão e cortaria o artboard em 1:1.

Um script mede a grade com `getBoundingClientRect().width+2` e aplica `transform:scale(Math.min(1,(clientWidth-1)/w))`. Ele põe no `.fit` a altura já escalada e roda no load, no `resize` e no `document.fonts.ready`. A soma `+2` entra na medida para a borda da última coluna não ser cortada.

## Nunca ampliar acima de 1:1

`Math.min(1, …)` impede ampliar. Uma página maior que 1:1 passa da altura que o chat mostra e os artboards saem cortados. Para ocupar a largura, quem cresce é a grade: claro e escuro ficam lado a lado dentro de cada opção (`.pair`, duas colunas com a largura do artboard, 390 dp na padrão), com mais colunas, até a grade passar da largura do chat e só então reduzir. A medida fixa de 814 px não é a soma de duas padrões e não entra nesta conta.

## Uma linha de artboards por página

A altura do `.fit` é a do artboard (844 dp na padrão, ou a que tiverem pedido) mais a caixa (título, descrição e padding). O teto de cerca de 1000 px não fecha com a padrão já somada à caixa, e a maior o ultrapassa; o limite é uma linha só, porque o chat corta a página alta por baixo, mesmo sem ampliar. Rodada com mais opções ou mais estados vira várias páginas, uma por pergunta ou por par de opções, até 8 por resposta.

## Página ao vivo, imagem só de reserva

Mostre a página HTML ao vivo. A captura JPEG em `data:`, abaixo de 512 KB, fica só de reserva, quando a página ao vivo não puder aparecer. Grave o arquivo no diretório de scratch do chat, com nome novo a cada versão: o chat guarda o visual pelo nome, e regravar no mesmo nome não atualiza a mensagem antiga.

## Conferir no Chrome headless antes de mostrar

Antes de mostrar, tire um PNG no Chrome em modo headless, com `--headless=new --disable-gpu --hide-scrollbars --window-size=<L>,<A> --virtual-time-budget=10000 --screenshot`.

Confira em 1100 e 700 de largura, olhando a borda da última coluna (ela corta se a largura medida não somar a borda). Meça a altura do `.fit` em 1555 e em 900. Leia cada PNG antes de mostrar: corte, coluna estourada e contraste ruim se corrigem na página, com nome novo.

## O gerador de tokens

O gerador de tokens do projeto nunca recebe `--help`. Esse argumento cria uma pasta `--help/` no diretório de trabalho, em vez de só imprimir a ajuda.
