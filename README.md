# Image Style Studio (Agent Skill)

A portable, cross-agent, backend-agnostic **Agent Skill** that enhances input images (upscale/denoise to lossless PNG), optionally completes cropped character bodies, and restyles single images or full avatar sets into cohesive visual styles via pluggable **Style Packs**.

Works with **Antigravity**, **Claude Code**, **Cursor**, **Codex**, **Gemini CLI**, and any agent that supports the open `SKILL.md` format.

---

## Features

- **Image Quality Enhancement → Lossless PNG**: Detects low-res/blurry/JPEG-artifacted inputs, restores sharp detail (with 2K upscaling where supported), and saves lossless `.png`.
- **Smart Subject Triage & Optional Body Completion**: Distinguishes complete figures, naturally limbless blobs, cropped busts/half-bodies needing full-body completion, multi-view turnaround sheets, and arbitrary non-character images (objects, icons, scenes).
- **Zero-Edit Style Extensibility**: Every subdirectory in `styles/` (except `_template/`) is discovered dynamically. Add a new style manually or conversationally ("add a new style from this reference image") without editing `SKILL.md`.
- **Multi-Backend Adapter**: Supports `gflow` MCP/CLI, other image-generation MCPs / native tools, and Gemini/OpenAI Python APIs, with automatic dual-reference → single-reference text-DNA fallback.
- **Deterministic Image Utilities (`scripts/image_ops.py`)**: Inspect metadata, convert to lossless PNG, pad pixel-art margins without blur (`--nearest`), remove pure-white backgrounds via border flood-fill (preserving white interiors), and build contact-sheet preview grids.

---

## Included Style Packs

| Style ID | Name | Output Folder | Reference |
| :--- | :--- | :--- | :--- |
| `minimalist-3d` | 极简简约 3D 软胶风 (Minimalist 3D Vinyl) | `style_minimalist/` | `styles/minimalist-3d/ref.png` |
| `retro-pixel` | 复古可爱像素风 (Retro Cute 2D Pixel Art) | `style_pixel/` | `styles/retro-pixel/ref.jpg` |

---

## Installation (Any Agent)

Clone or copy this repository into your agent's skills directory:

- **Antigravity / Open Agent Skills**: `.agents/skills/image-style-studio/` (or point `.agents/skills.json` at your shared `skills/` folder)
- **Claude Code**: `.claude/skills/image-style-studio/` (or `~/.claude/skills/image-style-studio/`)
- **Cursor / Codex**: copy into your workspace/global skills directory

Optional Python dependency for helper scripts (`scripts/image_ops.py`):

```bash
pip install pillow
```

---

## Directory Structure

```text
image-style-studio/
├── SKILL.md                        # Backend-agnostic SOP (auto-discovers styles/)
├── README.md
├── styles/
│   ├── _template/style.md          # Copy to add a new style pack
│   ├── minimalist-3d/
│   │   ├── style.md
│   │   └── ref.png
│   └── retro-pixel/
│       ├── style.md
│       └── ref.jpg
├── references/
│   ├── backends.md                 # gflow MCP/CLI, native tools, API fallback
│   ├── triage-and-qa.md            # Quality triage, completion templates & QA rubric
│   └── register-new-style.md       # Conversational & manual style pack registration
└── scripts/
    └── image_ops.py                # list-styles / inspect / to-png / pad-margin / remove-white-bg / make-grid
```

---

## Adding a New Style Pack

- **Conversational**: Share a new reference image with your agent and ask it to register a new style pack in `image-style-studio`.
- **Manual**: Copy `styles/_template/` to `styles/<your-style-id>/`, drop your reference image as `ref.png` (or `ref.jpg`), and fill out `style.md`. Verify with:

```bash
python scripts/image_ops.py list-styles styles
```
