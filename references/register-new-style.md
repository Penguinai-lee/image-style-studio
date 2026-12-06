# Registering a New Style Pack

Adding a new style requires **zero edits to `SKILL.md`**. Every subdirectory inside `./styles/` (except `_template`) is automatically discovered as a style pack.

---

## Option A: Conversational Registration (Agent-Assisted)

When the user provides a new style reference image (and optionally a style name/description) and asks to add it to this skill:

1. **Confirm Metadata:**
   - `id`: lowercase kebab-case slug (e.g., `plush-toy`, `clay-chibi`, `watercolor-storybook`, `flat-vector`).
   - `display_name`: human-readable name (e.g., `毛绒玩偶风 / Soft Plush Toy`).
   - `output_folder`: default `style_<short_name>` (e.g., `style_plush`).
   - `filename_suffix`: default `-<short_name>` (e.g., `-plush`).
2. **Save the Reference Asset Inside the Skill:**
   - Create `./styles/<id>/`.
   - Copy the user's reference image to `./styles/<id>/ref.<ext>` (`png` or `jpg`). Never leave links pointing outside the skill folder.
3. **Visually Analyze the Reference Image:**
   Inspect `./styles/<id>/ref.<ext>` and extract:
   - **Form language:** silhouette simplification, proportions, edge style (beveled, hand-drawn, pixel-stepped, fuzzy, etc.).
   - **Material & shading:** surface texture, lighting model, color saturation, line weight.
   - **Background convention:** default isolated on pure solid white `#FFFFFF` (unless the user explicitly wants a styled background).
   - **Anti-Bleed List (CRITICAL):** explicitly list every subject, prop, color, and background element visible in `ref.<ext>` that must **NOT** be copied onto target inputs.
   - **Eye & Expression Policy:** specify how expressive/human/animal characters should adapt so they never look stiff or off-model.
4. **Write `./styles/<id>/style.md`:**
   - Follow `./styles/_template/style.md` exactly.
   - Include both a **Dual-Reference Prompt Template** and a self-contained **Style DNA** block (so single-ref / text-fallback models can also reproduce the style).
5. **Verify Discovery:**
   ```bash
   python ./scripts/image_ops.py list-styles ./styles
   ```
   Confirm the new style appears cleanly in the JSON/table output.
6. **Optional Calibration Test:** Offer to run 1 test image through the new style pack to verify zero reference bleed before batch use.

---

## Option B: Manual Registration

1. Copy `./styles/_template/` to `./styles/<new-style-id>/`.
2. Drop your reference image into `./styles/<new-style-id>/ref.png` (or `ref.jpg`).
3. Edit `./styles/<new-style-id>/style.md` with the style's metadata, Style DNA, prompt template, and anti-bleed negatives.
4. Run `python ./scripts/image_ops.py list-styles ./styles` to confirm it is registered.
