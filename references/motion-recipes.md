# GSAP & HyperFrames Motion Recipes (Reference-Matched)

All animations use `gsap.fromTo()` on child wrappers (never `.clip` itself) so every frame is deterministically seekable in HyperFrames.

## 1. Three-Frame Badge Drop + Radial Tick Burst (`REFERENCE 1`)

```js
// Drop-in in 3-4 frames (0.12s at 30fps)
tl.fromTo(
  "#hero-badge",
  { y: -24, scale: 1.14, opacity: 0 },
  { y: 0, scale: 1, opacity: 1, duration: 0.13, ease: "power4.out" },
  0.0
);

// 6-frame radial spark burst (0.20s)
tl.fromTo(
  ".radial-tick",
  { scaleY: 0, opacity: 1 },
  { scaleY: 1, opacity: 0, duration: 0.20, ease: "power2.out", stagger: 0 } ,
  0.28
);
```

## 2. Macro Montage -> Cobalt Blueprint Grid & Cipher Reveal (`MAIN REFERENCE 2`)

```js
// 5-frame rapid macro crops (0.20s each)
// Place 3 tight-cropped <img> clips back to back at t=0.0, 0.20, 0.40 (duration 0.20s each)
// At t=0.60, snap to full 6x10 cobalt grid and scramble-reveal the hero title:

const targetText = "J P  M O R G A N";
const chars = "ABCDEFGHIJKLMNOPQRSTUVWXYZ";
const titleEl = document.querySelector("#blueprint-title");
const proxy = { progress: 0 };

tl.fromTo(
  "#blueprint-grid",
  { scale: 1.12, opacity: 0.85 },
  { scale: 1.0, opacity: 1, duration: 0.32, ease: "power4.out" },
  0.60
);

tl.fromTo(
  proxy,
  { progress: 0 },
  {
    progress: 1,
    duration: 0.48, // ~12 frames at 25fps (~2 frames per glyph settle)
    ease: "none",
    onUpdate: () => {
      const locked = Math.floor(proxy.progress * targetText.length);
      let out = "";
      for (let i = 0; i < targetText.length; i++) {
        if (targetText[i] === " " || i < locked) {
          out += targetText[i];
        } else {
          // Deterministic pseudo-random glyph per frame/index
          const idx = (Math.floor(proxy.progress * 24) + i * 7) % chars.length;
          out += chars[idx];
        }
      }
      titleEl.textContent = out;
    },
  },
  0.60
);
```

## 3. Left-to-Right Yellow Highlighter Sweep (`MAIN REFERENCE 1`)

```html
<span class="highlight-wrap">
  <span id="hl-bar" class="highlight-bar"></span>
  <span class="highlight-text">This is oligarchy at its finest.</span>
</span>
```
```css
.highlight-wrap { position: relative; display: inline-block; padding: 2px 6px; }
.highlight-bar {
  position: absolute;
  inset: 0;
  background: rgba(245, 197, 66, 0.55);
  transform-origin: left center;
  z-index: 0;
}
.highlight-text { position: relative; z-index: 1; color: #060606; }
```
```js
tl.fromTo(
  "#hl-bar",
  { scaleX: 0 },
  { scaleX: 1, duration: 0.35, ease: "power2.out" },
  1.2
);
```

## 4. Horizontal Diagram Canvas Pan + Tabular Counter (`MAIN REFERENCE 1 & 5`)

```js
// Pan a wide 3200px stage across a 1920px viewport
tl.fromTo(
  "#diagram-world",
  { x: 0 },
  { x: -1100, duration: 0.75, ease: "power2.inOut" },
  2.5
);

// Deterministic tabular count-up (64 -> 100)
const countProxy = { val: 0 };
const counterEl = document.querySelector("#plane-count");
tl.fromTo(
  countProxy,
  { val: 0 },
  {
    val: 100,
    duration: 0.9,
    ease: "power2.out",
    onUpdate: () => {
      counterEl.textContent = Math.round(countProxy.val).toString();
    },
  },
  0.4
);
```

## 5. Four-Frame Whip-Pan Transition (`REFERENCE 5`)

```js
// Outgoing panel whips left with directional blur in 0.14s (4 frames)
tl.fromTo(
  "#scene-a",
  { x: 0, filter: "blur(0px)" },
  { x: -1080, filter: "blur(18px)", duration: 0.14, ease: "power3.in" },
  3.0
);
// Incoming panel arrives blurred and sharpens in 0.14s
tl.fromTo(
  "#scene-b",
  { x: 1080, filter: "blur(18px)" },
  { x: 0, filter: "blur(0px)", duration: 0.14, ease: "power3.out" },
  3.0
);
```

## 6. Split-Screen Active-Word Horizon Captions (`REFERENCE 1–3`)

```css
.split-seam {
  position: absolute;
  top: 56%;
  left: 0;
  right: 0;
  text-align: center;
  border-top: 2px dotted rgba(255, 255, 255, 0.16);
  border-bottom: 2px dotted rgba(255, 255, 255, 0.16);
  padding: 12px 48px;
  font-family: "Inter", sans-serif;
  font-size: 46px;
  font-weight: 700;
  letter-spacing: -0.02em;
}
.cap-word { color: rgba(245, 242, 238, 0.55); }
.cap-word.active { color: #F89050; }
```
```js
// Toggle active word color deterministically per word timestamp
words.forEach((w, idx) => {
  tl.set(`#w-${idx}`, { color: "#F89050" }, w.start);
  tl.set(`#w-${idx}`, { color: "rgba(245, 242, 238, 0.55)" }, w.end);
});
```
