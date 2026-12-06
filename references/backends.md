# Backend Adapter Guide

`image-style-studio` is backend-agnostic. Before running Step 3–5, detect what image generation and upscaling tools exist in your current agent environment and select the highest-priority working adapter below.

---

## Capability Matrix & Priority Order

| Priority | Backend | Dual-Ref (`[subject, style]`) | 2K Upscale | Notes |
| :--- | :--- | :--- | :--- | :--- |
| 1 | **`gflow` MCP** | Yes (`nano2` / `nano-pro`, up to 10 refs) | Yes (`gflow_upscale_image`, `2k`) | 0 Flow credits for images & 2K upscale (uses daily quota) |
| 2 | **`gflow` CLI** | Yes (`gflow image i2i --ref ...`) | Yes (`gflow image upscale`) | Use only when `gflow` MCP tools are not registered |
| 3 | **Other Image MCP / Native Tools** | Check schema | Optional | e.g., Gemini Image, GPT-Image-1, Flux, ComfyUI, Seedream |
| 4 | **Python API Script** | Model-dependent | Optional | Fallback when agent has shell + API key only |

---

## Adapter 1: `gflow` MCP (Preferred When Available)

1. **Preflight (0 credits):** Call `gflow_auth_status` once before generating. If unauthenticated, ask the user to run `gflow auth login --browser chrome`.
2. **Model choice:** Default to `model: "nano2"` (Nano Banana 2.1, `ref_cap: 10`, fast & faithful). Use `nano-pro` only if `nano2` struggles with complex detail.
3. **Project hygiene:** Pass `project_name: "<batch-name>"` on the first call, capture `flow_project_id`, and pass `project: "<flow_project_id>"` on all subsequent calls in the batch.
4. **Sequential execution (CRITICAL):** Do **not** launch concurrent `gflow_generate_image` calls on the same profile — Flow uses a per-profile browser lease and parallel calls fail with `ProfileLockedError`.
5. **Output path safety:** Omit `out_file` (or keep it relative inside `GFLOW_CLI_OUTPUT_DIR`), let `gflow` return the saved local path(s), then copy/convert into the user's target workspace directory.
6. **2K Enhancement:** After restoring an image with `gflow_generate_image`, call:
   `gflow_upscale_image(media_id=<flow_media_id>, project=<flow_project_id>, scale="2k")`
   Then convert the returned 2K file to lossless PNG via `scripts/image_ops.py to-png`.
7. **Timeout & Rate-Limit Rules:**
   - On client timeout, inspect the latest files in `GFLOW_CLI_OUTPUT_DIR/images/<date>/` before retrying.
   - If uploading a >1.5 MB 2K PNG causes slow upload timeouts, pass the crisp 1K restored file as the `reference_images` input instead.
   - If Flow returns `WAF rejection / PUBLIC_ERROR_UNUSUAL_ACTIVITY` (`next_action: "wait"`), **stop calling gflow immediately** and inform the user of the 30–60 minute cooldown.

---

## Adapter 2: `gflow` CLI

When `gflow` MCP is unavailable but `gflow` is on `PATH`:
- Auth probe: `gflow auth status --json`
- Single-ref restoration / completion:
  `gflow image i2i "<prompt>" --ref "<subject_path>" --model nano2 --aspect 1:1 --json`
- Dual-ref restyle:
  `gflow image i2i "<prompt>" --ref "<subject_path>" --ref "<style_ref_path>" --model nano2 --aspect 1:1 --json`
- 2K upscale:
  `gflow image upscale <media_id> --scale 2k --json`

---

## Adapter 3: Other Image MCP / Native Image Tools

Works with Claude Code / Cursor / Codex / Antigravity `image-generator` / Flux / ComfyUI / OpenAI / Gemini MCP servers:

- **If the tool accepts multiple reference images:**
  Pass `[subject_image, style_ref_image]` in that exact order, keep the prompt's `FIRST reference image` / `SECOND reference image` phrasing, and include the style pack's **Anti-Bleed Negatives**.
- **If the tool accepts only 1 reference image (or edit-in-place):**
  Pass `[subject_image]` only, remove references to "SECOND reference image", and inline the full **Style DNA** section from `styles/<style_id>/style.md` directly into the prompt so style consistency is preserved purely via text.
- **If the tool has no 2K upscaler:**
  Generate at the highest native resolution (e.g., `1024x1024` or `2048x2048`), then save losslessly as PNG via `scripts/image_ops.py to-png` (avoid naive bicubic upscaling unless requested).

---

## Adapter 4: Python API Fallback (Gemini / OpenAI)

If no image tool is mounted but the user provides an API key (e.g., `GEMINI_API_KEY` or `OPENAI_API_KEY`):
- **Gemini (`google-genai`):** Send `[PIL.Image.open(subject), PIL.Image.open(style_ref), prompt]` to an image-output Gemini model (`gemini-2.5-flash-image` / `gemini-3-pro-image-preview` or current equivalent) and save the returned image bytes to disk.
- **OpenAI (`openai`):** Call `client.images.edit(model="gpt-image-1", image=[open(subject,"rb"), open(style_ref,"rb")], prompt=prompt, size="1024x1024")` and decode base64 output to disk.
- Always confirm with the user before spending paid API credits.
