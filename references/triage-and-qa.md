# Visual Triage, Enhancement, Completion & QA Rubric

Use this reference during Steps 2, 3, 4, and 6 of `SKILL.md` so any model makes consistent, reliable visual decisions.

---

## 1. Input Triage Matrix (Step 2)

For each input image, record a brief structured note before generating:

| Field | Options | Rule |
| :--- | :--- | :--- |
| `quality` | `clean` / `needs_enhance` | Mark `needs_enhance` if `<800px`, visibly blurry, JPEG-haloed, noisy, or user explicitly requested enhancement. |
| `subject_type` | `character` / `object_or_scene` | `character` = mascot, avatar, person, creature; `object_or_scene` = icon, product, food, pet photo, landscape. |
| `completeness` | `complete` / `naturally_limbless` / `cropped_needs_completion` | Only `character` items visibly sliced mid-chest/hips/bust need completion. Do NOT invent limbs for blobs, geometric mascots, or `object_or_scene`. |
| `framing` | `clean_single` / `turnaround_sheet` / `cluttered_bg` | Note multi-view sheets (extract 1 front view) and partial neighboring figures/UI/clutter (explicitly exclude). |
| `signature_traits` | Free text | Exact colors, headwear/glasses/props, hair silhouette, facial expression, and eye shape (round / almond / smiling / LED / pixel). |

---

## 2. High-Definition Restoration Prompt Template (Step 3)

Use when `quality == needs_enhance` (pass `[subject_image]` only):

> Ultra-sharp, high-definition crystal-clear restoration of the EXACT {subject_brief} from the reference image, keeping the exact same silhouette, proportions, pose, colors, and original charm while completely removing all blur, low-resolution fuzziness, and JPEG compression artifacts. {crisp_detail_notes}. Centered full subject with generous margin on a spotless solid pure white background, no artifacts, no text, no watermark.

After generation:
1. Upscale to `2k` if the backend supports zero-cost/approved upscaling.
2. Convert to lossless PNG via `python ./scripts/image_ops.py to-png <in> <out.png>`.

---

## 3. Full-Body Character Completion Prompt Template (Step 4)

Use ONLY when `completeness == cropped_needs_completion` (pass `[subject_image]` only):

> Complete full-body standing portrait of the exact {character_brief} from the reference image. Keep the head, face, expression, upper body, and existing outfit/props 100% identical to the reference image. Naturally extend and complete the missing lower body and limbs in the exact same original art style, material texture, color palette, and soft studio lighting: {natural_lower_body_description}. Full character centered from head to toe with generous margin, isolated on a clean solid pure white background, no circular crop border, no floor clutter, no text, no watermark.

Always inspect the completed image before using it as the reference for style generation.

---

## 4. Universal QA Rubric (Step 6)

Inspect every generated output (use a read-only subagent for batches >=4 images when available). Score each item `PASS` or `NEEDS_REGEN`:

1. **Identity Fidelity:** Signature silhouette, palette, headwear/glasses/emblems, and facial mood match the input subject.
2. **Style Consistency:** Surface material, line weight / bevels / pixel density, and lighting match the active style pack and sibling outputs in the same folder.
3. **Zero Reference Bleed:** None of the style reference image's own character, props, or background leaked into the output.
4. **Completeness & Framing:** Full subject visible head-to-toe (or complete limbless silhouette), single front-facing figure (never a multi-view turnaround), centered with balanced white margins.
5. **Clean Background & Geometry:** Pure `#FFFFFF` background (soft natural contact shadow allowed for 3D styles; flat pure white for 2D/pixel styles), no card frames/borders, no detached floating artifacts (e.g., stray glasses loops or extra limbs).
6. **Expression / Eye Check:** Eyes look natural and faithful to the character's personality (never stiff mismatched vertical slits on expressive characters).

### Remediation Protocol
- **Minor margin / tiny edge speck on pure white bg:** Fix deterministically with `scripts/image_ops.py pad-margin` (for pixel sprites) or clean isolated background specks instead of burning extra generations.
- **Style drift, bleed, or stiff expression:** Regenerate (max 2 retries per item). On eye/expression fixes, generate `count=2` when supported and pick the strongest candidate.
- **Unresolved after 2 retries:** Keep the best candidate and explicitly flag the nuance to the user.
