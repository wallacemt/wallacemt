# Asset prompts — README do perfil (underground street · roxo)

Pacote de prompts para gerar as ilustrações do README no ChatGPT (gpt-image).
Cada asset tem: **onde entra**, **tamanho**, **referências para anexar** e o **prompt** (em inglês, rende mais).

## Como usar

1. Gere **um asset por vez**, anexando só as 1–3 referências indicadas no asset (não todas).
2. Cole o **STYLE BASE** e depois o prompt do asset.
3. Salve o resultado cru em `assets/src/<id>.png` (tamanho de geração). Eu faço crop, resize, otimização e o grade de cor final.
4. Se o texto sair errado, **não insista**: quase todos os prompts pedem imagem **sem texto** (o texto entra depois, via SVG).
5. Tamanhos de geração usados: `1024x1024`, `1536x1024` (paisagem) e `1024x1536` (retrato). Se o seu ChatGPT oferecer outros, ajuste o crop, não o conteúdo.

### Regras que valem para todos

- **Fundo sempre opaco e escuro** (nada de transparência). O README aparece em tema claro e escuro, e um asset com fundo próprio funciona nos dois.
- **Sem texto legível, logos, marcas ou rostos de pessoas reais.** As referências de pôster (Spider-Punk/Marvel, capas de Wattpad) valem **só como estilo** (halftone, papel, tipografia colada), nunca para copiar personagem, rosto ou texto.
- Largura útil do README ≈ **830 px**. Todo asset final sai em **2×** (1660 px) para ficar nítido em tela retina.
- Peso: estáticos ≤ 400 KB (WebP/JPG), loops ≤ 1,5 MB.

### Paleta

| Uso | Cor |
|---|---|
| Fundo | `#0f0526` |
| Roxo escuro | `#2f0559` |
| Orquídea | `#8921a6` |
| Neon | `#d629d9` |
| Acento raro (≤10%) | rosa quente `#ff3d9a` e ciano `#35e0ff`, só em reflexos de neon |

---

## STYLE BASE (cole antes de cada prompt)

```
Dark underground street-art cyberpunk night aesthetic. Dominant palette: deep violet #0f0526, dark purple #2f0559, orchid #8921a6 and neon magenta #d629d9; tiny hot-pink and cyan accents only inside neon reflections. Wet asphalt reflections, rain, neon glow, film grain, risograph / xerox photocopy texture, halftone dots, slightly imperfect hand-made zine edges. Moody, cinematic, lofi. Opaque dark background. No readable text unless explicitly requested, no watermark, no logos, no real people or celebrities, no copyrighted characters.
```

## Mapa das referências

| Arquivo (`/refs`) | O que é | Usar para |
|---|---|---|
| `130c910d…` | beco ilustrado, linha de tinta, neon roxo/laranja | traço ilustrado, loop L1 |
| `2c24a149…` | neon vertical em katakana, fundo preto | ornamento neon (A09) |
| `37285530…` | rua molhada com trem elevado, chuva | loop L3, banner |
| `63214f64…` | quadro "zine aesthetic" (fotocópia, papel rasgado, duotone, borda à mão) | todo o lado claro/zine |
| `6edc1396…` | pôster halftone em papel bege, colagem | tema claro, moldura |
| `7e75bbc2…` | ponto de ônibus futurista, ciano/rosa | loop L3 (recolorir para roxo) |
| `8ecf31a4…` | terraço roxo, gato de costas, lua, skyline | banner dark (A01), loop |
| `aa4483f6…` | rua com grafite, chuva, reflexos | loop L2 |
| `b9adc910…` | grade de pôsteres coloridos, tipografia grunge | tema claro, moldura |
| `d8e0eb68…` | beco neon largo, rosa/ciano | loop L1 |
| `f659bd5d…` | rodovia, lua rosa, skyline, nuvens | rodapé (A07) |
| `transferir.png` | sticker-bomb de grafite todo roxo | stickers e divisores |

---

# A. Estáticos

## A01 · hero-dark

- **Onde:** topo do README (tema escuro), no lugar do banner `capsule-render`. O título entra por cima, em SVG.
- **Gerar:** `1536x1024` · **Final:** `1660x400` (crop da faixa central) · WebP ≤ 300 KB
- **Composição:** o conteúdo importante fica na **faixa horizontal central (~40% da altura)**; o terço esquerdo é mais escuro e calmo, para receber o texto.
- **Refs:** `8ecf31a4…`, `f659bd5d…`

```
Wide panoramic night view from a rainy rooftop terrace over a dense neon city skyline, a black cat sitting on the railing seen from behind, large pink-violet full moon behind purple storm clouds, a few vertical neon signs with abstract glyphs (no readable text), wet rooftop reflecting magenta light. Keep all key elements inside the horizontal middle band of the image; left third darker and calmer with empty negative space; top and bottom areas can be plain sky and plain wet floor. Painterly anime-background quality with visible film grain.
```

## A02 · hero-light

- **Onde:** topo do README no **tema claro** (`<source media="(prefers-color-scheme: light)">`).
- **Gerar:** `1536x1024` · **Final:** `1660x400` · WebP ≤ 300 KB
- **Refs:** `63214f64…`, `6edc1396…`

```
Zine / photocopy collage panorama on warm beige newsprint paper: a high-contrast halftone photocopy of a neon city skyline and a small cat silhouette, torn paper edges, tape pieces, hand-drawn doodle border lines, a risograph duotone layer in violet #8921a6 and dark purple #2f0559 over cream paper, subtle paper grain and ink misregistration. Keep key elements inside the horizontal middle band; left third has empty paper space for overlaid text. No readable text, no faces.
```

## A03 · dividers (folha com 4 faixas)

- **Onde:** separadores entre as seções (substitui os `---`).
- **Gerar:** `1536x1024`, 4 faixas empilhadas num fundo preto · **Final:** cada faixa recortada em `1660x120` · WebP ≤ 60 KB cada
- **Refs:** `transferir.png`, `63214f64…`

```
A design sheet with exactly four horizontal divider strips stacked vertically on a flat solid near-black #0f0526 background, each strip full width, about 12% of the image height, evenly spaced with clear black gaps:
1) purple and black diagonal caution tape with slightly torn edges,
2) a torn strip of photocopy paper with halftone dots and a hand-drawn dashed line,
3) barbed wire glowing with soft neon magenta light,
4) a horizontal spray-paint stroke in orchid purple with dripping paint.
No text, no extra objects, strips must not touch each other.
```

## A04 · section stickers (4 ícones numa folha)

- **Onde:** ícone ao lado dos títulos Projects, Stack, Certs, Activity.
- **Gerar:** `1024x1024` · **Final:** cada sticker em `400x400` (exibido a 200 px) · WebP ≤ 40 KB cada
- **Refs:** `transferir.png`, `63214f64…`

```
A sticker sheet on a flat solid near-black #0f0526 background with exactly four die-cut stickers in a 2x2 grid, evenly spaced, each with a thick white outline and a slight sticker-peel shadow, purple-and-magenta graffiti illustration style with bold black outlines, glossy highlights and halftone shading:
top-left: a spray paint can with dripping paint,
top-right: an old CRT monitor showing a glowing terminal cursor (no readable text),
bottom-left: a punk-style enamel badge / medal with a ribbon,
bottom-right: a coiled snake with sparkles.
Palette strictly purple, orchid, magenta and black with white outlines. No text.
```

## A05 · project-frame

- **Onde:** moldura de cada card de projeto (grade de 2 colunas). O script preenche o preview, o título e as techs por cima.
- **Gerar:** `1536x1024` · **Final:** `820x500` (resize) · WebP ≤ 120 KB
- **Refs:** `6edc1396…`, `b9adc910…`

```
An empty poster frame, front view, centered: a wheatpaste street poster pasted on a dark concrete wall, torn paper edges, tape corners, halftone and xerox grain, small graffiti tags in purple around it. The inside of the poster is a large clean rectangular area filled with flat dark violet #0f0526, occupying about 70% of the poster width and 60% of its height, left-aligned, completely empty and uniform (no texture, no drawing) so content can be placed there later. A narrow strip below that area is also empty. No text anywhere.
```

## A06 · mascot

- **Onde:** avatar na seção "about" / canto do hero.
- **Gerar:** `1024x1024` · **Final:** `512x512` · WebP ≤ 80 KB
- **Refs:** `8ecf31a4…`, `transferir.png`

```
A hooded developer character sitting on a rooftop with a laptop, face completely hidden in shadow under the hood (no visible face), a black cat beside them, neon purple rim light, bold ink outlines and flat cel shading with halftone shadows, sticker style with a thick white die-cut outline, centered on a flat dark violet #0f0526 background. Square composition with generous margin around the figure. Palette purple, orchid, magenta, black. No text.
```

## A07 · footer-skyline

- **Onde:** rodapé do README.
- **Gerar:** `1536x1024` · **Final:** `1660x300` (crop da faixa inferior-central) · WebP ≤ 200 KB
- **Refs:** `f659bd5d…`

```
Wide night skyline at dusk seen from an elevated highway, giant pink-violet moon, dramatic magenta and purple clouds, dark skyscrapers with lit windows, a few car tail lights on the road, neon signs with abstract glyphs (no readable text). Key content in the lower-middle band; the very bottom edge fades to near-black #0f0526 so it blends with the page. Painterly, grainy, lofi.
```

## A08 · grain tile (textura)

- **Onde:** overlay de textura com baixa opacidade dentro dos SVGs (dá cara de fotocópia).
- **Gerar:** `1024x1024` · **Final:** `512x512` repetível · PNG ≤ 150 KB
- **Refs:** `63214f64…`

```
A seamless tileable texture: photocopy toner noise, halftone dots and fine paper dust in black and white only, no recognizable objects, uniform density across the whole square, no vignette, no borders, edges must match when tiled.
```

## A09 · neon ornaments

- **Onde:** detalhe composto dentro do banner e do SVG de status (ornamento lateral).
- **Gerar:** `1024x1536` · **Final:** `300x900` · WebP ≤ 60 KB
- **Refs:** `2c24a149…`

```
A vertical neon tube sign mounted on a clear acrylic panel against a pure black wall, glowing orchid-purple #d629d9 with a soft bloom, made of abstract katakana-like glyphs stacked vertically (not meant to be readable), a small neon cat-face icon below it. Pure black surroundings, nothing else in the frame.
```

## A10 · vinyl (disco do card de música)

- **Onde:** card "now spinning". A capa do álbum real entra no rótulo central; o disco gira em SVG.
- **Gerar:** `1024x1024` · **Final:** `480x480` · PNG/WebP ≤ 80 KB
- **Refs:** `transferir.png`, `8ecf31a4…`

```
A top-down view of a black vinyl record, centered, with glossy grooves reflecting violet and magenta neon light, an empty circular center label filled with flat solid orchid #8921a6 and a tiny spindle hole, subtle scratches and dust, a faint halftone grain. Pure flat near-black #0f0526 background, nothing else in the frame, perfectly circular and centered with even margin. No text.
```

---

# B. Loops animados (GIF/WebP)

O GPT gera **imagens, não vídeo**. Gere o quadro-base de cada loop; **eu animo** (chuva em camadas, flicker de neon, parallax leve, jitter de papel) com `ffmpeg`/SVG e entrego o loop final.

- **Gerar:** `1536x1024` · **Final:** `830x467` @ 12 fps, 4–6 s · GIF/WebP ≤ 1,5 MB
- **Composição comum:** separar visualmente 3 planos (primeiro plano com fios/objetos, plano médio com letreiros, fundo com skyline). Céu ou fundo com área lisa para a chuva.
- Substituem os 5 GIFs atuais (3 escuros, 2 claros), que somam cerca de 12 MB.

## L1 · loop-dark-rain-alley (escuro)

- **Refs:** `130c910d…`, `d8e0eb68…`

```
A narrow rainy neon alley at night, ink-outlined illustrated comic style, stairs and balconies with hanging cables, glowing vertical signs in magenta and orchid purple with abstract glyphs (no readable text), wet pavement reflecting the lights, three clear depth layers: foreground cables and plants, midground signs, background glowing street. Mostly purple palette, small pink and cyan accents only in reflections.
```

## L2 · loop-dark-graffiti-street (escuro)

- **Refs:** `aa4483f6…`, `transferir.png`

```
A rainy city street canyon at night, walls covered with large purple and magenta graffiti pieces (abstract lettering, no readable words), vertical neon billboards with abstract glyphs, glossy wet street reflecting the graffiti colors, dark skyscraper at the end of the street. Three clear depth layers. Recolor the whole scene toward violet and magenta; reduce green, yellow and red to tiny accents.
```

## L3 · loop-dark-elevated-train (escuro)

- **Refs:** `37285530…`, `7e75bbc2…`

```
A rainy night street under an elevated train bridge, a lit train crossing on the upper right with magenta windows, tall neon signs with abstract glyphs, wet street with long purple reflections, city skyline far away under a violet storm sky. Color grade strictly violet / orchid / magenta (no teal), three clear depth layers.
```

## L4 · loop-light-zine-city (claro)

- **Refs:** `63214f64…`, `6edc1396…`

```
Zine collage on warm cream newsprint: a high-contrast halftone photocopy of a rainy city street, cut out with torn edges and taped onto the paper, violet #8921a6 duotone layer, hand-drawn arrows and doodles, ink misregistration, paper grain. Elements clearly separated (paper background, collage pieces, doodles) so they can be animated independently. No readable text, no faces.
```

## L5 · loop-light-zine-rooftop (claro)

- **Refs:** `b9adc910…`, `63214f64…`

```
Cut-paper zine poster on cream paper: a rooftop skyline with a cat silhouette and a big moon, photocopy halftone texture, bold grunge blocks in violet and dark purple, torn paper layers and tape, risograph duotone look. Elements separated by layer so they can be animated independently. No readable text, no faces.
```

---

## A11 · violino 3D (objeto flutuante)

- **Onde:** hero (ao lado do título) — flutua e gira levemente no SVG; a sombra é desenhada por mim. Combina com o "estudando: violino" do README.
- **Gerar:** `1024x1024` · **Final:** `~420x420`, fundo removido (vira PNG/WebP com transparência) · WebP ≤ 90 KB
- **Refs:** `transferir.png` (cores e grafite), `2c24a149…` (brilho de neon)
- **Importante:** o fundo precisa ser **uma cor chapada única** (`#0f0526`) para eu recortar o objeto limpo. Sem sombra no chão, sem glow espalhado pelo fundo.

```
A stylized 3D render of a violin floating in mid-air, shown at a three-quarter angle, centered, with generous empty margin on every side (the object fills about 60% of the frame). Glossy lacquered body in deep violet #2f0559 with orchid #8921a6 highlights, strings and fingerboard in black, bridge and pegs in neon magenta #d629d9, a few spray-paint drips and small graffiti scribbles on the body, chunky slightly toy-like proportions, soft studio lighting from the upper right in magenta with a faint cyan rim light on the left edge. Tiny floating particles near the object only. Pure flat solid #0f0526 background, no floor, no cast shadow, no glow spreading across the background, nothing else in the frame. No text, no logos.
```

## A12 · fones 3D (objeto flutuante)

- **Onde:** hero ou rodapé, em par com o violino (mesma luz e escala de materiais).
- **Gerar:** `1024x1024` · **Final:** `~420x420`, fundo removido · WebP ≤ 90 KB
- **Refs:** `transferir.png`, `2c24a149…`
- **Dica:** gere na mesma conversa do A11 e diga "same lighting and style as the previous image" para os dois parecerem do mesmo set.

```
A stylized 3D render of over-ear studio headphones floating in mid-air, shown at a three-quarter angle, centered, with generous empty margin on every side (the object fills about 60% of the frame). Matte-glossy black headband and ear cups with deep violet #2f0559 cushions, thin neon magenta #d629d9 light strips along the headband and a glowing ring on each ear cup, a few spray-paint drips and small graffiti scribbles, chunky slightly toy-like proportions, soft studio lighting from the upper right in magenta with a faint cyan rim light on the left edge. Tiny floating particles near the object only. Pure flat solid #0f0526 background, no floor, no cast shadow, no glow spreading across the background, nothing else in the frame. No text, no logos.
```

## Opcional · mais objetos do mesmo set

Se os dois ficarem bons, repita o prompt trocando só o objeto: `a cassette tape`, `a boombox`, `a metronome` ou `a spray paint can`. Mantenha o resto do texto igual para a luz e o material não mudarem.

---

# Resumo de entrega

| ID | Arquivo final | Gerar | Final | Tema |
|---|---|---|---|---|
| A01 | `hero-dark.webp` | 1536×1024 | 1660×400 | escuro |
| A02 | `hero-light.webp` | 1536×1024 | 1660×400 | claro |
| A03 | `divider-{1..4}.webp` | 1536×1024 | 1660×120 | ambos |
| A04 | `sticker-{projects,stack,certs,activity}.webp` | 1024×1024 | 400×400 | ambos |
| A05 | `project-frame.webp` | 1536×1024 | 820×500 | ambos |
| A06 | `mascot.webp` | 1024×1024 | 512×512 | ambos |
| A07 | `footer-skyline.webp` | 1536×1024 | 1660×300 | escuro |
| A08 | `grain.png` | 1024×1024 | 512×512 | ambos |
| A09 | `neon-ornament.webp` | 1024×1536 | 300×900 | escuro |
| A11 | `violin-3d.webp` (com transparência) | 1024×1024 | ~420×420 | escuro |
| A12 | `headphones-3d.webp` (com transparência) | 1024×1024 | ~420×420 | escuro |
| L1–L3 | `loop-dark-*.gif` | 1536×1024 | 830×467 | escuro |
| L4–L5 | `loop-light-*.gif` | 1536×1024 | 830×467 | claro |

## Depois de gerar

1. Salve os PNGs crus em `assets/src/` com o ID no nome (`A01.png`, `L1.png`…).
2. Me avise. Eu faço crop, grade de cor para a paleta, otimização, e monto os loops e os SVGs com os dados da API do portfólio.
3. Ordem sugerida, para aproveitar cedo: **A01 → A02 → A03 → A04 → A05 → loops**. Com A01–A05 já dá para montar o README novo; o resto é refinamento.
