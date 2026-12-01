# Reference Video Frame-by-Frame Style Specification

Empirically measured from `C:\antigravity\VEDIO_EDITING\Reference\`.

---

## 1. Pacing & Cut Cadence Benchmarks

### Long-Form 16:9 (`MAIN REFERENCE 1–5`)
| File | Duration | FPS | Hook (0–60s) Cuts/Min | Hook Median Gap | Body (5–7m) Cuts/Min | Body (12–14m) Cuts/Min | Body Median Gap |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `MAIN REFERENCE 1.webm` | 1208s | 25 | **20.0** | 1.28s | 3.0 | 6.0 | 6.88–16.40s |
| `MAIN REFERENCE 2.webm` | 1042s | 25 | **41.0** | 0.58s | 7.0 | 5.5 | 5.90–7.36s |
| `MAIN REFERENCE 3.webm` | 1218s | 25 | **16.0** | 2.04s | 10.0 | 13.0 | 1.84–2.32s |
| `MAIN REFERENCE 4.webm` | 1262s | 29.97 | **19.0** | 0.75s | 5.5 | 8.0 | 5.54–10.45s |
| `MAIN REFERENCE 5.webm` | 1181s | 25 | **40.0** | 0.76s | 13.0 | 9.5 | 1.88–6.02s |

**Pattern**: Hooks pack 16–41 cuts/min with sub-second median gaps (0.58–1.28s) and rapid **4–6 frame (160–240ms)** macro-crop bursts right before title drops (`MAIN REFERENCE 2` f26–f41). Body segments slow down to 3–13 cuts/min while keeping internal diagram animations moving every 1–2s.

### Short-Form 9:16 (`REFERENCE 1–5`)
| File | Duration | FPS | Cuts/Min | Median Gap | Format Archetype |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `REFERENCE 1.webm` | 42.4s | 30 | 8.5 | 2.77s | Split-screen AI explainer (dark top + paper mid) |
| `REFERENCE 2.webm` | 47.9s | 30 | 2.5 | 12.73s | Split-screen AI explainer + live browser/terminal demo |
| `REFERENCE 3.webm` | 69.6s | 30 | 12.9 | 3.43s | Split-screen AI explainer (warm paper-grid + tactile hardware) |
| `REFERENCE 4.webm` | 14.5s | 30 | 0.0* | — | Continuous wireframe-to-final SaaS UI motion ad (*0 hard cuts, ~2.8s/beat) |
| `REFERENCE 5.webm` | 22.3s | 30 | 16.2 | 1.70s | Editorial kinetic typography & horizontal camera whip-pans |

---

## 2. Color Palettes (Pixel-Sampled Hex Values)

### A. Editorial Paper-Grid Mode (`MAIN 1, 2, 4, 5`, `REF 1 mid`, `REF 3`)
- **Cool Newsprint Ground**: `#DEDEDE` / `#E0E0E0`
- **Warm Cream Paper Ground**: `#F4F4EC` / `#F7F5ED` / `#F5F3ED` / `#ECE4DC`
- **Grid Lines & Thin Borders**: `rgba(0, 0, 0, 0.08)` (`1px` square grid, `48–64px` cells)
- **Primary Ink & Diagram Outlines**: `#060606` / `#100C08`
- **Positive / Asset Green**: `#389870`, `#50A080`, `#68B030`, `#40B068`
- **Risk / Liability Crimson**: `#C84848`, `#CC4C4C`, `#F60000` (editorial bar)
- **News Highlight Yellow**: `#F5C542` (semi-transparent marker sweep over black text)
- **Tactile Brass / Gold**: `#B88840`, `#E8C078` (`REFERENCE 3` nameplate)
- **Accent Sky / Cobalt**: `#18A8F0`, `#1E366C`

### B. Dark Obsidian & Cobalt Blueprint Mode (`MAIN 2 hook`, `MAIN 3`)
- **Obsidian Ground**: `#030205`, `#141414`, `#171717`
- **Blueprint Grid Cobalt**: `#0028A0`, `#0428A0`
- **Duotone Highlight / Steel**: `#E4ECF4`, `#7888C8`
- **Clean Text**: `#FCFCFC`

### C. Dark Espresso Split-Screen (`REFERENCE 1 & 2`)
- **Radial Vignette Ground**: `#2C2420` (center) -> `#201914` (mid) -> `#100C08` (corners)
- **UI Card Surface**: `#FCFCFC` / `#F5F3ED` (light cards) or `#1E1E1E` (macOS terminal)
- **Active Caption & Connector Accent**: `#F89050` / `#E87A3E`
- **Semantic Badges**: `#10B981` (checkmarks), `#EF4444` (error X)

### D. Clean SaaS White & Editorial Cream (`REFERENCE 4 & 5`)
- **Studio White**: `#FFFFFF` / `#FCFCFC` with `#2040A8`–`#2850B0` Cobalt Blue (`REFERENCE 4`)
- **Editorial Cream / Ice**: `#FCF4E8` / `#EBF4F7` with `#0B4F6C` Deep Teal, `#5A3C2A` Espresso, `#F60000` Red (`REFERENCE 5`)

---

## 3. Typography & Caption Rules

- **Primary Display & UI**: `Inter` (or `Roboto` / `Lato`), weights `700–800` for headlines (`letter-spacing: -0.03em`), `400–500` for diagram labels (`min 28px` at 1080p).
- **Metrics & Terminal**: `JetBrains Mono` with `font-variant-numeric: tabular-nums` for counters (`$6 B`, `26,313 -> 52,000+`, `1951–2011`).
- **Editorial Serif Contrast**: Pair bold uppercase sans with an italic serif (`Playfair Display` italic or `EB Garamond` italic) for emotional emphasis words (`Truth`, `Perfect`, `Ever Will`).
- **9:16 Horizon Captions**:
  - Split screen at `~58%` top canvas / `~42%` bottom talking head.
  - 2–4 words per phrase centered on the seam (`y ≈ 56%`) over a 2-row subtle dotted rule.
  - Only the currently spoken word turns `#F89050` (dark mode) or `#100C08` bold (light mode); remaining words stay muted (`#9CA3AF` / `#D6CFC7`).

---

## 4. Frame-by-Frame Motion & Zoom Signatures

- **3-Frame Badge Drop (`REFERENCE 1` f0–f3)**: Top icon scales `1.12 -> 1.0` and drops `20px` into place in `100ms` (`power4.out`), followed by a `200ms` (6-frame) radial spark tick burst (`f9–f15`).
- **4-Frame Connector + Avatar Pop (`REFERENCE 1` f22–f26)**: Card slides left while connector stroke draws and circular avatar scales `0 -> 1` in `133ms`.
- **5-Frame Macro Montage -> Grid Zoom-Out (`MAIN REFERENCE 2` f26–f42)**: 3 rapid tight crops of a subject (`200ms`, `200ms`, `240ms`) snap out to a `6x10` cobalt grid while headline letters scramble-decode every **2 frames (`80ms`)**.
- **4-Frame Whip-Pan (`REFERENCE 5` f2–f6)**: Fast horizontal slide across an extended canvas with `15–20px` horizontal motion blur settling cleanly in `133ms`.
- **11-Frame Stylus Wipe (`REFERENCE 3` f15–f26)**: Moving pointer/pen leads a `clip-path: inset(0 100% 0 0 -> 0 0% 0 0)` text reveal over `367ms`.

---

## 5. Audio Loudness & SFX Density

| Metric | 16:9 Hook | 16:9 Body | 9:16 Split-Screen | 9:16 Ad (`REF 4`) |
| :--- | :---: | :---: | :---: | :---: |
| **Integrated LUFS** | `-15.1 to -17.7` | `-16.3 to -19.5` | `-14.1 to -14.3` | `-11.4` |
| **True Peak Ceiling** | `≤ -1.0 dBTP` | `≤ -3.9 dBTP` | `≤ -1.0 dBTP` | `≤ -0.5 dBTP` |
| **Loudness Range (LRA)** | `3.4–6.8 LU` | `2.1–2.5 LU` | `2.3–2.4 LU` | `1.8 LU` |
| **Transients / Min** | `54–79` | `75–95` | `125–150` | `~110` |

**SFX Placement Rule**: Every visual state change gets an acoustic anchor (camera shutter on quotes, dry UI pop on badges, filtered whoosh on pans peaking 1 frame after motion start, sub-bass hit on title cards). Keep music bed ducked (`~0.12–0.18` gain) under compressed voiceover.
