# File 07 · scene benchmarks

Each pair shares the detective and the same story beat. Study [the vector source](art.py) and [review notes](open/review.json) alongside the pictures. The JPGs are previews. The renderer draws from primitives and never loads them.

| Look for | Night reference | Open palette |
|---|---|---|
| A retreating coupe, tires and road perspective | ![](reference/v1.jpg) | ![](open/v1.jpg) |
| Window silhouette and Room 07 | ![](reference/v2.jpg) | ![](open/v2.jpg) |
| The suspended container and moving water | ![](reference/v3.jpg) | ![](open/v3.jpg) |
| Gaze and the sealed envelope | ![](reference/v4.jpg) | ![](open/v4.jpg) |
| The courier gripping the case | ![](reference/v5.jpg) | ![](open/v5.jpg) |

From the repo root, install skia-python, numpy and Pillow in your environment. Use DejaVu Sans Bold for matching text. Tested with skia-python 144.1, NumPy 2.5.5 and Pillow 13.0.0. Fonts and library versions can change pixel hashes. Render after permission.

    python experiments/file07/art.py night experiments/file07/out/night
    python experiments/file07/art.py open experiments/file07/out/open
    python experiments/file07/art.py open experiments/file07/out/test --scene 4

Each run writes 1080p PNGs and half-size JPGs. RES defaults to 3 for supersampling. Review new work per [SCENE_QUALITY.md](../../SCENE_QUALITY.md). The open study explores desert illustration, poolside pastels, maritime print, Mediterranean street colors and comic halftone.
