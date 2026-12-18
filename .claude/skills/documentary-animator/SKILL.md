---
name: documentary-animator
description: "Turns a finished documentary script (from the documentary-script skill) into the rendered long-form 16:9 animated video for the money documentary channel, in the LOCKED house style: rectangular-head glossy cast, night-print sets for story parts, day-print sets for the lesson part, locked fonts and navy/gold/orange palette, code-made music and SFX, ElevenLabs narrator + Kokoro character voices, 1920x1080 30 fps 24 Mbps. Use when the owner asks to animate / render / make the video for a script, make a test video, or names this skill. Always asks the owner whether to render on their PC or in the cloud before rendering."
---

# Documentary animator (house style, locked)

**Shot direction.** Use [Astra 1+3](../../../DIRECTION.md) before selecting assets or coding new scenes. It supersedes previous shot selection recipes. Keep existing production and approval rules.

**Character style locked for all new cast members.** Follow the [approved lakeside detective](../../../characters/lakeside/README.md) over any conflicting character examples. Background selection, detail refinement and the animation prototype are separate, pending stages.

**New scene work, all effort levels.** Follow the [File 07 detail standard](../../../SCENE_QUALITY.md) and its mandatory final review. The open-palette study is exempt from older palette and weather limits.

**Step 0 (hard rule, owner 3 Dec 2026):** before anything else, read ALL the files in the repo - every `.md` file, every script, all code, the sound code and the asset folder lists - exactly as `CLAUDE.md` section 1 says. No answer before that.
**Every shot follows `CLAUDE.md` 4c "Watch on mute"** (owner, 3 Dec 2026): each picture must explain its line with the sound off.

Makes the finished video from a script. Everything is drawn in code (skia-python), rendered with ffmpeg, music and
sound effects are generated in code. The look is LOCKED in `BRAND.md` (repo root): never change colours, cast,
fonts, sets or looks without the owner's say-so.

Built on the drawing kit and pipeline of the **"Claude 2D Animation Long Form" skill, made by aivxer** (keep this
credit), heavily modified for this channel.

## Before anything else: follow `CLAUDE.md` (repo root)
The owner's 7-point workflow in `CLAUDE.md` governs every video: (1) first read the whole repo, all skills and engine
files and past videos; (2) ask script own / research / idea, the video length and PC vs cloud; (3) when the script is
final, plan new characters (real person -> 2D character in our brand kit; role characters with their attire, e.g. a
judge with robe + gavel), places (cafe, shop, airport, police station, bus stand, courtroom) and props, and build them
first; (4) Astra 1+3 shot plan, and ask whether to add the end screen; (5) never render anything - videos, Shorts,
stills, contact sheets - without the owner's consent; (6) 3 thumbnail variations from the owner's references;
(7) only ever commit/push to `money-documentary-v1`. Where this file differs, `CLAUDE.md` wins.

## Then read `FIXES.md`
`FIXES.md` (in this folder) holds the owner's feedback from the first test render. Until every item there is done
and the owner has approved the result, apply those instructions on every video. Standing rules from it:
**music level stays as it is; sound effects quieter; typed text always uses a real typewriter sound.**

## Hard rules
- **New places / offices / streets / company buildings / prop scenes = flat-vector illustration look (CLAUDE.md 3d, OFFICIAL
  video style from 3 Dec 2026):** clean flat shapes in real colours, soft vertical gradients, no outlines on places, glowing
  lights, many small details, moving background life; the locked cast unchanged. Build like `videos/national-debt/flat_sets.py`
  (renderer `R(c, 'vector')` from `experiments/style-looks/detailed.py`), reuse the 25 flat places via `engine/flatlib.py`.
  Older looks (night print, day print, real-colour night `looks.real_night`) stay reusable for their existing sets only.

1. **Ask before every render:** for each new video ask the owner at project start: *render on your Windows PC or in
   the cloud?* Never assume, never reuse the last answer. **And never start any render (video, Shorts, stills, contact
   sheets) without the owner's explicit OK** - build the shots first, then ask. Also ask every video: *how long should
   it be?* and *add the end screen, or skip it?*
2. **Never save, commit or push** anything without the owner's explicit permission. After every change, **ask the owner: "save now or later?"**
3. **Locked style only** (BRAND.md):
   - Cast: rectangular head with curved chin, neck, rectangle body, trouser legs + shoes, ball hands, pupil eyes,
     glossy, drawn crisp on top of the backgrounds (never through the print pass, never grained).
   - Story parts (hook, Ch1-Ch4, twist, ending) use **night-print** sets; the lesson part (Ch5 "your wallet") uses
     **day-print** sets.
   - Colours: gold `#FCA311` = money / brand; orange `#F35B04` = losses only, always with a minus sign or a down
     arrow; gains in navy/white with an up arrow; **no green anywhere** (only exception: real national flags,
     e.g. in `anim.map_route(flag_a=..., flag_b=...)`, keep their true colours); gold and orange never touch.
   - Fonts: DSEG7 counters, Alfa Slab titles / chapter names / stamps, Special Elite text cards + documents (typed
     word by word, gold cursor), Barlow Condensed labels / name tags / sticky notes / place tags.
4. **Characters come first (owner's rule):** at the start of EVERY new video, ask the owner: *"Do we need a new
   character, or use an existing one?"* A new character is made BEFORE the video work starts: the owner researches
   the person and sends reference images -> Claude designs the character in our 2D style from them -> show it ->
   adjust until the owner is satisfied -> only then lock it into `REAL` (or the cast) in `engine/cast.py`. Locked
   characters are reused every time (video + thumbnail + later videos); never redesign one without asking.
   **Places + props come first too (owner's rule):** also ask *"New places and props for this story, or reuse existing
   ones?"* Each new story gets its OWN story-specific sets (e.g. Madoff's 17th-floor Manhattan office) and props
   (e.g. fake statements), built in our style in `engine/sets_src/` + `engine/sets.py` / `engine/anim.py`, shown to the
   owner, adjusted until approved, then locked and ADDED to the library (the library keeps growing; never let every
   story reuse the same office/street).
   **Signature parts always stay the same:** the night/day print looks, palette, fonts, vignette, captions, character
   drawing style, title/chapter/text cards + typewriter, counters, stamps, the red-flags board, outro + end screen,
   and the animation tools (filled with each story's own content).
   **Real people:** design each real person's character from their real traits - face cut
   (`face_shape=(width, height)`), hair style + colour (`hair`, `hair_part`), facial hair (`moustache_style`), glasses,
   build/height (scale), signature outfit and props (e.g. Ponzi's boater + gold cane via `kit.cane`) - add it to
   `REAL` in `engine/cast.py`, and use the SAME character in the video and on the thumbnail. Always our 2D style,
   never photo-real.
5. **Truth:** the picture must not show anything the script doesn't support. Real people are drawn in our style with
   only their signature traits (hair, glasses, outfit) and identified with a name tag - never a likeness of a photo.
   Private people are not named.
6. Never copy another channel's characters, frames, titles or thumbnails.
7. Output is always **1920x1080, 30 fps, H.264 24 Mbps, AAC 256 kbps**, max 10 minutes.

- **No spoken dialogue (owner, 8 Dec 2026, CLAUDE.md 2):** only the detective / narrator speaks. Scene characters react silently:
  mouths murmur (no words, at most a very quiet murmur bed), faces change, hands gesture. No Kokoro dialogue clips.
- **The money detective (owner, 8 Dec 2026, `CLAUDE.md` 4f):** in every new video, cast `detective` appears at the hook, each
  chapter end and the ending (about 6-10 times) to draw the conclusion, inside the scene, acting (point / notebook / magnifier), mouth
  on the narration, no name tag, rim light at night. Plan his moments in `direction.json` from the `"detective": true` lines.

## Setup (once per machine)

```bash
pip install skia-python numpy scipy soundfile pillow sherpa-onnx
bash fetch_fonts.sh                      # in the repo root -> ./fonts (or set DOCANIM_FONTS)
mkdir -p ~/models && cd ~/models         # or set DOCANIM_MODELS
R=https://github.com/k2-fsa/sherpa-onnx/releases/download
curl -L -O $R/tts-models/kokoro-multi-lang-v1_0.tar.bz2 && tar xjf kokoro-multi-lang-v1_0.tar.bz2
curl -L -O $R/asr-models/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8.tar.bz2 && tar xjf sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8.tar.bz2
```
- **Windows PC:** install Python 3.11+, ffmpeg (`winget install Gyan.FFmpeg`) and Git for Windows; run the commands
  above in Git Bash. With an NVIDIA card set `DOCANIM_ENCODER=h264_nvenc` (still 24 Mbps) for faster encoding.
- **Linux cloud:** skia may need `apt-get install -y libegl1`. Hugging Face is often blocked; the GitHub URLs work.

## Workflow (one video)

Work in `videos/<slug>/` (the video folder). The runner is `make_video.py` in this skill folder.

0. **Characters, places + props** - ask the owner: (a) new character(s) or existing ones? (b) new places and props
   for this story, or reuse existing ones? For new ones: references from the owner -> design -> iterate until approved
   -> lock (cast in `engine/cast.py`, sets in `engine/sets_src/` + `engine/sets.py`, props in `engine/anim.py`).
   Show the current library of sets so the owner can choose what to reuse.
1. **Script** - from the `documentary-script` skill: `script.json` (beats, speakers, `card`, `counter`,
   `dramatised`, `sources`, `shot_hint`) + `voice_script.md`. Add `"title_after": "<last hook line id>"`.
2. **Narration** - the owner records the narrator lines with ElevenLabs (one file, narrator lines only, in script
   order) and puts it in the video folder as `narration.mp3` / `.wav`.
3. **Voices** - `python <skill>/make_video.py voices`: cuts the narration into one clip per line (speech-to-text
   word timings) and makes every character line with that character's fixed Kokoro voice (`engine/voices.py`
   `CHARACTER_VOICES`). Without a narration file, narrator lines get a temporary Kokoro voice so work can start.
   Watch the log for `NOT MATCHED` lines and Kokoro OOV warnings (add the word to `lex_extra.txt`).
4. **Astra 1+3 direction** - Follow DIRECTION.md. Draft turns before asset selection. After voices,
   finish direction.json and run `python <skill>/make_video.py beats` again. Show the owner the board.
   Implement the selected actions in shots.py with named draw functions and timed beats.
5. **Creative quality check (mandatory, by Claude) - follow `QA_CHECKLIST.md` (repo root) item by item every time** - run `python <skill>/make_video.py qa` (3 frames per shot with the REAL camera zoom/pan, HUD and captions -> `out/qa_sheet_N.jpg`; `QA_ONLY=n012,n013` re-checks only changed shots). Never skip it, never render before it. It means: render 3 frames per shot (start / middle / end) into ONE
   compact sheet and review every shot against this checklist; fix everything before the owner renders:
   - **Mistakes:** cut-off text or props, overlaps, empty first frames, characters hidden or too small, tables/props
     not readable, wrong colours (orange only for losses, no green), facts on screen that the script doesn't support.
   - **Repetition:** check the one-use rule for story compositions and graphics and the 3 to 3.5 second cadence in `CLAUDE.md` §4a.
   - **Look:** dots subtle (not dominant), vignette on scene shots, framed stage for diagrams/documents.
   - **Creativity:** for every shot ask "would adding something make this more interesting, immersive or
     eye-catching?" (a story-specific prop, a light sweep, a hand action, a detail close-up, a camera move) - add it.
   - **Camera crop:** every pop label / tag / counter must be in `hud` (screen space) or placed where the zoomed camera still shows it; check the START and END frames, not just the middle. Every graphic needs visible motion for its whole shot (drift, pulse, orbit, sway), not one fixed pose.
   - Keep usage low: one compact sheet per round; after fixes re-check only the changed shots.
   Then tell the owner what was found and changed.
6. **Ask PC or cloud**, then **render** - `make_video.py render` (one MP4 per shot, all CPU cores).
   On the PC the owner runs the same commands; give them the exact commands in separate `bash` blocks.
7. **Audio** - `make_video.py audio`: cleaned voices (narrator vs character chain, character level-matched to the
   narrator), code music from the mood map, SFX, ducking, two-pass loudnorm to -14 LUFS.
8. **Final** - `make_video.py final` -> `out/final.mp4` + `out/frames.jpg` (one frame every 7 s). Check the sheet.
9. **Check** - `make_video.py check`: transcript of the mix vs the script (aim > 0.9). Claude cannot hear or watch:
   tell the owner to watch once for timing.
10. **Thumbnail** - Claude draws it with the engine and the video's own character (`thumbnail-prompt` skill).
11. **Credits** - the typewriter key sounds are a real recording (CC BY 4.0): put the line from
   `assets/typewriter/ATTRIBUTION.md` in every video's description.
12. **Thumbnail prompts (optional backup)** - write 2-3 prompts with the `thumbnail-prompt` skill.
13. **Deliver** - send the MP4 (or the PC commands), with: length, what is in it, facts not checked, dramatised
    lines, and anything to watch for.

## Publishing checklist (every video)
1. **Thumbnail** from the `thumbnail-prompt` skill (biggest factor for clicks).
2. **`videos/<slug>/youtube.md`**: 3 title options, description with chapters (start at 0:00, at least 3), SEC/FBI
   facts as relevant, sources, "Not financial advice", the typewriter credit line, 3 hashtags, 15-20 tags.
3. Upload **`out/captions.srt`** under Subtitles; add the end screen (2 videos + subscribe) over the end-screen section.
4. **Schedule** for the US audience: weekdays 12-4 pm Eastern (Thu/Fri/Sat strongest), weekends 9 am-12 pm Eastern;
   keep the same day/time every week (owner is in India: 12-4 pm ET = about 10:30 pm-2:30 am IST - use Schedule).
5. **Shorts as trailers:** cut 2-3 Shorts from the best moments and link the full video ("Related video").
6. **Playlists** (e.g. "Famous Scams", "Money Lessons"); reply to comments in the first hours.
7. **Length:** aim for 8-10 min on future videos (mid-roll ads need 8+ min once monetised).

## Shot rules (retention)

- **Script-driven visual beats.** Change the main story visual every 3 to 3.5 seconds and use each background composition
  and graphic element once. Keep larger beats such as a chapter change or story turn distinct.
- Every shot moves: push-in 5-10% (`zoom=(1.0, 1.07)`), small rotate on desk shots, whip on place jumps, shake on
  stamp hits. Never a frozen frame.
- **Hook:** start in the middle of the action on a night set, a counter or stamp in the first 5 s, title card after
  the hook (sound logo plays automatically).
- **Script line flags:** `card: true` -> full-screen typed text card (`shots.card('text', ...)`, gold for the key
  word); `counter` -> `widgets.counter` (orange + minus + down arrow for losses; ticks + ding / low tone are added
  automatically). Chapter changes -> chapter card (navy, Alfa Slab, gold rule) - add a `chapter:N` shot.
- **Dialogue moments:** two characters, close-ups or a wide two-shot; the speaker's mouth follows its voice clip
  (`Actor.say(tl, line_id, mouths)` with `mouths = tl.mouths()`).
- **Midpoint twist:** text card; the music cuts to silence with a low boom (automatic from the `TWIST` beat).
- **Ch5 "your wallet":** day sets (`day/...`), charts (`widgets.bar_chart`, `line_chart`), counters per American,
  one practical takeaway on a sticky note or card.
- **Ending:** return to the opening set (callback); final-question text card held, then `anim.outro` (sound logo) and
  `anim.end_screen` (~18 s). The timeline adds these automatically (`'outro'`, `'endscreen'` markers); the music
  resolves on a final chord and a soft bed plays under the end screen.
- **Lesson part:** always a red-flags / how-to-spot-it board where the points pop in one by one with the narrator.
- **Use the story animations** (`anim`) often: a hand slam, a stamp, a chart or a prop every 20-30 s.
- **Captions:** small burned-in captions are added to every shot automatically (`engine/captions.py`; bottom centre,
  current word in gold; skipped on typed text cards). `final` also writes `out/captions.srt` for YouTube CC.
  `CAPTIONS=0` turns them off.
- Name tags, place tags and labels go in the shot's `hud` (screen space) so camera moves never crop them.
- Real people: `widgets.lower_third(name, role)` the first time they appear. Places / dates: `widgets.place_tag`.

## Engine reference (`engine/`)

| Module | What it gives |
|---|---|
| `core` | `W, H, FPS`, palette constants, locked fonts (`F_COUNTER`, `F_TITLE`, `F_TYPE`, `F_LABEL`) |
| `kit` | `draw_char` (locked character) + poses `down pocket hip present gesture chin hat hold push point phone facepalm cheer shrug cross wave count`, hair `bald slick silver bob curly buzz bun long`, outfits `suit open sweater hoodie`, eyes `dot half wide closed`, mouths `smile smirk flat o mid open grit`, `walk_legs`, `hand_pos` |
| `cast` | `CAST` (locked: ceo, analyst, worker, banker, investor; archetypes: saver, grad, scammer, agent, reporter, retiree), `person(base, **changes)` for new people |
| `sets` | `get_set(name)` -> `.draw(c, back=[...], front=[...])`, `.spots`, `.rim`, `.light`. Night: `night/office` `night/trading` `night/desk` `night/street` `night/kitchen`. Day: `day/living` `day/kitchen` `day/bank` `day/street` `day/lesson`. Desks/tables are a front layer: actors in `back` stand behind them. Cached in `.cache/sets/` |
| `actor` | `Actor(who, x, y, s, face=, light=, rim=)` with `.pose(t, arms)`, `.expression(t, ...)`, `.walk_to(t0, t1, x1)`, `.say(tl, id, mouths)`; idle bob, blink, squash, overshoot built in |
| `widgets` | `framed_bg` (owner's framed stage), `paper_card`, `big_label`, `arrow`, `text_card`, `chapter_card`, `title_card`, `counter`, `stamp` (returns shake), `pop_label`, `lower_third`, `place_tag`, `sticky`, `document`, `bar_chart`, `line_chart`, `bill`, `coin`, `cash_stack`, `gold_bar`, `falling_money`, `polaroid` |
| `anim` | story animations: `hand_slam` (cash / paper / sticky, returns shake), `pyramid` (Ponzi diagram), `calendar` (tear-off countdown), `map_route`, `handcuffs`, `newspaper` (spin-in), `phone_ring`, `ledger`, `envelope`, `prison_bars`, `sleeve`, `police_car`, `phone_screen`, `coin_rain`, `queue` (line of people waiting at a door; `worried=`, `phones=`, `cast=`), `held` (cash / glowing phone in the queue's hands, as overlay), `stamp_shake(hit)` (camera shake for a stamp hit), `outro`, `end_screen` |
| `shots` | `wide(set, back, front, overlay, t0, rack=, depth=, fore=)`, `closeup(set, actor, focus)` (actor s~2.15, feet y~1390), `card(kind, dur, ...)`, `desk(overlay)`, `plain(overlay)` (framed stage by default) |
| `camera` | upgrade 1: `Cam` keyed camera (`push`, `pan`, `pull`, `hold`), `keyed`, `handheld`, `follow_speakers`, `punch_on_beats`, `NOW` (current camera + shot time) |
| `transitions` | upgrade 1: `match` `dissolve` `push` `wipe` `zoom` blended over the next shot's first frames; `auto(shots)` |
| `motion` | upgrade 2: motion curves for `actor` (wind-up / settle, eased walk, idle, word timing, stressed-word beats) |
| `depth` | upgrade 3: `layer(c, k)` - parallax that follows the camera; `DEPTHS` |
| `foreground` | upgrade 3: soft pieces at the lens + `FORE_PRESETS` per kind of place |
| `flatlib` | upgrade 3: bridge to the flat-vector sets / background life / props (files stay in `videos/national-debt`) |
| `live` | upgrade 4: live chapter titles, text cards, counters, tags, date tags, line + bar charts (`Wd.LIVE = True`) |
| `infographics` | upgrade 5: `timeline`, `us_map`, `money_flow`, `donut`, `icon_count`, `size_compare`, `ranking`, `connection_board` (ASSET_LIBRARY.md, "Infographic kit") |
| `mograph` | upgrade 6 motion pack: `redact` `scramble` `strike_swap` `dot_pill` `focus_brackets` `arrow_burst` `circle_text` `slash_title` `box_title` `pill_tags` `bottom_bar` `pip_card`, 11 title styles, `logo_morph` `corner_badge` `dot_badge` (+`char_face`), `spin_ring` `star_burst` `speed_dashes` `chevrons` (ASSET_LIBRARY.md, "Motion pack"); 9 more transitions in `transitions` |
| `beats` | Astra plan via `direction.py` (`make_video.py beats`) + QA checks: `check` (count + gaps), `set_repeats`, `frozen` |
| `render` | `render_shot` (24 Mbps; `cam`, `cam_float`, `trans` + `prev`, `caps`), `frame_at` (QA, identical to render), `still`, `contact_sheet`, `join`, `mux`, `frame_sheet` |
| `audio` | mood music (`suspense`, `twist`, `lesson`, `ending`), SFX set (`SFX`), `sound_logo`, `voice_chain`, `mix` (-14 LUFS). Real tracks can replace a mood: put `music_<mood>.wav` in the video folder |
| `voices` | Kokoro character lines (`CHARACTER_VOICES`, picked in the first test render, then fixed), narration splitting, transcript check |
| `timeline` | `build(lines, clips, ...)`, `tl.at(marker)`, `tl.dur(a, b)`, `tl.mood_segments()`, `tl.voice_track()`, `tl.mouths()` |

Character scale guide: wide shot s 0.9-1.1 (feet y 950-1070), street s 0.5-0.6, close-up s 2.15 (feet y 1390).
Use the set's `rim` and `light` for its actors (night: blue rim, key from the left; day: warm rim, key from the right).

## Engine upgrades 1-4 (owner-approved 2 Dec 2026) - switch them ON in every new video

All four are opt-in, so older videos render exactly as before. A new video's `shots.py` turns them on at the top:

```python
from engine import actor as AC, widgets as Wd
from engine.camera import Cam
TRANSITIONS = 'auto'      # 1. smooth joins between shots
AC.MOTION = True          # 2. natural character motion
Wd.LIVE = True            # 4. live graphics
```

1. **Camera + transitions** (`camera`, `transitions`). Per shot: `cam=Cam(1.0, (960, 540)).push(t, zoom, (x, y)).pan(t, (x, y)).pull(t).keys`
   (each key is REACHED at its time, so a push lands on the beat), `cam_float=1` (gentle handheld). `follow_speakers(...)` and
   `punch_on_beats(...)` build keys for dialogue and new props. `TRANSITIONS = 'auto'` picks per join: same place = `match`,
   new place = `push` (left / right alternate), into / out of a card or stage = gold `wipe`, after chapter / title and into the
   ending = `dissolve`; hard cut kept for whips, stamp shakes and very short shots. Override with a shot's `'trans'`
   (`'zoom'` = going deeper). `shots.wide(..., rack=[(t, blur)])` = rack focus: only the room behind the characters softens;
   characters, podiums / desks / tables (set front layer) and text stay sharp (owner QA).
2. **Character motion** (`motion`, `actor`): poses wind up, lean and settle; brows blend; `a.look_at(t, other_or_x)`,
   `a.listen_to(speaker)`, `a.gesture_on(line_id, 'word', 'point' | 'nod' | 'shake', side=1)` (lands ON the word),
   automatic talking hands, question head tilt; eased walk with lean, arm swing, feet locked to the ground, settle step;
   `a.step_times()` for footstep SFX; breathing + weight shift per character. Real people: body language only, never words.
3. **Depth + elements** (`depth`, `foreground`, `ambience`, `flatlib`): `shots.wide(..., depth=True)` - layers move with the
   CAMERA (room 6 %, near props more, foreground most; feet never slide); `fore=[('lamp', dict(x=120))]` soft pieces at the
   lens (`plant railing lamp monitor passerby rope mics mullion`, presets in `foreground.FORE_PRESETS`; one or two per shot,
   passer-by stays small and quick). Light + air layers: `beam`, `flicker`, `sweep` (plus the older `dust`, `steam`...).
   Flat-vector places / background life by their current names: `from engine import flatlib as FL; FL.living()`.
4. **Live graphics** (`live`, switched by `Wd.LIVE`): LED chapter titles with dropping letters + gold glint; text cards with
   gold words that punch in and underline themselves; LED counters with unlit segments, rolling digits, lock flash, glow +
   scanline while holding (always centred); split-flap date tags; swinging tags; charts with a glowing pen tip, popping
   points, counting bars. Shot code does not change. Line charts can show a value on the tip: `fmt=lambda v: f'{v:.1f}%'`
   (call `engine.live.line_chart` directly for that).

QA with the upgrades: `make_video.py qa` now also flags beat GAPS inside a shot and places that come back after 20-60 s away;
`QA_FROZEN=1 make_video.py qa` measures the real picture change (flags > 3.5 s of almost the same picture). Fix every finding.
Chapter titles: plan about 4 s each (`chapter_dur` in the timeline) so the live title has a long readable hold - confirm with the owner.

## Engine upgrade 7: engine3d (owner, 4 Dec 2026) - the camera moves into 3D places
Creative freedom (CLAUDE.md 3f): Claude designs the places, props, hero object and through-object moves itself from its own knowledge - no owner references needed; the locked cast and brand rules stay fixed.
Remotion + three.js picture engine for "flow" scenes (CLAUDE.md 4e): real perspective places, the camera travels through doors,
windows, screens and photos, one hero object, a sound bed that never stops. Our locked cast, paper props, tags, captions and sound
still come from Python via `bridge3d.py`. Read `engine3d/README.md`. A scene = `videos/<slug>/scenes3d/<scene>.py` +
`engine3d/src/scenes/<Scene>.tsx` + a `<Composition>` in `engine3d/src/Root.tsx`. Renders on the owner's PC (`--video-bitrate=24M`).

## Speed

About 8 frames per second per process at 1080p on a laptop-class CPU; shots render in parallel on all cores.
Backgrounds are drawn once per set and cached; only actors and graphics are drawn per frame.
