# Poetic Photo-to-Paper Microfilm Spec ·「第二个世界」动态生长短片规范

When the user asks to turn a **Second World** poster into a **15–20s poetic microfilm / Reels / Douyin / WeChat Channels video**, preserve the fine-art gallery stillness—never add loud tech-review banners, progress bars, or pop-up badges.

---

## 1. Dual-Frame AI Video Workflow (First-Frame → Last-Frame Method)

For video models supporting **First & Last Frame Control** (Google Flow / Veo, Kling, Seedance, Runway):

1. **Generate `FIRST_FRAME.png` (`3:4` or `9:16` gallery matte)**:
   - Use `scripts/inspect_photo_edge.py --prepare-canvas first_frame.png`: top half is the exact original photograph, bottom half is **100% blank textured `#F6F1E5` ivory paper** (zero ink lines, zero figures, zero text).
2. **Generate `LAST_FRAME.png`**:
   - The finished **Second World** poster (identical top-half photograph, completed hand-drawn ink story + handwritten English note on the lower ivory paper).
3. **Motion Prompt**:
   ```text
   Fixed gallery camera, zero camera zoom or pan. In the upper photograph, subtle natural micro-motion breathes gently (water ripples shimmer softly / cloud contrails drift slightly). Across the center dividing line, fine black fountain-pen ink lines organically flow and draw themselves downward onto the warm ivory paper like living wet ink, gradually forming the minimalist storybook illustration. The tiny black-line figure gently performs their quiet action, and the handwritten black ink caption writes itself smoothly in the negative space. Calm, poetic, restrained hand-crafted animation.
   ```

---

## 2. Deterministic 60fps Code/Canvas Ink-Growth Timeline (16.0s)

When building a deterministic 60fps HTML/Canvas/SVG animation (`seek(t)`):

| Time Window | Upper Photo Half (`0–50%`) | Lower Ivory Paper Half (`50–100%`) | Audio / Foley Design |
| :--- | :--- | :--- | :--- |
| **`0.0 – 3.5s`** | Subtle ambient breathing (`1.000 → 1.015` drift or gentle shader shimmer on highlights) | Pure untouched `#F6F1E5` cotton paper grain | Quiet real-world ambience (`-26 dB`: distant breeze / lake lap / room tone) |
| **`3.5 – 8.5s`** | Carried-over highlight color pools at the 1:1 equator | SVG `stroke-dashoffset` (`pathLength="1"`) draws the crossing lines from `y = 50%` downward with organic pen-speed easing (`power2.inOut`) | Crisp fountain-pen nib scratching softly on cotton paper |
| **`8.5 – 12.5s`** | Steady calm frame | Tiny ink figure strokes appear and perform 1–2 subtle loop cycles (e.g., dip net lifts a glowing gold fleck into the jar) | Single warm felt-piano interval (`D4 → A4`, soft pedal) + tiny glass chime |
| **`12.5 – 16.0s`** | Steady calm frame | Handwritten English note reveals left-to-right via clip/stroke mask, then holds **3.0s pure stillness** | Pen lift click → peaceful silence decay |

---

## 3. Strict Anti-Clutter Rules for Video
- **Zero UI chrome**: No "BEFORE / AFTER" neon labels, no arrows, no emojis, no thick commercial subtitle boxes over the ivory paper.
- **Aspect ratio**: Either native **`3:4` (`1080×1440`)** or **`9:16` (`1080×1920`)** by surrounding the `3:4` poster with a calm museum matte (`#EFE9DA` or `#141413`) with generous gallery margins.
