# QA checklist - the owner's standard (set 22 Nov 2026, Nvidia Files Part 1)

**Shot direction.** Use [Astra 1+3](DIRECTION.md) before selecting assets or coding new scenes. It supersedes previous shot selection recipes. Keep existing production and approval rules.

**Character style locked for all new cast members.** Follow the [approved lakeside detective](characters/lakeside/README.md) over any conflicting character examples. Background selection, detail refinement and the animation prototype are separate, pending stages.

**New scene work, all effort levels.** Follow the [File 07 detail standard](SCENE_QUALITY.md) and its mandatory final review. The open-palette study is exempt from older palette and weather limits.

This is HOW we do quality control on every video, every time, before the owner sees it. The owner watches frame by
frame and notices every small detail; Claude must catch those details first. "It renders" or "it is framed" is not QA.
Run it on the QA sheets (`make_video.py qa`, 3 frames per shot with the real camera) AND, after a render, on frames
pulled from the finished video, plus a speech-to-text pass over every voice clip. Log every finding in a numbered list,
fix them all, re-check the changed shots, then report.

## Visual QA Checklist (owner, 4 Dec 2026 - "Full fix pass + permanent QA upgrade") - before ANY render
Run `python scripts/qa_check.py videos/<name>` (code only, no render) and fix until every row passes. It writes
`qa/<name>-qa-report.md`, a pass/fail table with timestamps. Never ask to render while a row fails, unless the owner has
approved that remaining fail.
**Automated (the script):**
- A1 gold-like colours outside the theme (one brand `GOLD` in `engine/core.py`; derived tokens only from it; object colours as named tokens)
- A2 fonts outside the theme (every font loads in `core.py`, before the first frame)
- A3 transition budget: never the same type twice in a row; max 2 slides (push/wipe) per 10 s; at least half seamless
  (match cut, push-through, whip pan, object wipe, flash, zoom); no slide inside a dialogue
- A4 SFX: the same file max 2 times in a row and max 3 times in any 15 s (`engine/sfxmix.py` varies it); every sound must exist
- A5 static detector: no stretch over 2.5 s with no new element and no camera move
- A6 background reuse: a place held over 6 s needs a camera move; a place that comes back later needs a new angle
- A7 name + role lower-third on every important character's first appearance (and again after a 60 s gap)
- A8 nothing that appears in a shot's last 10 frames (visible under 12 frames before the cut)
- A9 the older engine checks (opening pace, counter boxes, stage repeats)
- A10 every tag that names a person or role ("A BROKER...", "DENIES WRONGDOING") has a person on screen in that shot
- A11 every story object the line names that we have a prop for (cake, gavel, jet, passport...) is drawn in that shot or its neighbours
**Manual (needs stills or a clip: ASK the owner before making any):**
- M1 contact sheets (first / middle / last frame of every shot)
- M2 scale against `SCALE_REFERENCE.md`, feet on the floor, contact shadow, z-order
- M3 a calm, textured background behind every explainer / number / diagram (parchment stage or `calm=True`)
- M4 gold strip: every on-screen gold matches the brand swatch (no darker gold from overlays or blends)
- M5 typewriter font (Special Elite) on every typed card
- M6 dialogue: one shared set where the fact happens, the speakers busy with the scene's action (no commentators), the camera
  moves between them (shot / reverse-shot, over-the-shoulder, from behind, a hand in frame, split screen for a call), no slide /
  swipe / wipe between speakers, the listener reacts; a name tag only for a real person (generic roles: none, CLAUDE.md 2)
- M7 first / last 10 frames of every shot: no stray light, flash or half-drawn element
**Layout probe (automatic on every QA still, owner 4 Dec 2026):** `make_video.py qa` re-draws every tag, name tag, stamp, counter,
prop, typed text and character onto masks with the real camera and writes `out/qa_layout.txt`: FACE COVERED, TAG HIDDEN, TAGS OVERLAP,
PROPS PILE UP, PROPS OVERLAP, COVERS TEXT, CUT AT EDGE, UNDER CAPTION, SCALE OFF (a car, bus, piece of furniture or person far too big or small next to a person
at the same depth, measured against real heights; cars painted into a set are listed in `layout_probe.BAKED`), plus `out/qa_layout_N.jpg` (each flagged frame with the items boxed in red). A finding that is the design goes in `shots.py` `QA_OK` with a reason. Every finding is fixed and the changed shots re-checked
(`QA_ONLY=...`) BEFORE the sheets go to the owner; the owner never has to point out one of these. Then review the sheets by eye for what a
probe cannot judge (picture matches the line, props grounded on a surface, scale, emotion) and fix those too - never leave a flaw "for the owner's call".
Generic silhouette people never have faces; a real person is always their locked cast character.

## 0. Watch on mute (owner, 3 Dec 2026 - `CLAUDE.md` 4c) - do this FIRST
- [ ] Read only the frames, no script: can you tell what happens, what each number means, and how it links to the shot before?
      Write the "muted, the viewer understands ___" line per beat and compare it with the script line. Any mismatch = fail.
- [ ] First 6 s: something new every 1-1.5 s. Before 0:20: no place on screen longer than 3 s (`qa_beats.txt` SLOW OPENING / SLOW HOOK).
- [ ] One idea per frame; no number shown twice in one frame.
- [ ] No floating numbers: every amount sits on the object it belongs to.
- [ ] No labels that explain our own metaphor or a technical idea.
- [ ] Every counter centred with clear padding (`qa_beats.txt` COUNTER NO BOX = fail).

## 1. Does the picture show what the line SAYS? (read every line next to its frame)
- Every object or action the line mentions is visible: "on the phone" -> a phone IN the hand; "boxes" -> boxes;
  "map / route / Malaysia" -> a real map, not empty ovals; a name tag -> that person is on screen.
- A hand raised to the ear / cheek / face with NOTHING in it reads as a phone call with a missing phone (owner, 25 Nov,
  repeated mistake). Every frame where a hand is at the head: either it holds a real prop (use the 'phone' pose, which
  always draws the phone) or the gesture is unmistakable. Search shots.py for 'facepalm' and hand-at-head poses and
  look at each one on the QA sheet before saying the check passed.
- Every prop is HELD or RESTING on something: nothing floats (phones, hair dryers, papers, folders). Phones lie flat on
  tables. Furniture stands on the floor with legs: desks have tops, legs and height; monitors sit on stands on the desk.
- Vehicles have drivers; tools have hands; documents have a desk or a hand under them.
- For moving figures seen through office windows, follow their path across the shot. Check that their feet stay on
  visible exterior ground at the right depth and scale, and that the glass and window frame contain the motion.

## 2. Does every face match the line's emotion?
- Talking mouths must follow the emotion: no grin on a threat, bad news, a question or a shock line.
  Angry / suspicious -> flat or frown + brows down; shocked -> o-mouth + wide eyes; worried -> flat + brows up.
- Watch each dialogue beat with sound. Check for a facial and physical reaction as the emotion changes, and look for
  subtle gestures or posture shifts timed to the line. A sad line can lower the gaze and shoulders. A shock can widen
  the eyes and pull the body back.
- Characters who look alike in outfit must not be confused (e.g. an investor must not wear the inspector's hi-vis vest).

## 3. Does every movement have a sound?
- Calendar / page flips -> a page-flip sound per page. A ringing / vibrating phone -> buzz synced to each vibration +
  ringtone. Picking up a phone -> click. Walking -> footsteps. Doors -> slam / knock. Stamps -> thud. Counters -> ticks.
- Places have room sound: data center hum, restaurant / crowd murmur, conveyor rumble, surveillance static.
- List shots with no SFX at all and justify each (dialogue close-ups and cards are fine).

## 4. Brand and colour
- Every stamp is GOLD (never white / pale / navy). Orange only for losses / danger. No green except flags and real
  company brand colours (rule 3b). Real companies show a simple rough 2D logo in their colours (rule 3b).
- Night chapters stay night: a day-look set in the middle of a night chapter needs a reason.

## 5. Text, numbers and labels
- No text overflows its box (calendar years, mastheads, plates, stamps, tags) or the frame; nothing hides under the
  caption bar (bottom ~120 px) or at the frame edges after the camera zoom (check START and END frames).
- Check the rendered orange digital counter at its widest animated and final values. Center the complete glyph bounds
  inside the box and verify clear space on all four sides, including around decimal points, signs, and percent symbols.
- Play each chapter title at normal speed. Verify that the whole title is easy to read during its fully visible hold.
- Labels read in the right order ("down more than 5%", not "-5.0% MORE THAN"). No duplicate labels in one shot.
- Typed cards finish typing by about half the line so the viewer can read them; the typing never trails the voice.
- **Every caption, one by one** (owner, 26 Nov 2026, Hindi test): read `out/captions.srt` line by line next to the voice.
  No caption may flash by too fast to read (short chunks like "nahi." / "banaya?" left alone for under ~1 s, or long
  chunks on screen for too short a time); merge or re-split chunks so each one fits nicely and stays readable.
- **Hindi videos: chapter pages / title cards in Hinglish (Roman script)**, not English, same as the captions
  (numbers still English digits).

## 5b. Typewriter sound matches the typing (owner, 26 Nov 2026)
- The typewriter key sound must follow the card's text animation: one key per typed character at the same speed,
  starting and stopping with the typing. Flag any card where the keys run faster (or longer) than the letters appear.

## 6. Repetition and immersion (the owner dislikes repeated backdrops)
- Count shots on the plain framed navy backdrop; keep it for typed quote cards and a few big beats only. Documents go
  on desks / in hands, counters and charts on screens in real rooms, newspapers on a newsroom desk.
- Check consecutive story beats on the timeline. Use each background composition and graphic element once, and switch to
  a distinct, script-relevant visual every 3 to 3.5 seconds. A six-second line needs multiple visual beats.
- Use the map / explainer modules where the story moves between countries or companies (only where needed).
- **Visual beats (owner, 30 Nov 2026):** read `out/qa_beats.txt`; every shot needs a new element about every 3-3.5 s,
  on the key word of the line (declared in the shot's `'beats'`). Every story prop is labelled (`widgets.tag`), every time
  jump has a `date_tag`, every metaphor object returns changed later (callback). Flashbacks sepia, ordinary life day look.
- **Text / graphic stages (owner, 30 Nov 2026):** text cards, counters and diagrams sit INSIDE story objects
  (`engine/stages.py`: desk, cork, board, monitor, phone, blur + the old framed / black). The same stage never comes back
  within ~60 s: read `out/qa_stages.txt` (written by `make_video.py qa`) and fix every REPEAT before asking to render.
  Pick the stage that fits the line (a scam text -> phone, evidence -> cork, a money total -> monitor, a question -> board).

## 7. Props and assets
- [ ] **Shadows sit under the feet** (owner, 3 Dec 2026): every character's floor shadow is directly under its feet, never beside
      them. A set with a shadow baked into the floor gets the character placed on it, or the shadow is removed. Same for props.
- Every new prop the story needs is BUILT as a proper prop in `engine/props.py` (not drawn ad hoc inside a shot),
  given one clear name, previewed to the owner, and listed in `ASSET_LIBRARY.md` (rule 3c).
- Every NEW place / office / street / company building / prop scene uses the real-colour night look (CLAUDE.md 3d):
  real colours drawn flat, then `looks.real_night` - navy edges + dots, light only from real sources, logo colours exact.
  Flag any new asset still made as a monochrome line-art recreation.

## 8. Voice (speech-to-text on every clip; Claude cannot hear)
- Run Parakeet on every clip and diff with the script: flag mispronounced names, words that come out as a rude or wrong
  word ("hit" heard as something else), run-together phrases, and any skipped (OOV) words. Fix by rewording,
  MANUAL_LEX entries, or re-generating. Numbers / dates written as digits by the ASR are not errors.
- After ANY script text change, delete the `voices/` folder before `make_video.py voices`: it reuses clips already in
  clips.json, so changed lines would keep the OLD audio (this is how "U.S." survived into version 2).
- Sound levels: phone ring, pops, chapter boom and card typing stay soft under the voice (owner, 22 Nov).

## 9. Report format
Numbered list grouped by: faces/acting, props, graphics, repetition, sound, voice. Each item: what is wrong, which shots
(ids), the fix. Then fix everything in one pass and re-run QA on the changed shots before asking to render.
