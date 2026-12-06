---
id: minimalist-3d
display_name: 极简简约 3D 软胶风 (Minimalist 3D Vinyl)
output_folder: style_minimalist
filename_suffix: -minimalist
reference_image: ./ref.png
default_aspect: "1:1"
background: pure_white
---

# Style Pack: Minimalist 3D Vinyl (`minimalist-3d`)

## Style DNA (Text-Only & Single-Ref Fallback Spec)

- **Form language:** Ultra-clean minimalist 3D soft-geometric / chunky matte vinyl toy figurine aesthetic. Simplified rounded-blocky & smooth sculpted forms with crisp, softly beveled edges.
- **Material & surface:** Uniform smooth matte soft-plastic / clay-like vinyl finish. Strip away noisy photorealistic plush fur fibers, 2D black anime outlines, pixel stair-steps, fabric weave noise, and harsh metallic specular glare.
- **Lighting & palette:** Soft diffused studio lighting with gentle ambient occlusion, subtle warm rim shadows, and clean vibrant matte color blocks faithful to the source subject.
- **Background:** Isolated cleanly on a pure solid white background (`#FFFFFF`) with only a faint, soft natural contact shadow beneath the base/feet. No card frame, no rounded border, no floor props.

---

## Prompt Template

### Dual-Reference Mode (`reference_images = [subject_image, ./ref.png]`)

> Single full-body front-facing minimalist 3D matte vinyl-toy figurine of ONLY the {subject_description} from the FIRST reference image{exclusion_clause}. Restyle it into the exact ultra-clean minimalist 3D matte vinyl-toy aesthetic of the SECOND reference image: simplified chunky geometric rounded forms, completely smooth matte plastic/clay surface with zero fuzzy fur texture, zero 2D black outlines, and zero pixel stair-steps, crisp soft beveled edges, preserving {signature_colors_and_details}. {eye_and_expression_clause}. Do NOT copy the orange blocky character, white chef hat, frying pan, or round mouth from the second reference image. Centered single subject with generous margin, soft diffused studio lighting, isolated cleanly on a pure solid white background, no rounded card frame, no text, no watermark.

### Single-Reference / Text-Only Fallback Mode

Replace the "SECOND reference image" phrase with the full **Style DNA** bullets above and omit the "Do NOT copy..." clause.

---

## Subject & Eye Adaptation Rules

1. **Eye & Expression Policy (CRITICAL):**
   - **Expressive animals / mascots (e.g., penguin, chibi creatures):** Keep lively, warm eyes matching the original character — glossy dark round eyes with white catchlights or joyful curved eyes. **NEVER force stiff vertical rectangular slits onto expressive characters.**
   - **Human / humanoid avatars (e.g., Xiaodou):** Use natural horizontally-oriented almond eyes (wider horizontally than tall) with gentle brows, subtle catchlights, and a warm smile adapted cleanly to minimalist 3D chibi proportions.
   - **Natively geometric / minimalist blobs / robots:** Preserve their native eye style (square blocks, pill eyes, LED visor, glasses, or `>_` screen).
2. **Limb Policy:**
   - Complete characters stand neatly front-facing head-to-toe; seated characters (e.g., robot with laptop) keep their natural complete pose; naturally limbless blobs stay limbless.
3. **Glasses & Accessories:**
   - Specify that eyewear rests cleanly flat on the face with **no floating straps, detached loops, or stray pieces protruding behind the silhouette**.
4. **Arbitrary Objects / Non-Character Images:**
   - Simplify complex real-world objects/scenes into a single chunky, smooth matte 3D miniature vinyl-toy prop/diorama centered on pure white background.

---

## Anti-Bleed Negatives

- NEVER include: orange blocky figure, white chef hat, black frying pan, tiny circular "o" mouth (unless the input subject itself has one), or rounded white card drop-shadow border from `ref.png`.

---

## Style-Specific QA Checklist

- [ ] Completely smooth matte vinyl surface (zero leftover plush fur, 2D black outlines, or pixel jaggedness).
- [ ] Eyes match character personality (no stiff vertical bars on human/animal characters).
- [ ] Zero detached/floating 3D artifacts (check behind glasses, hair, and limbs).
- [ ] Zero bleed from `ref.png` (no chef hat, no frying pan, no orange tint).
- [ ] Pure white `#FFFFFF` background with generous margins and no card frame.
