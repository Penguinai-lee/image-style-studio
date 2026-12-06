---
name: image-style-studio
description: >-
  Enhance any input image (upscale/denoise to lossless PNG), optionally complete
  cropped character bodies, and restyle single images or full avatar batches into
  cohesive visual styles using pluggable style packs. Works across any AI agent
  and image-generation backend (gflow MCP/CLI, native image tools, or APIs).
  Use when the user asks to enhance image quality, complete missing character
  limbs, unify avatars or arbitrary images into consistent styles (such as
  minimalist 3D or retro pixel art), or register a new custom style pack.
---

# Image Style Studio

A portable, backend-agnostic workflow for **image quality enhancement (to lossless PNG)**, **optional full-body completion**, and **multi-style unification** powered by pluggable style packs in `./styles/`.

> **Extensibility rule:** Never hardcode style lists in this file. Always discover available styles dynamically by scanning `./styles/*/` (ignoring `_template`).

---

## Quick Mode Router

| User Intent | Path |
| :--- | :--- |
| Enhance & restyle one or more images into existing styles | Run **Core Workflow (Steps 1–6)** below |
| Add / register a new style from a reference image or description | Read [references/register-new-style.md](./references/register-new-style.md) |
| Uncertain which image-generation tool/API to call in current environment | Read [references/backends.md](./references/backends.md) |

---

## Core Workflow

### Step 1: Discover Available Styles & Backend

1. **Discover styles dynamically** (scan `./styles/*/` excluding `_template`):
   ```bash
   python ./scripts/image_ops.py list-styles ./styles
   ```
   (If Python is unavailable, list subdirectories of `./styles/` and read each `style.md`.)
   - If the user did not specify which styles they want, apply **all** discovered styles (or confirm if >4 styles exist).
   - Read the selected `styles/<style_id>/style.md` files and note each pack's relative `ref.*` image path.
2. **Detect the image backend** using [references/backends.md](./references/backends.md) (e.g., `gflow` MCP/CLI, native image-gen tool, or API). Check whether the backend supports **2 reference images** (`[subject, style_ref]`) or **1 reference image** (`[subject]` + text Style DNA fallback).

### Step 2: Inspect & Triage Every Input Image

Run the metadata inspector first:
```bash
python ./scripts/image_ops.py inspect <input_file_or_dir>
```
Then visually inspect each input image (for batches of >=4 images, delegate inspection to a read-only subagent if your agent supports subagents to keep main context lean) and classify 4 attributes per [references/triage-and-qa.md](./references/triage-and-qa.md):

1. **Quality (`clean` | `needs_enhance`)**: Flag `needs_enhance` if low-res (<800px), blurry, JPEG-artifacted, or explicitly requested by the user.
2. **Subject Type (`character` | `object_or_scene`)**:
   - `character`: Apply limb-completeness & facial-expression checks.
   - `object_or_scene`: Skip limb completion; focus on crisp subject isolation and style transfer.
3. **Completeness (`complete` | `naturally_limbless` | `cropped_needs_completion`)**:
   - Only mark `cropped_needs_completion` for characters visibly cut off mid-torso/hips/bust that should stand as full figures. Leave naturally limbless mascots/blobs as-is.
4. **Framing Hygiene (`clean_single` | `turnaround_sheet` | `cluttered_bg`)**:
   - If turnaround/multi-view sheet: instruct the model to draw **one single centered front-facing character**.
   - If cluttered background or neighboring figures exist: explicitly exclude them and isolate only the primary central subject.

### Step 3: Enhance Quality & Save Lossless PNG (When Needed)

For any image marked `needs_enhance` (or when the user asks to improve quality / convert to PNG):
1. Generate a faithful, artifact-free high-definition restoration using the restoration template in [references/triage-and-qa.md](./references/triage-and-qa.md).
2. If the backend supports 2K upscaling (e.g., `gflow_upscale_image` with `scale="2k"`), run it on the restored media ID.
3. Convert and save as lossless PNG next to the source (e.g., `<stem>.png`) or in an `enhanced/` directory:
   ```bash
   python ./scripts/image_ops.py to-png <generated_file> <target.png>
   ```
4. **Upload-size tip**: If the 2K PNG is large (>1.5 MB) and your backend times out uploading large references, pass the crisp 1K restored image as the reference input for Step 5 while keeping the 2K PNG as the archived master.

### Step 4: Complete Missing Character Body (Only If `cropped_needs_completion`)

For characters marked `cropped_needs_completion`:
1. Generate a full-body standing completion in the **original art style** using the completion prompt template in [references/triage-and-qa.md](./references/triage-and-qa.md).
2. Visually verify the completed image (head/face/upper body 1:1 faithful, proportional natural limbs, clean white background).
3. Save into `<output_root>/completed/<id>-full.png` (or `.jpg`) and use **this completed image** as the subject reference in Step 5.

### Step 5: Generate Target Style Variants

For each input item and each selected `styles/<style_id>/`:
1. Load `styles/<style_id>/style.md` and locate `styles/<style_id>/ref.*`.
2. Build the prompt by filling the style pack's **Prompt Template** with:
   - Accurate subject description from Step 2 triage (colors, signature props, pose, limb status)
   - Subject-specific **Eye / Expression Policy** from the style pack (never override expressive character eyes with stiff mismatched shapes)
   - Framing/clutter exclusion rules (e.g., single front-facing figure, exclude neighboring objects)
   - The style pack's **Anti-Bleed Negatives** verbatim (critical when passing `ref.*` as reference image #2)
3. Invoke the selected backend:
   - **Dual-ref backend**: `reference_images = [subject_image, style_ref_image]`
   - **Single-ref / text-fallback backend**: `reference_images = [subject_image]` + include the full **Style DNA** block from `style.md` in the prompt.
   - **Sequential rule**: On browser-leased backends like `gflow`, run calls **one at a time** and reuse a single project ID.
4. Save into `<output_root>/<output_folder>/<numbered_id><filename_suffix>.jpg` (or `.png` if requested). Avoid filename collisions when appending new items to an existing set (use sequential prefixes `00-`, `01-`, ...).

### Step 6: Visual QA, Post-Processing & Overview Delivery

1. Verify every generated output against both the Universal QA Rubric ([references/triage-and-qa.md](./references/triage-and-qa.md)) and the style pack's **QA Checklist**:
   - Regenerate up to 2 times if any item fails (`count: 2` is helpful on tricky eye/expression fixes so you can pick the best candidate).
   - If a pixel-art output sits flush against canvas edges (0px padding), normalize margins without blurring pixels:
     ```bash
     python ./scripts/image_ops.py pad-margin <image> --ratio 0.14 --nearest
     ```
   - Optional: if the user asks for transparent PNG cutouts from pure-white backgrounds:
     ```bash
     python ./scripts/image_ops.py remove-white-bg <input> <output.png>
     ```
2. Build or refresh visual contact-sheet preview grids for each output style folder:
   ```bash
   python ./scripts/image_ops.py make-grid <style_output_dir> <preview_grid.jpg> --cols 4
   ```
3. Report all output paths cleanly (enhanced PNGs, completed bodies if any, styled outputs, and preview grids).
