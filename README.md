# Rosarium

Rosário interativo em latim, com tradução em português. Uma página só (`index.html`, sem build), as pinturas em `arte/` e as peças do terço em `terco/`.

- Toque à direita para avançar e à esquerda para voltar (no terço ou no texto), deslize para os lados ou use as setas do teclado. Cada gesto passa uma só conta.
- O terço aparece inteiro e parado: a volta é uma curva solta em torno da pintura (`DRAPE`), e a luz passa de conta em conta, sempre no sentido anti-horário, em qualquer tela. No celular o pendente desce ao lado do texto; em tela larga, entre a pintura e o texto (`geometry()` em `index.html`). Glória, Ó meu Jesus, mistério e Pai-Nosso são rezados na mesma conta grande. Madrepérola (gozosos), madeira (dolorosos), granada (gloriosos); contas do Pai-Nosso em medalhinhas de ouro velho com a imagem de Maria.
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

## Pinturas (domínio público)

Fotos do Art Institute of Chicago, Cleveland Museum of Art e Wikimedia Commons, recortadas na cena principal (proporção perto de 0,9) para preencher a volta. Preferir desenho natural (Renascença tardia em diante); evitar painéis e miniaturas medievais ou flamengos de desenho duro. O retábulo de Bruxelas e as gravuras de Dürer usados antes estão no histórico do git.

- `g0` A Anunciação, Murillo, c. 1660
- `g0b` A Anunciação, Philippe de Champaigne, c. 1644
- `g1` A Visitação, Philippe de Champaigne, século XVII
- `g1b` A Visitação, Domenico Ghirlandaio, 1491
- `g2` A Adoração dos Pastores, Murillo, c. 1657
- `g2b` A Adoração dos Pastores, Gerard van Honthorst, 1622
- `g2c` O Nascimento de Jesus, Fra Bartolommeo, 1504–7
- `g3` A Apresentação no Templo, Philippe de Champaigne, 1648
- `g3b` A Apresentação no Templo, Luca Giordano, c. 1670
- `g4` Jesus entre os doutores, Paolo Veronese, c. 1560
- `g4b` Jesus entre os doutores, Jusepe de Ribera, século XVII
- `d0` Jesus no Getsêmani, Heinrich Hofmann, c. 1890
- `d0b` Jesus no Getsêmani, Gerard van Honthorst, c. 1617
- `d1` A Flagelação, Caravaggio, 1607
- `d1b` A Flagelação, Peter Paul Rubens, c. 1617
- `d2` A Coroação de Espinhos, Caravaggio, c. 1603
- `d2b` A Coroação de Espinhos, Anthony van Dyck, c. 1619
- `d2c` Jesus escarnecido pelos soldados, Édouard Manet, 1865
- `d3` Jesus carrega a cruz, Ticiano, c. 1560
- `d3b` Jesus carrega a cruz, Sebastiano del Piombo, c. 1515–17
- `d3c` Jesus carrega a cruz, Anthony van Dyck, c. 1618
- `d4` A Crucifixão, Anthony van Dyck, c. 1618
- `d4b` Cristo crucificado, Diego Velázquez, c. 1632
- `d4c` A Crucifixão, Francisco de Zurbarán, 1627
- `l0` A Ressurreição, Peter Paul Rubens, c. 1616
- `l0b` A Ressurreição, Cecco del Caravaggio, c. 1619–20
- `l1` A Ascensão, Gustave Doré, 1879
- `l1b` A Ascensão, Rembrandt, 1636
- `l2` Pentecostes, Juan Bautista Maíno, c. 1615–20
- `l2b` Pentecostes, Anthony van Dyck, c. 1618–20
- `l3` A Assunção de Maria, Guido Reni, c. 1642
- `l3b` A Assunção de Maria, El Greco, 1577–79
- `l4` A Coroação de Maria, Diego Velázquez, c. 1635
- `l4b` A Coroação de Maria, Annibale Carracci, c. 1595
- `ini` Nossa Senhora do Rosário, Murillo, c. 1675–80
- `inib` A Imaculada Conceição, Murillo, c. 1680
