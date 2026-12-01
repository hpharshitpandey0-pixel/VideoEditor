---
name: my-personal-editor
description: >-
  Apply the empirically measured My Personal Editor style (pacing, typography,
  dual-canvas color palettes, zoom/camera motion, and sound effects) when
  planning, composing, or reviewing 16:9 case-study explainers and 9:16
  vertical motion shorts in HyperFrames or FFmpeg. When given a script and
  voiceover, always analyze them first, ask the user whether they have assets
  or want keyword suggestions to download, and wait for their go-ahead before
  building.
---

# My Personal Editor

A frame-measured editing system distilled from the 10 studio reference videos (`MAIN REFERENCE 1–5` 16:9 documentary case studies and `REFERENCE 1–5` 9:16 vertical motion shorts). Pair with `/hyperframes` for composition rules and `/media-use` for audio/assets.

---

## 0. Mandatory Script-First & Asset-Discovery Workflow

Whenever the user supplies a **script** and/or **voiceover** to make a video, **NEVER jump straight into coding compositions**. Follow this exact 3-step intake first:

### Step A — Analyze Script, Voiceover & Existing `assets/`
1. Break the script into numbered **visual beats** (Hook, Problem/Context, Core Breakdown, Data/Comparison, Climax/Outro) and identify every specific **person, company, product, physical object, location, and mood** mentioned (e.g., for an Nvidia script: *Jensen Huang portrait, Jensen Huang in iconic black leather jacket, Nvidia logo, H100/RTX GPU hardware photo, TSMC fab / AI data center server racks, stock chart / news clipping, dark-emerald tech grid background*).
2. Check what already exists in `assets/images/`, `assets/footage/`, `assets/audio/`, and `assets/fonts/`.
3. Note whether the user provided A-roll footage or wants a **100% faceless** edit (default to **100% faceless** whenever no presenter camera footage is provided: replace A-roll beats with isometric diagrams, hero photos + floating equations, highlighted article cards, or kinetic typography while keeping the exact pacing, cuts, colors, zooms, and SFX).

### Step B — Ask the Asset Readiness Question (Always Ask First!)
Present a brief beat summary and ask this exact choice:
> **"I analyzed your script & voiceover. Before I start building, how do you want to handle the visual & sound assets?**
> 1. **Yes, I already have the assets** *(tell me where they are or drop them in `assets/` and I will start building)*
> 2. **No, I don't have them — give me exact search keywords/ideas so I can download them** *(I will give you a beat-by-beat shopping list and wait until you say 'go')*
> 3. **Collect/build what you can yourself** *(I will build diagrams/charts/UI cards in code, grab logos/web captures, and fetch what catalog media is available)*"

### Step C — Branch Strictly on the User's Reply
- **If "Yes, I have them":** Verify the files in `assets/`, map each file to its script beat, and proceed to Section 1–3.
- **If "No, I don't have them" / "Just give me ideas what to collect":**
  Generate a **Beat-by-Beat Asset Shopping List** using [asset-catalog.md](./references/asset-catalog.md), organized into:
  1. **Subject & Person Cutouts** (e.g., founder portrait for duotone grid, iconic outfit/pose PNGs)
  2. **Logos, Hardware & Product PNGs** (isolated / transparent background items that will be animated)
  3. **B-Roll Footage & Atmospheric Loops** (real-world scenes, textures, grain/grid overlays)
  4. **Document / News / Chart References** (screenshots or headlines to animate yellow highlights over)
  5. **Sound Effects & Music** (only list gaps missing from `assets/audio/`)
  For every item, give **exact copy-pasteable search keywords / short phrases** for Pinterest, Pexels, Pixabay, Wikimedia Commons, Flaticon, or Mixkit, plus the exact subfolder (`assets/images/`, `assets/footage/`, `assets/audio/`). **Wait until the user finishes downloading and replies `"go"` / `"ready"` / `"continue"`.**
- **If "Collect/build yourself":** Build 100% faceless motion-graphic scenes in HyperFrames and resolve available logos/catalog media via `/media-use` without inventing fake footage.

---

## 1. Choose the Mode

| Mode | Aspect & FPS | Primary Use | Ground Canvas |
| :--- | :--- | :--- | :--- |
| **A: Case Study Documentary (16:9)** | `1920x1080`, `25` or `30` fps | Deep-dive faceless explainers, business/tech breakdowns | Dual: Paper-Grid (`#F4F4EC` / `#DEDEDE`) + Dark Tech (`#141414` / `#030205`) |
| **B: Vertical Tech Explainer (9:16)** | `1080x1920`, `30` fps | Faceless AI/dev shorts, top-stage UI/motion + full-frame or split layout | Espresso Dark (`#201914`) or Warm Graph Paper (`#F5F3ED`) |
| **C: Kinetic SaaS / Editorial (9:16)** | `1080x1920`, `30` fps | High-density product ads or pure kinetic typography | Studio White (`#FFFFFF`) or Editorial Cream (`#FCF4E8`) |

---

## 2. Non-Negotiable Style Rules

### Pacing & Cuts
- **Hook (0–60s in 16:9, 0–5s in 9:16):** Pattern-interrupt pacing at **16–41 cuts/min** (median shot gap **0.58–1.3s**). Before a hero title drop, chain **3–4 rapid macro close-up cuts of 4–6 frames (160–240ms)** each.
- **Body (16:9):** Relax cuts to **3–13 cuts/min** (median gap **2–10s**), but trigger an internal motion beat (node pop, arrow draw, number count-up, highlight sweep, coin drop, isometric build) every **1.0–2.0s**. Zero static holds over `1.5s`.
- **9:16 Vertical:** Visual state shifts every **1.5–3.5s** (`0.5–1.5s` internal UI steps). Prefer **0-frame hard snaps** or **4-frame directional whip-pans** over slow dissolves.

### Typography & Captions
- **16:9 Sans + Mono:** Geometric sans (`Inter` / `Roboto` / `Lato`) at bold/semibold (`700–800`) for headers (`-0.03em` tracking) and clean regular/medium (`400–500`) for diagram labels; `JetBrains Mono` with `tabular-nums` for counters, dates, and formulas.
- **9:16 Spotlight Captions:** Show **2–4 words per chunk** over a faint dotted seam/band. Highlight **1 active spoken word** in `#F89050` (dark mode) or `#100C08` against muted `#9CA3AF` (light mode) with no heavy background box.
- **Editorial Contrast:** Pair uppercase geometric sans (`THE BIGGEST`) with italic serif or script accent words (`Truth`, `Perfect`) emphasized by hand-drawn oval strokes or yellow marker sweeps (`0.25–0.40s` left-to-right clip wipe).

### Colors
Use exact hex tokens from [style-tokens.css](./resources/style-tokens.css) and [style-tokens.json](./resources/style-tokens.json):
- **Paper-Grid:** `#F4F4EC` / `#DEDEDE` canvas, `#060606` crisp ink/arrows, `#389870` / `#68B030` positive/assets, `#C84848` risk/liabilities, `#F5C542` document highlight sweep.
- **Cobalt Blueprint (Hooks):** `#030205` ground, `#0028A0` / `#0428A0` grid tiles, `#E4ECF4` duotone portraits.
- **Dark Espresso (9:16):** `#201914` radial espresso vignette (`#2C2420` center -> `#100C08` edge), `#FCFCFC` cards, `#F89050` active accent.

### Zoom & Camera Motion
- **Micro-Pops:** Scale/drop icons and badges into rest in **3–4 frames (100–133ms)** using `power4.out` (`scale 0.85 -> 1.0` or `1.12 -> 1.0`).
- **Camera Pans & Punch-Ins:** Pan horizontally across wide diagram canvases (`Banks -> Person -> Bond Pool`) with `power2.inOut`, and use subtle `1.0x -> 1.10x` zoom pushes on hero photos/cards on emphasis beats.
- **Motion-Blurred Whip-Pans:** Use **4–5 frames (133–167ms)** fast horizontal sweeps with `12–20px` directional blur when jumping between editorial worlds. See [motion-recipes.md](./references/motion-recipes.md).

### Sound Effects & Loudness
- **Targets:** `-15.5 to -17.5 LUFS` (16:9, LRA `2–5 LU`) or `-14.0 LUFS` (9:16, LRA `2.4 LU`), true peak `<= -1.0 dBTP`.
- **SFX Sync:** Anchor a tactile sound to every visual beat (**60–90 transients/min** in 16:9, **120–150/min** in 9:16): shutter clicks on articles, mechanical pops on nodes, filtered whooshes on pans peaking 1 frame after motion start, risers into sub-bass impacts on hero titles, subtle ticks on counters.

---

## 3. Build & Verification

1. Read [style-spec.md](./references/style-spec.md) for benchmark numbers and [asset-catalog.md](./references/asset-catalog.md) for how reference assets are layered and animated.
2. Pull colors and font vars from [style-tokens.css](./resources/style-tokens.css) into the project.
3. Implement animations using seekable GSAP `fromTo()` recipes in [motion-recipes.md](./references/motion-recipes.md) inside `/hyperframes`.
4. After rendering, verify composition lint (`npx hyperframes check --json`) and run the quantitative style audit:
   ```bash
   python <SKILL_DIR>/scripts/verify_edit.py <rendered_video_path> --mode <16x9|9x16>
   ```
   Confirm `LUFS`, `true_peak_db`, `cuts_per_min`, and `transients_per_min` fall within target bands before delivering.
