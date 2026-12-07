---
name: second-world-aesthetic
description: >-
  Create museum-grade "The Second World" (第二个世界) 3:4 fine-art editorial
  photography re-creation posters and poetic 15–20s photo-to-paper ink-growth
  animations: upper 50% (3:2) faithfully preserves the original photograph, while
  one signature visual structure crosses the 1:1 equator seamlessly onto warm
  textured ivory paper (#F6F1E5) as minimalist black-ink linework with subtle
  carried-over color, 0–3 tiny picture-book figures interacting physically with
  the extended structure, generous whitespace, and one understated handwritten
  English note. Use whenever the user asks for "第二个世界", "The Second World",
  creative photo-to-illustration extension, rescuing everyday phone photos into
  editorial posters, or poetic photo-to-sketch video transitions.
---

# The Second World (第二个世界) · Editorial Photo-to-Paper Skill

> **Core Credo**: *Restraint over spectacle. Whitespace over clutter. Structural continuity across the boundary outranks every decorative idea.*
> Let photography be the starting point of imagination, and let minimalist ink drawing grow naturally out of reality—so viewers think: *"There was another world hiding inside this photo all along."*

---

## Workflow

Follow these 6 steps in order whenever creating a **Second World** poster or animation from a user's photograph (or generating a fresh original photo + Second World pair):

### Step 1 — Inspect the Photograph & Prepare the 1:1 Equator
1. Visually read the input photograph (using `read_file` / vision) AND run [inspect_photo_edge.py](./scripts/inspect_photo_edge.py) on the image:
   ```bash
   python3 <skill_dir>/scripts/inspect_photo_edge.py --input /path/to/photo.jpg --json
   ```
2. Check the geometry math: a vertical **3:4** poster split **1:1** top-and-bottom gives an upper **3:2** photo frame (`50%` height) and a lower **3:2** ivory paper frame (`50%` height).
3. Ensure the chosen visual structure **physically touches the bottom edge (`y = 100%`) of the upper 3:2 crop**. If dead foreground blocks the structure from reaching the boundary, pass `--crop-bottom <0.0–0.35>` and `--prepare-canvas /path/to/canvas_3x4.png` so the structure meets the exact 1:1 equator cleanly.

### Step 2 — Identify ONE Signature Structure to Extend
Pick **one** dominant visual structure that naturally wants to keep moving past the bottom frame edge (consult [structural-archetypes.md](./references/structural-archetypes.md) for inspiration—never copy blindly):
- Lines & perspective: crosswalk stripes, road markings, rails, stair edges, power lines, tree branches, shadows.
- Fluid & light textures: golden sunset ripples, sea foam, rain streaks, jet contrails, coffee steam, waterfall mist.
- Ask: *"If this real structure entered paper space and gained a new tactile physical property (fabric, yarn, liquid gold, musical staff, wet paint), what quiet, surprising story would unfold?"*

### Step 3 — Enforce Zero-Seam Continuity Across the 1:1 Boundary (Highest Priority)
- **Single spatial object**: The crossing element must preserve **exact X-position, angle, perspective, width, and rhythm** across the 1:1 line. Never duplicate a second tree, house, or boat in the lower half.
- **Material metamorphosis**: Across the equator, photographic realism gradually dissolves into **minimalist hand-drawn black fountain-pen linework** on warm textured ivory paper (`#F6F1E5`), keeping **at least 65% calm negative space**.
- **Soul color carry-over**: Optionally allow **one meaningful original color** (e.g., flecks of `5:40 p.m.` golden reflection on water, a single autumn leaf's vermilion, faint blue sky vapor) to linger briefly on the ivory paper before becoming pure black ink.

### Step 4 — Add 0–3 Tiny Storybook Figures (Scale Contrast)
- Style: Independent picture-book ink illustration (Sempé / Christoph Niemann sensibility)—loose, natural hand-drawn black lines, diminutive scale relative to the photographic structure.
- Every figure must **actively perform a physical action** on the extended element (scooping sunlight flecks with a dip net into a jar, ironing a wrinkled crosswalk ribbon, winding a jet contrail into a ball of wool).
- **Zero passive bystanders.** Avoid overused props (ladders, ropes, giant scissors) unless uniquely earned by the photo. If the visual metaphor stands stronger alone, use **0 figures**.

### Step 5 — Write One Understated Handwritten English Note
- Compose **one short, natural, observational line** in slightly irregular black handwritten pen script—like a private travel sketchbook note, dry wit, or gentle fairy-tale observation (e.g., *"Saving a jar of 5:40 p.m. sunlight for rainy days."* / *"The 4:15 flight always leaves the softest wool."*).
- Place it organically in the ivory negative space balancing the visual weight. Never write motivational clichés, philosophical slogans, or commercial titles.

### Step 6 — Mandatory 6-Point Self-Audit Before Delivery
Read the generated poster visually and verify every check passes (if any fails, regenerate/edit before showing as final):
1. Do the photo and ink world share **one continuous spatial structure** across the 1:1 line?
2. Is there **zero offset, kink, perspective break, or duplicated object** at the boundary?
3. Could this idea **only** belong to *this* specific photograph (not a generic template)?
4. Are the tiny figures **physically interacting** with the extended element?
5. Is the lower ivory paper **clean and airy (≥65% whitespace)**—zero torn-paper edges, curled corners, 3D drop shadows, or commercial badges?
6. If the handwritten English line were erased, would the visual story **still read instantly**?

---

## Reference Library (Load On Demand)

- **[references/prompt-canonical-zh-en.md](./references/prompt-canonical-zh-en.md)** — Canonical Chinese & English master prompts ready to pass to `image-generator` / Nano Banana / GPT-Image / Midjourney / Flux, plus strict negative-prompt redlines.
- **[references/structural-archetypes.md](./references/structural-archetypes.md)** — 12 high-taste photo-to-paper transformation archetypes & anti-cliché rules for rescuing everyday phone snapshots.
- **[references/motion-microfilm-spec.md](./references/motion-microfilm-spec.md)** — How to extend a 3:4 Second World poster into a poetic 15–20s ink-growth microfilm (First-Frame / Last-Frame video generation + 60fps Canvas/SVG stroke reveal + tactile pen-on-cotton-paper foley).
- **[examples/showcase-cases.md](./examples/showcase-cases.md)** — Real tested input-photo → 3:4 Second World poster case studies with continuity breakdowns.
