# AGENTS.md — perfil GitHub (wallacemt)

README de perfil dinâmico. Páginas estáticas + Actions que regeneram partes dele. Sem build, sem dependências (Python stdlib).

## Estrutura
- `README.md` — HTML puro (GitHub remove JS e `style=`). Blocos entre marcadores `<!-- X_START -->`/`<!-- X_END -->` são reescritos por scripts: **não edite à mão** `PROJECTS`, `STACK`, `CERTS`, `ROTATING_GIF`, `YOUTUBE`.
- `assets/` — imagens finais (`.webp`, `.gif`, `.svg`). `card-*.svg`, `music-card.svg` e `hero-*.svg` são gerados/compostos (SVG com imagem embutida em base64, pois SVG em `<img>` não carrega recurso externo).
- `.github/scripts/`
  - `profile_cards.py` — API do portfólio (`api.wallacedev.com.br`) → cards de projeto, stack, certs/badges.
  - `music_card.py` — ListenBrainz (`wallacedev`) + capa via oEmbed do Spotify → `assets/music-card.svg` (vinil animado).
  - `youtube_card.py` — feed RSS do canal @wallacedevv (sem API key) → `assets/youtube-card.svg` + bloco `YOUTUBE`.
  - `activity_card.py` — GraphQL do GitHub (precisa `GITHUB_TOKEN`) → `assets/activity.svg` (stats + heatmap); roda no workflow `3d-contrib`.
  - `build_motion.py` — compõe `hero-*.svg` (chuva + digitação) `about.svg` (texto do "sobre" fica em `rows`) e `neon.svg` (pisca) a partir de `assets/src/hero-*.webp` e `assets/neon-ornament.webp`. Rode à mão ao mudar texto/arte da capa.
  - `rotate_gif.py` — alterna os loops escuros/claros no marcador `ROTATING_GIF`.
- `.github/workflows/` — `profile-cards` (6h), `music-card` (30 min), `youtube-card` (6h), `rotate-gifs` (diário). Todos no grupo `concurrency: profile-commit` e commitam com `git-auto-commit-action` só se houve mudança.
- `docs/ASSET-PROMPTS.md` — prompts do GPT que geraram as ilustrações (IDs A01–A10, L1–L5).

## Comandos (rodar na raiz)
```
python3 .github/scripts/profile_cards.py
python3 .github/scripts/music_card.py assets/music-card.svg wallacedev
python3 .github/scripts/rotate_gif.py
```
Os scripts, se a API falhar, mantêm o arquivo anterior e saem com 0.

## Convenções e armadilhas
- Paleta: `#0f0526 #2f0559 #8921a6 #d629d9`; acentos ciano/rosa ≤10%. Estética underground street.
- Largura útil do README ≈ 830 px; tabelas sempre têm borda no GitHub; imagens passam pelo Camo (cache de minutos).
- Animação = só CSS/SMIL dentro de SVG (sem JS); sempre inclua `prefers-reduced-motion`.
- Texto no card/relativo ("há 2h") gera commit a cada rodada: use data absoluta.
- `/status` da API expõe versão de banco/Node — não exiba no README.
- GIFs: reotimizar com ffmpeg (10 fps, 640 px, paleta 64, sem dither) mantém 4 s de loop; WebP animado ficou maior que GIF nesses loops.
- Workflows agendados são desativados após 60 dias sem atividade no repositório; o cron do GitHub pode atrasar.
- Não adicione `Co-Authored-By` de IA nos commits.
