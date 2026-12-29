# Reaction — a plasma field that lives across your windows

**One field, many windows.** Each browser window shows a glowing plasma core rendered by a single
fullscreen WebGL2 fragment shader. Drag two windows together and the cores reach out, join with a
living plasma bridge, and react into one continuous body across the seam.

Original piece (not a copy of the multi-window 3D-scene demo): the shared-window technique is used
to build a **two-substance plasma reaction** — mint and crimson fields that melt into one another.

## Art direction

- **Type**: Instrument Serif italic for the wordmark, Inter for everything else — sentence case,
  no tracked all-caps labels, no pill chips, no badge rows.
- **Palette**: obsidian `#05070c`, mint `#8df5cf`, ember `#ff8a63`, soft ink `#f2f5fa`.
- **Frame**: a hairline plate inset 14px, vignette and film grain over the canvas — the piece reads
  like a printed plate rather than an app.
- **Motion**: one orchestrated load (wordmark → status/link → caption rise in sequence), a
  spring-eased state swap on fusion, hover/press feedback on the only button. Reduced-motion is
  respected, hover effects are gated to fine pointers.
- **Quiet HUD**: wordmark top-left with a one-line subtitle, live status (`one window` →
  `reacting`) and a single underlined text action top-right, one caption at the bottom. Everything
  fades after 7s idle and returns on movement.

## What you see

- **Solo window** — a plasma orb: metaball SDF silhouette, domain-warped fbm marbling inside,
  complementary-colour core (mint shell → crimson heart), luminous irregular rim, wispy halo,
  shared dot-free star-less obsidian field.
- **Two windows touching** — a capsule-SDF plasma bridge grows between the cores (thickness
  tracks the window gap), colours bleed across the seam, a shockwave ring + flash fire on
  ignition, and the core churns faster.
- **3+ windows** — every orb links into a chain (mint, crimson, violet, amber, sky, rose).
- **Open another window** — opens the app in a second browser window (allow pop-ups once).

## How the multi-window part works

| step | detail |
| --- | --- |
| register | every window writes its screen rectangle to `localStorage` every 110 ms; stale entries expire after 3.2 s |
| world | the shader receives every live window as an orb at its window centre in shared screen pixels, so all windows draw one consistent world |
| merge | smooth-min (metaball) union; capsule SDF adds the bridge when the nearest window gap drops below ~240 px |
| reaction | touching windows (20 px tolerance) form a cluster → global `uEnergy` ramps up, shockwave pulse fires at the centroid, HUD flips to `reacting` |

## Run locally

```bash
cd F:\FusionWindows
pip install -r requirements.txt
streamlit run app.py
```

Open the page, click **Open another window** (or open the same URL in a second window) and drag
the windows side by side.

## Deploy to Streamlit Community Cloud

1. Push this folder to a GitHub repository.
2. Open https://share.streamlit.io → **Create app** → **Deploy from GitHub**.
3. Pick the repository, set **Main file path** to `app.py`, click **Deploy**.

Only dependency: `streamlit`. Fonts load from Google Fonts and fall back to system fonts offline.

## Files

| file | role |
| --- | --- |
| `app.py` | full-bleed Streamlit shell (`components.html`) |
| `scene.html` | WebGL2 shader, window registry, HUD |
| `requirements.txt` | only `streamlit` |
| `.streamlit/config.toml` | dark theme |
| `screenshots/` | solo and fused previews |
