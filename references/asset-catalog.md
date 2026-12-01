# Detailed Reference Asset & Prop Catalog

Empirically observed across all 10 reference videos (`MAIN REFERENCE 1–5` and `REFERENCE 1–5`). Use this catalog when analyzing a user's script + voiceover to generate an exact **Asset Shopping List** with ready-to-paste search queries.

---

## 1. Visual Building Blocks Observed in the 10 References

| Asset Category | Exact Examples Seen in References | How It Is Animated in This Style | Where to Save |
| :--- | :--- | :--- | :--- |
| **Founder / Key Person Portraits** | Larry Fink (`MAIN 1`), J.P. Morgan (`MAIN 2`), Felix Rieseberg (`REF 1`), Narendra Modi / Amit Shah (`MAIN 4`) | Circular badge pop-in (`3–4 frames`), duotone/blueprint tint (`#0028A0` + `#E4ECF4`), or 4–6 frame macro eye/face close-up cuts before title drop | `assets/images/` |
| **Iconic Subject Props / Signature Items** | Falcon 9 rocket stages (`MAIN 3`), IndiGo A320 plane top & side view (`MAIN 5`), Viking sword (`REF 5`), 3D hourglass (`REF 5`), gold keys & gears (`REF 3`) | Cutout PNG slides in, scales up/down, rotates, or acts as an exploded diagram with leader-line callouts | `assets/images/` |
| **Company Logos & Seals** | Anthropic badge (`REF 1`), Vercel triangle (`REF 2`), Claude asterisk (`REF 3`), Federal Reserve seal & JPMorgan logo (`MAIN 2`), OpenAI halftone logo (`MAIN 3`), IndiGo/Kingfisher tail fins (`MAIN 5`) | Drops in `100ms` with `6-frame` radial spark burst, or appears inside comparison cards / halftone dot paper | `assets/images/` |
| **Silhouette & Crowd Cutouts** | Top-down businessmen looking at plane grid (`MAIN 5`), standing dark silhouette on census grid (`MAIN 4`), walking figure with long shadow (`REF 5`), person icons (`MAIN 1, 2, 4`) | Pans across canvas or steps onto grid lines to give human scale to big numbers | `assets/images/` |
| **Paper, Grid & Atmospheric Textures** | Off-white/cream paper texture (`MAIN 1, 4, 5`, `REF 3, 5`), cool grey blueprint/newsprint (`MAIN 1, 2`), dotted seam dividers (`REF 1, 2`), warp-speed dark blue particle tunnel (`MAIN 3`) | Full-bleed subtle background or slow 1.04x drift behind crisp foreground graphics | `assets/images/` or `assets/footage/` |
| **Isometric & Diagrammatic Props** | Isometric server-rack data center room (`MAIN 3`), isometric city hub blocks (`MAIN 5`), bank building icon (`MAIN 2`), green/red coin tokens dropping into buckets (`MAIN 2`), waffle dot-matrix grids (`MAIN 1, 4`) | Nodes pop sequentially (`0.12s` stagger), connectors draw in, tokens fall into buckets while numbers count up | `assets/images/` (or SVG) |
| **Document, Tweet & Article Clippings** | Bernie Sanders post (`MAIN 1`), Reuters/ADN IndiGo report (`MAIN 5`), "Business Standard" / "FORTUNE" source tags (`MAIN 5`), Felix blog post (`REF 1`) | Camera shutter SFX + card pop-in + left-to-right **yellow marker highlight sweep** (`#F5C542`) | `assets/images/` |
| **Real-World B-Roll Footage** | Wall Street skyscrapers (`MAIN 2`), CNBC/news anchor clips (`MAIN 2, 3`), server rack LEDs & cooling towers (`MAIN 3`), planes taking off (`MAIN 5`), crowds/rallies (`MAIN 4`) | Fast `0.5–1.5s` montage cuts in hooks, subtle slow push-in (`1.0x -> 1.08x`), or full-bleed sky backdrop behind floating math equations (`MAIN 5`) | `assets/footage/` |
| **UI Cursors, Windows & Badges** | macOS pointer arrow (`REF 1, 2, 3`), terminal window (`REF 1, 2`), browser form (`REF 2`), green checkmarks / red X (`REF 1, 2`), YouTube subscribe card (`REF 1, 2`) | Cursor glides to target (`power2.inOut`), clicks with scale dip + dry click SFX, triggers green badge pop | `assets/images/` |
| **Hand-Drawn Callouts & Accents** | Red/orange hand-drawn oval circle around `"Truth"` (`REF 5`), curved dashed arrow (`REF 5`), red editorial bar (`REF 5`), stylus/pen tool (`REF 3`) | `stroke-dashoffset` draw-on reveal (`0.3–0.5s`) synced to voice emphasis | `assets/images/` (or SVG) |

---

## 2. Example Script-to-Asset Breakdown (How to Prompt the User)

When a user hands you a script (for example, **about Nvidia**), translate every beat into **specific, searchable assets** in plain language like this:

- **Hook (Macro Montage + Blueprint Title Drop):**
  - *Needed:* High-res portrait of **Jensen Huang** (Nvidia CEO) for close-up macro cuts + blue grid reveal.
  - *Search keywords:* `"Jensen Huang close up portrait high resolution"`, `"Jensen Huang black leather jacket cutout png"`
- **Brand & Hardware Beats:**
  - *Needed:* **Nvidia logo** (black/white & green), **H100 / RTX GPU** isolated photo, **TSMC / semiconductor wafer** closeup.
  - *Search keywords:* `"Nvidia logo png transparent vector"`, `"Nvidia H100 GPU isolated dark background"`, `"silicon wafer semiconductor macro dark"`
- **Data Center / Scale Beats (like `MAIN 3` & `MAIN 5`):**
  - *Needed:* AI server rack B-roll + clean dark/emerald tech background + isometric server icon.
  - *Search keywords:* `"AI data center server rack lights dark video"` (Pexels/Pixabay), `"dark emerald green abstract tech grid background"` (Pinterest), `"isometric server rack icon flat png"` (Flaticon)
- **News / Stock Spike Beats:**
  - *Needed:* Nvidia market cap news headline screenshot + green/red stock chart arrow.
  - *Search keywords:* `"Nvidia trillion dollar headline screenshot"`, `"stock market green candle chart dark background"`
- **Evergreen Overlays & SFX (if missing from `assets/audio/` & `assets/images/`):**
  - *Search keywords:* `"off white paper texture seamless"`, `"film grain dust overlay 4k"`, `"mac cursor arrow png transparent"`, `"short soft whoosh sfx"`, `"ui pop click sfx"`, `"cinematic bass drop impact"`

---

## 3. Keyword Templates by Website (For User Shopping Lists)

When generating a shopping list for any new topic, format each item with **1) What it's for**, **2) Exact search query**, and **3) Best site**:

- **People & Cutouts (Pinterest / Wikimedia / Google Images):**
  - `"<Person Name> portrait high resolution"`
  - `"<Person Name> <iconic outfit/object> png transparent"`
  - `"businessperson silhouette walking png transparent"`
- **Objects & Hardware (Pinterest / Flaticon / PNGWing):**
  - `"<Product/Object> isolated white background"` or `"<Product/Object> dark background"`
  - `"<Topic> minimal flat icon vector png"`
  - `"hand drawn arrow black png transparent"` / `"yellow highlighter stroke png transparent"`
- **Textures & Backgrounds (Pinterest / Pixabay):**
  - `"off white graph paper grid texture"`
  - `"dark minimalist <brand color> grid background"`
  - `"vintage film grain dust overlay black screen"`
- **B-Roll Video Clips (Pexels / Pixabay Videos):**
  - `"<Industry/Place> slow motion moody"` (e.g., `"semiconductor factory cleanroom"`, `"server room dark blue"`, `"wall street skyscrapers looking up"`)
- **Sound Effects & Music (Pixabay Audio / Mixkit / Freesound):**
  - `"short soft whoosh transition"`, `"camera shutter click"`, `"ui pop bubble"`, `"mechanical keystroke"`, `"sub bass impact drop"`, `"short tension riser"`
  - `"dark documentary suspense ambient"`, `"minimal tech explainer background music"`
