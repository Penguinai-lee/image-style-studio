---
id: retro-pixel
display_name: 复古可爱像素风 (Retro Cute 2D Pixel Art)
output_folder: style_pixel
filename_suffix: -pixel
reference_image: ./ref.jpg
default_aspect: "1:1"
background: pure_white
---

# Style Pack: Retro Cute 2D Pixel Art (`retro-pixel`)

## Style DNA (Text-Only & Single-Ref Fallback Spec)

- **Form language:** Chunky retro cute 2D pixel art sprite on a crisp low-resolution `32x32` to `48x48` virtual pixel grid scaled cleanly with sharp nearest-neighbor square pixels.
- **Outlines:** Bold, uniform 1-pixel thick solid black (`#000000`) stepped outer pixel outline around the entire subject silhouette.
- **Shading & palette:** Clean flat 2-tone cell-shaded pixel color blocks (base tone + 1 subtle shadow tone). Strictly zero smooth gradients, zero anti-aliasing blur, zero JPEG haloing, and zero 3D shading or specular highlights.
- **Proportions & face:** Adorable chunky chibi pixel proportions, crisp square/rectangular black pixel eyes (e.g., `2x2` blocks) or clean pixel glasses/visor faithful to the subject, simple 1–3 pixel blush/mouth details.
- **Background:** Flat solid pure white background (`#FFFFFF`) with zero ground shadow, zero desktop/monitor props, and zero border.

---

## Prompt Template

### Dual-Reference Mode (`reference_images = [subject_image, ./ref.jpg]`)

> Single full-body front-facing retro cute 2D pixel art sprite of ONLY the {subject_description} from the FIRST reference image{exclusion_clause}. Restyle it into the exact chunky cute 2D pixel art style of the SECOND reference image: crisp low-resolution 32x32 to 48x48 virtual pixel grid with sharp nearest-neighbor square pixels, bold 1-pixel thick solid black stepped pixel outlines around the entire subject, clean flat 2-tone pixel color blocks with zero blur and zero 3D shading, cute chunky chibi proportions, preserving {signature_colors_and_details}. Do NOT copy the pink tabby cat, computer monitor, desk, or purple gradient background from the second reference image. Centered single sprite with generous margin on a flat solid pure white background, no border, no text, no watermark.

### Single-Reference / Text-Only Fallback Mode

Replace the "SECOND reference image" phrase with the full **Style DNA** bullets above and omit the "Do NOT copy..." clause.

---

## Subject Adaptation Rules

1. **Human / Complex Characters:** Compress hair, outfits, and accessories into clean iconic chunky chibi pixel clusters so the pixel grid stays uniform with simpler characters in the same batch.
2. **Naturally Limbless Blobs:** Keep exact limbless silhouette with a flat crisp black pixel baseline.
3. **Already-Pixelated Blurry Inputs:** Rebuild cleanly from scratch onto a sharp uniform pixel grid with zero blurry anti-aliased fringes.
4. **Arbitrary Objects / Non-Character Images:** Convert the central subject into a crisp retro RPG/indie-game item icon sprite with bold 1-pixel black outline on flat pure white background.

---

## Anti-Bleed Negatives

- NEVER include: pink/peach tabby cat, whiskers, pink nose, dark computer monitor on the left, desk/keyboard at the bottom, or purple-lavender gradient background from `ref.jpg`.

---

## Style-Specific QA Checklist

- [ ] Uniform chunky pixel size across the entire sprite (no mixed high-res + low-res elements).
- [ ] Crisp 1-pixel solid black stepped outer outline with zero blurry anti-aliasing or 3D shading.
- [ ] Zero bleed from `ref.jpg` (no cat, no monitor, no purple gradient).
- [ ] Flat solid `#FFFFFF` background with clean margins on all 4 sides (if flush with canvas edge, run `scripts/image_ops.py pad-margin <file> --ratio 0.14 --nearest`).
