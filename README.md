# The Second World (`second-world-aesthetic`) ·「第二个世界」摄影二创 Agent Skill

> **"Let photography be the starting point of imagination, and let minimalist ink drawing grow naturally out of reality—so viewers discover another world was hiding inside the photo all along."**
> **「让摄影成为想象力的起点，让手绘成为现实世界自然延伸的一部分。」**

An open-source AI Agent Skill (compatible with **Claude Code**, **Codex**, **Google Antigravity**, **Cursor**, **Trae**, and `npx skills`) that turns everyday smartphone photographs into museum-grade **`3:4` fine-art editorial "The Second World" (第二个世界) posters** and **15–20s poetic photo-to-paper animations**.

![The Second World Before & After Showcase](skills/second-world-aesthetic/examples/assets/showcase_board.png)

---

## Quick Install / 一行命令安装

### Using `skills` CLI (Claude Code / Codex / Antigravity / Cursor / Windsurf)

```bash
npx skills add Xiao0216/second-world-skill
```

### Manual Workspace or Global Install

```bash
# Project-scoped (.agents/skills/)
mkdir -p .agents/skills && git clone https://github.com/Xiao0216/second-world-skill.git /tmp/sw-skill \
  && cp -r /tmp/sw-skill/skills/second-world-aesthetic .agents/skills/

# Global (~/.agents/skills/ or ~/.claude/skills/)
mkdir -p ~/.agents/skills && cp -r /tmp/sw-skill/skills/second-world-aesthetic ~/.agents/skills/
```

---

## Visual Gallery · 真机实测对照

| Everyday Input Photo (`3:2`) | The Second World `3:4` Poster (`1:1` Split) | Continuity & Story |
| :---: | :---: | :--- |
| ![Lake Input](skills/second-world-aesthetic/examples/assets/case1_lake_input.jpg) | ![Lake Second World](skills/second-world-aesthetic/examples/assets/case1_lake_second_world.jpg) | **Golden-Hour Lake → Scooping Sunlight**<br>Water ripples & `5:40 p.m.` gold reflections flow seamlessly onto `#F6F1E5` ivory paper as thin pen waves; two tiny figures scoop glowing light flecks into a jar. |
| ![Sky Input](skills/second-world-aesthetic/examples/assets/case2_sky_input.jpg) | ![Sky Second World](skills/second-world-aesthetic/examples/assets/case2_sky_second_world.jpg) | **Jet Contrails → Spinning Cloud Wool**<br>White vapor contrails cross the 1:1 horizon at their exact angle and taper into fine ink threads wound into a yarn ball by a tiny figure on a wooden stool. |

---

## What's Inside / 仓库结构

```text
second-world-skill/
├── README.md
├── LICENSE
└── skills/
    └── second-world-aesthetic/
        ├── SKILL.md                                # Progressive-disclosure agent workflow + 6-point audit
        ├── scripts/
        │   └── inspect_photo_edge.py               # 1:1 equator edge-energy analyzer + 3:4 base canvas builder
        ├── references/
        │   ├── prompt-canonical-zh-en.md           # Full Chinese & English master prompts + strict redlines
        │   ├── structural-archetypes.md            # 12 proven photo-to-paper structural transformation archetypes
        │   └── motion-microfilm-spec.md            # 15–20s ink-growth microfilm (First/Last Frame + 60fps Canvas)
        └── examples/
            ├── showcase-cases.md                   # Annotated continuity walkthroughs
            └── assets/                             # Real tested input photos & 3:4 Second World posters
```

---

## Core Design Principles · 五步美学铁律

1. **Strict `3:4` Vertical Poster with `1:1` Split**: Upper `50%` (`3:2`) faithfully preserves the unedited photograph's light, perspective, and colors; lower `50%` (`3:2`) is warm textured cotton ivory paper (`#F6F1E5`) with **≥ 65% calm whitespace**.
2. **Zero-Seam Cross-Boundary Continuity (Top Priority)**: One signature photographic structure (ripples, contrails, crosswalk stripes, shadows, branches, steam) crosses the `1:1` equator at the **exact X-coordinate, angle, and perspective**, smoothly metamorphosing into minimalist black fountain-pen lines while optionally carrying over one soul color.
3. **Zero Tacky AI Clichés**: Strictly forbids torn-paper borders, curled 3D photo corners, Polaroid drop shadows, commercial poster typography, or duplicating trees/buildings in the lower half.
4. **0–3 Miniature Storybook Figures**: Independent picture-book sensibility (Sempé / Christoph Niemann)—tiny scale contrast, actively interacting with the extended element.
5. **One Understated Handwritten English Note**: A quiet travel-sketchbook observation tucked naturally into the whitespace.

---

## Helper CLI: `inspect_photo_edge.py`

Detect exact `1:1` crossing hotzones, carried-over boundary HEX colors, and pre-build a pixel-exact `3:4` half-photo / half-ivory base canvas:

```bash
python3 skills/second-world-aesthetic/scripts/inspect_photo_edge.py \
  --input my_photo.jpg \
  --crop-bottom 0.08 \
  --prepare-canvas base_3x4.png \
  --json
```

---

## License

MIT © HushAI
