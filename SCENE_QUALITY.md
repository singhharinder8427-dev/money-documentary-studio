# Scene quality standard

**Shot direction.** Use [Astra 1+3](DIRECTION.md) before selecting assets or coding new scenes. It supersedes previous shot selection recipes. Keep existing production and approval rules.

**Character style locked for all new cast members.** Follow the [approved lakeside detective](characters/lakeside/README.md) over any conflicting character examples. Background selection, detail refinement and the animation prototype are separate, pending stages.

File 07 is the minimum craft reference for new scene code across models and effort settings. Use the same process even for a short test. Quality is judged from the picture. Line counts and object counts are poor substitutes.

[View the examples and source](experiments/file07/README.md). Open the closest reference at full preview size before coding. Use its level of detail with the palette and lighting suited to the story. The open palette applies to this experiment and future explicitly free-style briefs. Preserve existing episode designs and production branding unless the brief changes them.

## Design and build

1. Name the action and evidence a muted viewer should recognize. Choose a viewpoint, light source and shot-specific pose before drawing. Reserve space for any captions.
2. Draw the set, character, props and effects in code. Keep moving objects separately controllable. Build convincing foreground, subject plane and distance using occlusion, scale, perspective and atmosphere. In a close-up or diagram use separation and legible hierarchy instead of scenery.
3. Put detail where the eye lands. Show how objects work, such as a latch under a hand, a reflection under a ship or a shadow beneath shoes. Align light, contact, cast shadows and material response. Avoid decoration that hides the clue.
4. Keep the detective recognizable by the brown fedora and gold band, square dark glasses, flat-topped face with rounded cheeks and belted coat. Change gaze, head angle and hand pose to fit the action. Check wrists, feet, prop grip and depth order.
5. Use the existing render permission workflow. If approval is pending, report visual QA pending. After approval inspect each proof at full size and thumbnail size alongside the reference. Repair defects, rerender affected shots and recheck. Inspect motion and transitions separately per QA_CHECKLIST.md.

## Required before calling new scene work final

Export a distinct representative composite per shot in order as 1920×1080 opaque PNGs named 1.png, 2.png, etc. For standard videos use videos/NAME/out/scene-review. For standalone experiments choose an output directory outside source. Run from repository root with Pillow installed. Replace FOLDER and N with the proof directory and actual shot count.

    python scripts/scene_review.py FOLDER --count N --prepare

Open review.json in that directory. For each frame enter the closest reference filename (v1.jpg through v5.jpg) and specific visible evidence for story, depth, light, pose and finish. For a shot without people describe the object staging under pose. Use finish to record what was checked or fixed. See experiments/file07/open/review.json. Keep the generated pixel hashes unchanged. For revisions archive the old record, prepare again and inspect the new frames. Never carry over approval of a changed frame.

    python scripts/scene_review.py FOLDER --count N

For standard make_video projects also run the mandatory final check below. It uses the timeline shot count. Ordinary preflight stays render-free.

    python scripts/qa_check.py videos/NAME --final

A failed check blocks sign-off. Missing, stale, duplicated, blank or malformed proofs must be resolved. The tool checks evidence and pixels only. It cannot certify beauty, validate a written claim, prove how art was made or set a model's internal reasoning budget. Keep the other manual checks.
