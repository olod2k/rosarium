# Rosarium

Rosário interativo em latim, com tradução em português. Uma página só (`index.html`, sem build), as pinturas em `arte/` e as peças do terço em `terco/`.

- Toque à direita para avançar e à esquerda para voltar (no terço ou no texto), deslize para os lados ou use as setas do teclado. Cada gesto passa uma só conta.
- O terço aparece inteiro e parado: a volta é uma curva solta em torno da pintura (`DRAPE`), e a luz passa de conta em conta, da medalha para a esquerda. No celular o pendente desce ao lado do texto; em tela larga, entre a pintura e o texto (`geometry()` em `index.html`). Glória, Ó meu Jesus, mistério e Pai-Nosso são rezados na mesma conta grande. Madrepérola (gozosos), madeira (dolorosos), granada (gloriosos); contas do Pai-Nosso em medalhinhas de ouro velho com a imagem de Maria.
- Ave-Marias e Pai-Nossos repetidos mostram só o começo, com "Ver completa"; no lugar fica o mistério para meditar. Os textos longos vão para dentro da volta. Zoom no texto: pinça sobre ele, Ctrl + roda do mouse ou o botão AA. 
- O terço é um objeto: puxe uma conta e a corrente vem atrás (`step()`); dois dedos, a roda do mouse ou a lupa aproximam e giram só ele, com a pintura parada. "Voltar ao lugar" arruma.
- As pinturas de cada mistério se revezam ao longo da dezena (`ART`) e preenchem a volta, cortando no máximo 18% de um lado.
- Mistérios, idioma, tamanho da letra, e som ficam nos três pontinhos.
- Mistérios por dia, como no documento de origem: gozosos (segunda e quinta), dolorosos (terça e sexta), gloriosos (quarta, sábado e domingo).
- O ponto da oração fica guardado no aparelho por seis horas (`localStorage`, chave `rosarium_v1`).

No ar em https://orosario.pages.dev (Cloudflare Pages, projeto `orosario`, envio direto: um push aqui não atualiza o site).

## Textos

Orações em latim e descrições dos mistérios: documento "ROSARIO". As traduções e as leituras foram acrescentadas depois e conferidas em 1/jan/2027 com o Compêndio do Catecismo e as páginas do Rosário em vatican.va e, na oração de Fátima, com fatima.pt. Na ladainha, algumas invocações seguem a tradução literal do latim (por exemplo, "Espelho de justiça"), e não a versão mais livre do Vaticano.

As reflexões no início de cada mistério (`REFL` em `index.html`) foram escritas para este site. Não são textos oficiais da Igreja.

Os trechos bíblicos (`GOSP`) são tradução própria do latim, conferida com a Vulgata Clementina e a Nova Vulgata (vatican.va). Não são o texto litúrgico da CNBB, que tem direitos reservados.

## Aplicativo

`manifest.webmanifest`, `sw.js` e `icones/` permitem instalar e usar sem internet. O aplicativo abre em tela cheia (`display: fullscreen`), porque o Android pinta a faixa dos gestos com uma cor fixa do manifesto. Ao trocar ou renomear arquivos de `arte/`, `terco/` ou `fontes/`, mude o nome do `CACHE` em `sw.js`. Fontes: Marcellus e Literata (SIL Open Font License), em `fontes/`.

## Terço

O Cristo do crucifixo e a plaquinha INRI são fotos de uma peça florentina de bronze dourado, c. 1550 (Art Institute of Chicago, 22472, CC0), recortadas em `terco/corpo.webp` e `terco/inri.webp`. Nas contas do Pai-Nosso e na medalha está a *Imaculada Conceição* de Murillo, c. 1680 (Cleveland Museum of Art, 1959.189, CC0), em `terco/fonte-maria-*.jpg`. Contas, medalha, cruz e elos foram modelados e renderizados no Blender (`bpy` 5.2, Cycles) e são imagens com transparência. Cada conta tem 9 ângulos, para a luz vir sempre do mesmo lado. Para refazer, na pasta `terco/`:

    pip install bpy==5.2.6 pillow numpy
    mkdir r; for p in g d l link pai cruz; do python terco3d.py $p r 64; done
    python terco3d.py maria r 96 fonte-maria-conta.jpg; python terco3d.py medal r 96 fonte-maria-medalha.jpg
    python empacotar.py

## Pinturas (domínio público, CC0)

- Metropolitan Museum of Art, 437216 (1987.290.3a–p): *The Fifteen Mysteries and the Virgin of the Rosary*, pintor de Bruxelas, c. 1515–20. Catorze mistérios e a imagem de abertura.
- Art Institute of Chicago, 102088: *Assumption of the Virgin*, Marcellus Coffermans, século XVI. Usada no quarto glorioso, porque o painel do retábulo mostra a morte de Maria, e não a Assunção.

- Segundas e terceiras pinturas da dezena (arquivos com `b` e `c`): Art Institute of Chicago 16327, 184371, 80537, 234781, 183006, 80084, 19336, 16313, 41217, 87479, 16499 (Manet); Metropolitan 435853 e 437371 (Rafael); Cleveland Museum of Art 1959.189; via Wikimedia Commons, em domínio público: Flagelação de Caravaggio (Capodimonte) e Visitação de Ghirlandaio (Louvre). Evitar miniaturas e painéis medievais de desenho duro. A Apresentação no Templo e "Jesus entre os doutores" têm uma só pintura.

Os painéis do retábulo foram recortados da foto do museu e ampliados cerca de duas vezes com o modelo Real-ESRGAN (`realesr-general-x4v3`), misturado à imagem original. As gravuras de Dürer usadas antes estão no histórico do git.
