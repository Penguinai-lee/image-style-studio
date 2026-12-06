---
id: your-style-id
display_name: 风格中文名 (English Style Name)
output_folder: style_your_style
filename_suffix: -your-style
reference_image: ./ref.png
default_aspect: "1:1"
background: pure_white
---

# Style Pack: Your Style Name (`your-style-id`)

> Copy this `_template/` folder to `../<your-style-id>/`, place your style reference image at `./ref.png` (or `./ref.jpg`), and fill in the sections below. No changes to `SKILL.md` are required.

## Style DNA (Text-Only & Single-Ref Fallback Spec)

- **Form language:** Describe silhouette simplification, proportions, and edge treatment.
- **Material & surface:** Describe texture, line weight, or rendering medium (e.g., watercolor paper, soft plush fleece, polymer clay, flat vector).
- **Lighting & palette:** Describe lighting mood, shading style, and color saturation.
- **Background:** Default pure solid white (`#FFFFFF`) unless a specific backdrop is desired.

---

## Prompt Template

### Dual-Reference Mode (`reference_images = [subject_image, ./ref.png]`)

> Single full-body front-facing {style_noun} of ONLY the {subject_description} from the FIRST reference image{exclusion_clause}. Restyle it into the exact {style_summary} aesthetic of the SECOND reference image: {key_style_traits}, preserving {signature_colors_and_details}. Do NOT copy {ref_image_subjects_props_and_bg} from the second reference image. Centered single subject with generous margin, isolated cleanly on a pure solid white background, no border, no text, no watermark.

---

## Subject Adaptation Rules

- **Eye & Expression Policy:** Describe how expressive faces/eyes should adapt in this style.
- **Limb / Non-Character Policy:** Describe how characters vs arbitrary objects should be framed.

---

## Anti-Bleed Negatives

- NEVER include: list every object, character, color tint, prop, or background visible in `ref.png` that must not bleed into generated outputs.

---

## Style-Specific QA Checklist

- [ ] Matches target medium/material consistently.
- [ ] Zero bleed from `ref.png`.
- [ ] Clean framing, margins, and background.
