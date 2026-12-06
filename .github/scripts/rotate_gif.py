import re

DARK_GIFS = ["loop-dark-rain-alley.gif", "loop-dark-graffiti-street.gif", "loop-dark-elevated-train.gif"]
LIGHT_GIFS = ["loop-light-zine-city.gif", "loop-light-zine-rooftop.gif"]

with open("README.md", "r", encoding="utf-8") as f:
    content = f.read()

match = re.search(
    r"<!-- ROTATING_GIF_START -->.*?<img src=\"assets/([^\s\"]+\.gif)", content, re.DOTALL
)
current_dark = match.group(1) if match else DARK_GIFS[0]

dark_idx = DARK_GIFS.index(current_dark) if current_dark in DARK_GIFS else 0
next_dark_idx = (dark_idx + 1) % len(DARK_GIFS)
next_light_idx = next_dark_idx % len(LIGHT_GIFS)

new_dark = DARK_GIFS[next_dark_idx]
new_light = LIGHT_GIFS[next_light_idx]

new_section = f"""<!-- ROTATING_GIF_START -->
<picture>
  <source media="(prefers-color-scheme: light)" srcset="assets/{new_light}">
  <img src="assets/{new_dark}" alt="vibe" width="70%"/>
</picture>
<!-- ROTATING_GIF_END -->"""

content = re.sub(
    r"<!-- ROTATING_GIF_START -->.*?<!-- ROTATING_GIF_END -->",
    new_section,
    content,
    flags=re.DOTALL,
)

with open("README.md", "w", encoding="utf-8") as f:
    f.write(content)

print(f"Rotated → dark: {new_dark}  |  light: {new_light}")
