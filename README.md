# Rosarium

Rosário interativo em latim, com tradução em português. Uma página só (`index.html`, sem build), as gravuras em `arte/` e as peças do terço em `terco/`.

- Toque à direita para avançar e à esquerda para voltar (no terço ou no texto), deslize para os lados ou use as setas do teclado. Cada gesto passa uma só conta.
- O terço pende em U em volta da gravura, com a conta atual embaixo, no centro. Glória, Ó meu Jesus, mistério e Pai-Nosso são rezados na mesma conta grande, e a corrente só anda quando a conta muda. Madrepérola (gozosos), madeira (dolorosos), granada (gloriosos); contas do Pai-Nosso em metal.
- A oração aparece reduzida; deslize o texto para cima ou toque em "Ler completa". A escolha fica guardada.
- Mistérios, idioma, tamanho da letra, som e o ponto em que você está ficam nos três pontinhos.
- Mistérios por dia, como no documento de origem: gozosos (segunda e quinta), dolorosos (terça e sexta), gloriosos (quarta, sábado e domingo).
- O ponto da oração fica guardado no aparelho por seis horas (`localStorage`, chave `rosarium_v1`).

No ar em https://orosario.pages.dev (Cloudflare Pages, projeto `orosario`, envio direto: um push aqui não atualiza o site).

## Textos

Orações em latim e descrições dos mistérios: documento "ROSARIO". As traduções e as leituras foram acrescentadas depois e conferidas em 1/jan/2027 com o Compêndio do Catecismo e as páginas do Rosário em vatican.va e, na oração de Fátima, com fatima.pt. Na ladainha, algumas invocações seguem a tradução literal do latim (por exemplo, "Espelho de justiça"), e não a versão mais livre do Vaticano.

As reflexões e os frutos no início de cada mistério (`REFL` em `index.html`) foram escritos para este site. Não são textos oficiais da Igreja; os frutos seguem a tradição devocional, com palavras próprias.

Os trechos bíblicos (`GOSP`) são tradução própria do latim, conferida com a Vulgata Clementina e a Nova Vulgata (vatican.va). Não são o texto litúrgico da CNBB, que tem direitos reservados.

## Aplicativo

`manifest.webmanifest`, `sw.js` e `icones/` permitem instalar e usar sem internet. O aplicativo abre em tela cheia (`display: fullscreen`), porque o Android pinta a faixa dos gestos com uma cor fixa do manifesto. Ao trocar ou renomear arquivos de `arte/`, `terco/` ou `fontes/`, mude o nome do `CACHE` em `sw.js`. Fontes: Marcellus e Literata (SIL Open Font License), em `fontes/`.

## Terço

O Cristo do crucifixo é a foto de uma peça de prata espanhola do século XVI (Cleveland Museum of Art, 1950.366, CC0), recortada em `terco/corpo.webp`. Contas, medalha, cruz e elos foram modelados e renderizados no Blender (`bpy` 5.2, Cycles) e são imagens com transparência. Cada conta tem 9 ângulos, para a luz vir sempre do mesmo lado. Para refazer, na pasta `terco/`:

    pip install bpy==5.2.6 pillow numpy
    mkdir r; for p in g d l link medal cruz; do python terco3d.py $p r 64; done
    python empacotar.py

## Gravuras (domínio público, CC0)

- Art Institute of Chicago: Albrecht Dürer. Obras 4152, 30463, 43915, 43927, 43930 (gozosos); 133809, 133811, 68079, 133848, 133814 (dolorosos); 111985, 21924, 28304 (Ressurreição, Assunção, Coroação); 28307 (abertura).
- Cleveland Museum of Art: A Ascensão, Dürer (1962.392); Pentecostes, Georg Pencz (1946.399).

As imagens foram recortadas e passadas para tons de cinza.
