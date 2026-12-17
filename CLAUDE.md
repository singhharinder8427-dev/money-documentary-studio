# Dirty Dollar - standing instructions (owner's locked workflow, set 21 Nov 2026)

These rules apply to EVERY new video and every time this repo or one of its skills is called. The owner should never
have to repeat them. Details of the look live in `BRAND.md`; the handover is `START_HERE.md`.

## 0. Repo isolation (hard rule)
- The ONLY repository to read-write, commit or push is **`singhharinder8427-dev/money-documentary-v1`** (branch `main`).
- Never touch any other repo (`-google`, `-codex`, `harry-shorts`, `claude-cartoon-engine`, ...), even if attached.
  Exception (owner, 22 Nov 2026): when the owner asks, Claude may READ from `singhharinder8427-dev/money-documentary-v1-codex`
  (read-only clone) to import graphics/code into `money-documentary-v1`. Never write, commit or push to the codex repo.
- Still never save / commit / push without the owner's OK: after every change ask **"save now or later?"**

## 1. FIRST STEP, every time the repo or a skill is called: read everything
**Hard rule (owner, 3 Dec 2026): whenever ANY skill here (`documentary-animator`, `documentary-script`, `thumbnail-prompt`) or
this repo is called, the very first action is to read ALL the files in the repo - every `.md` file in every folder (including
every `videos/*/` and `experiments/*/` doc), every script (`script.md`, `script.json`, `voice_script.md`, `beats.md`, `shots.py`),
all engine and video code, the sound code (`engine/audio.py`, `engine/voices.py`) and the file lists of the asset folders
(`assets/sfx`, `assets/icons`). No skipping, no answering before it is done.**
Before answering anything, read the whole repo so no context has to be repeated. Read, in this order:
1. `START_HERE.md`, `BRAND.md`, `README.md`, this file.
2. Every `.claude/skills/*/SKILL.md` and `documentary-animator/FIXES.md` (owner feedback history 1-55).
3. The engine: `.claude/skills/documentary-animator/make_video.py`, all `engine/*.py` (`core kit cast actor sets looks
   widgets anim shots timeline render audio voices captions`), `engine/sets_src/*.py`, `template/`.
4. Past videos, especially `videos/ponzi-full/` (`script.md`, `script.json`, `shots.py`, `voice_script.md`,
   `sources.md`, `youtube.md`, `thumbnails/make_thumb.py`) and `videos/ponzi-test/`: how the script is written, how
   shots are planned and how clips are handled.
5. The look-development folders (`characters/`, `environments/`, `daytime/`, `branding/`, `type/`) - code and docs only.
Binaries (images, fonts, audio, video) cannot be read as text: list their file names so you know what exists. Then continue; do not summarise all of it back to the owner.

## 2. New project - start by asking (use the question tool, one message)
1. **Script:** "Do you already have a script, should I research and write one, or do you want me to find the idea first?"
2. **Length:** "How long should this video be?" (ask EVERY video; never assume 10 min).
3. **Render:** "Render on your Windows PC or in the cloud?" (ask EVERY new project; asking is not consent to render, see 5).
4. **Language:** "Should the audio be in Hindi or English?" (ask EVERY new project, at topic selection). English = the existing
   pipeline (US audience, this channel). Hindi = the Hindi pipeline, for the owner's separate Hindi-only channel (rule below).

**Hindi videos (standing rule, owner-set 26 Nov 2026):**
- `script.json` gets `"lang": "hi"`. Every line has `say` (the spoken words in Devanagari, natural spoken Hindi, English
  loanwords as people really say them) and `text` (the same line in **Hinglish, Roman script**). `text` drives the captions.
- **All numbers on screen are in English digits and English format** ($1.7 trillion, 24 Nov, 45%) - in captions, cards,
  counters, charts and tags. Never Devanagari digits. Cards, counters, chart labels and name tags stay in English.
- **Captions are Hinglish** (Hindi words in Roman letters mixed with English, e.g. "Ek hi subah mein $1.7 trillion"),
  never Devanagari script.
- **Chapter pages and title cards are Hinglish too** (owner, 26 Nov 2026), not English. Numbers stay English digits.
- Voices: narrator = the owner's ElevenLabs Hindi file (Kokoro `hm_omega` is only the placeholder); dialogue = Kokoro's
  Hindi voices (`voices.py HINDI_VOICES`); pronunciations come from espeak-ng `hi`. Speech check = Whisper
  (`D:\models\faster-whisper-large-v3-turbo`), because Parakeet is English only.
- The search-demand rule applies to Hindi too: check what Indian viewers search (Hindi / Hinglish search terms) and write
  the title, description and thumbnail text in Hinglish.
**Search-demand topics (standing rule, owner-set 24 Nov 2026):** from now on every video is about what people are actively
searching for. When finding or checking an idea, show the owner the search evidence first (Google Trends, YouTube search
suggestions, recent news volume, competitor videos' views) and pick the topic and title wording people actually type.
If the owner has a script: fact-check/adapt it into Template A (`documentary-script` skill). If not: research + write it
with the `documentary-script` skill (3 outlines -> full script -> sources). Wait for the owner to lock the script.

**Native American English (standing rule, owner-set 30 Nov 2026):** every English script, title, chapter title,
thumbnail text and description is written in natural, everyday American English that a US viewer would say out loud -
common words, US spelling and formats, contractions, no British or Indian English phrasing, titles in the words Americans
actually search. Details and word lists: `documentary-script` SKILL.md, "Native American English" and "Titles".
**No wallet chapter - one continuous video (standing rule, owner-set 24 Nov 2026):** NEVER add a separate "your wallet" /
lesson chapter (Template A Ch5, day-print lesson sets, red-flags board). Every video is one continuous story from the first
frame to the last, motion never stops, the viewer never looks away; any money point is woven into the story itself.
This overrides Template A, BRAND.md and the skills wherever they mention Ch5 / the lesson part.

**No spoken dialogue - only the detective speaks (standing rule, owner-set 8 Dec 2026; replaces the 4 Dec "dialogue moments"
rule).** Every video is THE DIRTY DOLLAR FILES: the money detective presents the case to the viewer, in the narrator's voice (4f).
Other characters (analyst, clerk, teacher, police officer, real people...) still appear in the scenes where the facts happen, but they
NEVER speak lines: they "murmur" - mouths moving silently or under a very quiet murmur bed, never words over the narration - with
facial expressions changing and hand gestures that SHOW the fact (the clerk stamps, the officer waves trucks through, the analyst
throws up his hands). Real people's documented quotes appear as paper props or typed cards (3e), not as speech. No Kokoro dialogue
voices, no `"dramatised"` speech lines; `script.json` `"cast"` still lists the 2-4 recurring generic roles who act in the scenes.

## 3. When the script is final: re-read the engine, then plan the assets BEFORE any shot is coded
Re-read `engine/` + `videos/ponzi-full/shots.py` + `FIXES.md` against this script, then tell the owner exactly which new
assets are needed to make the video engaging, and build them first (Claude designs them from its own knowledge, section 3f;
references -> owner approval only when the owner chooses to send references):
- **Characters.** A documentary about a real person needs that person as a 2D character in our brand kit, built from their
  real traits (face cut, hair, facial hair, glasses, build, signature outfit/props), locked in `REAL` in `engine/cast.py`
  and used as the main character in the video AND the thumbnail. Also every role character with their
  trademark attire/props: e.g. a judge in robes with a gavel and court bench, police officer in uniform, teller, reporter.
- **Places.** Every story-specific location the script needs (cafe, shop, airport, police station, bus stand, courtroom,
  office...), in the flat-vector illustration look (rule 3d). Show the current set library so reuse vs new is the owner's choice.
- **Props** the story needs (documents, evidence, signs, vehicles).
The library keeps growing; never reuse the same office/street for every story.

## 3b. Company brand colours (standing rule, owner-set 21 Nov 2026)
Wherever a real company appears (signs, chips, certificates, cards, screens, thumbnails), use that company's **original
logo / brand colours** (e.g. Nvidia green `#76B900`), not our navy/gold swap. This is a second owner-approved exception to the
"no green" rule, next to national flags (see `BRAND.md`). It applies to company-specific elements only; characters, places
and everything else stay in the locked palette. Logos (owner, 22 Nov 2026): for EVERY real company draw a simple, rough 2D version of its logo in our flat style
(e.g. Nvidia = a green eye-like swirl mark + the name), so the company is recognisable at a glance. Draw it fresh in code -
simplified shapes only, never a traced or pixel copy of the real artwork. Check each company's real colours from its official brand page before using them, and list them in
`videos/<name>/sources.md`.

## 3c. Asset library (standing rule, owner-set 22 Nov 2026)
Every approved character, place (office, street, room...), prop, animation or widget is saved in `ASSET_LIBRARY.md` under ONE
clear name with its code key, source video and status, so later videos can reuse it by name. When the owner approves an asset:
lock it in code (`cast.py` / `sets.py` / `props.py` ...) AND add or update its row in `ASSET_LIBRARY.md` in the same step,
then ask "save now or later?". Assets not yet approved are listed as PENDING. At step 3 of every new video, show the library
first so the owner can choose reuse vs new. Never rename or change a LOCKED asset without asking.
Imported codex assets (see the bottom of `ASSET_LIBRARY.md`) are used ONLY when the story needs them, never many at once, and each is
restyled to our print look (with a preview for the owner) the first time it is used.

## 3d. NEW ASSETS: flat-vector illustration look (hard rule, owner: OFFICIAL VIDEO STYLE from 3 Dec 2026)
The channel's video look is the **flat vector + soft shading illustration** style (locked 1 Dec 2026, used for the whole of
"Who's Still Lending America $40 Trillion?"). EVERY new place, office, street, company building, room and prop scene is made in
this look (notes + reference stills: `experiments/style-looks/STYLE_FLAT_VECTOR.md`, `flat_1..4.png`; working code:
`videos/national-debt/flat_sets.py`, `bglife.py`, `nd_props.py`, reachable from any video with `from engine import flatlib`):
1. **Draw the real place as a clean flat illustration with its REAL colours** - same building / layout / mood as the real one
   (reference photos for layout and colours). Clean flat shapes with **soft vertical gradients** (light top, darker bottom),
   **no ink outlines** on places and props, soft drop shadows under objects. Drawn fresh in code - never a traced or pasted
   photo. Company logos as the rough 2D version from rule 3b.
2. **Light and detail:** real light sources glow (lamps, screens, neon, windows, moon) and spill light onto nearby surfaces;
   the **brand vignette** (LOCKED 3 Dec 2026, `engine/brandvig.py`, automatic on every `flat/*` set): the BACKGROUND only fades
   into brand navy `#0B1230` at the edges around the subject, with a soft touch of brand gold `#FCA311` light behind the subject;
   characters, paper props, cards, counters, tags and every graphic stay untouched on top (centre it with `subject=(x, y)` when
   the subject is not the characters); **many small layered details** per place (window mullions + glass reflections, lit
   skyline, book spines, clock ticks, framed licence, brick courses, awning stripes, steam). Night scenes on deep
   navy / indigo / purple skies (`#0B1230` -> `#3A2E6E`, walls `#2E3770`) with warm gold lights (`#FCA311` `#FFC060` `#FFD58A`);
   day scenes for ordinary life (owner, 2 Dec 2026: night + day only - no rain, snow, blossoms or sunset weather).
3. **Colour rule:** places and props keep their real object colours (wood, brick, paper, green trees, green cash). The
   brand rules still govern every GRAPHIC, text and number: gold = money, orange = losses only, no green in graphics (only
   real flags and company logos, rule 3b).
4. **Characters stay EXACTLY as locked** (glossy rectangular heads, thick outlines, `kit.draw_char`); the outlined cast
   popping against outline-free places is the intended look. Add moving background life (people, vehicles, birds, lights).
5. Register the set (pattern: `flat_sets.py` SPECS + `ES._MEM`), show the owner a preview with a character in front, then
   add it to `ASSET_LIBRARY.md` (rule 3c).
**Older looks stay LOCKED and reusable** for existing sets: the Ponzi-era night print, the day print and the real-colour
night look (`looks.real_night`, Nvidia Files / Bitcoin / Ocean Floor sets). New assets use the flat-vector look only
(history flashbacks may still use sepia, 4a). Thumbnails are a separate rule: painted in ChatGPT (section 6).

## 3e. Paper props style (hard rule, owner-locked 3 Dec 2026)
Every paper prop (document, chart card, receipt, note, form, ticket...) is drawn with `engine/paper.py` in its fixed look
(BRAND.md "Paper props"): same colours, papers, fonts, shadow and stamps every time; only words and numbers change per story.
New props are built from its helpers so they match. Scenes with them use the flat-vector places from `videos/national-debt/flat_sets.py`,
not the old print sets. 3D icons only when a shot really needs one. Never change this look without the owner asking.

## 3f. Creative freedom: Claude builds places, props and shot ideas from its own knowledge (owner, 4 Dec 2026)
Owner, after the first engine3d test: "you generated everything with your knowledge - I want this in the system so you can use your
creativity without me limiting it." From now on:
- **No references needed.** Claude designs and builds every new PLACE (rooms, streets, buildings, skylines, cities, vehicles), PROP,
  metaphor object, camera move and through-object hand-over itself, from its own knowledge and research of the real thing (real
  layout, real colours, real landmarks). Claude does NOT wait for the owner to send references or approve each asset first; the
  "references -> owner approves -> lock" step in section 3 applies only when the owner chooses to send references.
- **Claude plans the shots creatively** from the script: picks the hero object, the metaphor objects and how each place hands over
  to the next, aiming for meaning (every move tells the story, FIXES.md 66), not just motion.
- **Still fixed (not part of this freedom):** the locked cast and every real person's character (`engine/cast.py`), BRAND.md colours
  and fonts, paper props (3e), company logo / colour rule (3b), name tags, captions, "watch on mute" (4c), facts from the sources,
  never rendering without consent (5), and asking "save now or later?".
- **Research first, build once (owner, 5 Dec 2026: "search first what it consists of and how it looks, then create something meaningful -
  we don't have time to waste 30 min on one prop").** Before coding ANY place or prop, write its checklist: what the real thing is made
  of and the 5-10 details that make it recognisable at a glance (a US bank = tellers BEHIND glass windows at a counter, a queue rope,
  product posters HOME LOANS / STUDENT LOANS / SAVINGS, NEW ACCOUNTS desks, a vault, ATM, guard; never a departures board). Research the
  real thing when unsure (photos, descriptions, period details). Check the logic: who stands where, what is in front of what, what a
  viewer would expect to see there. Only then build, and check the first still against the checklist before showing the owner.
  **Grounding check on every still (owner, 5 Dec 2026, "make sure nothing is floating"):** every person stands on a floor with a contact
  shadow, every object rests on a surface or hangs from something visible (hook, bracket, rope), nothing intersects or hides inside
  another thing (a door behind a bookshelf), and furniture is complete (a desk has a chair, a bed has a pillow). Fix before showing.
  **Depth order (owner, 5 Dec 2026: "the table is behind the character, looks odd"):** characters are flat images drawn ABOVE the 3D scene, so
  anything that must hide part of a character (a desk or counter he stands/sits behind, a table edge, a rail) goes in the World `front`
  layer (see `BankFront`, `NasaDesk`), never in `scene`; and a character standing near furniture must be nearer to the camera than it, or
  clearly behind it in `front`. Check this on every still with a character.
- **Library:** every place / prop Claude creates goes into `ASSET_LIBRARY.md` straight away with status **CREATED (Claude)**, so any
  video can reuse it. It becomes LOCKED when the owner approves the video it appears in; the owner can veto or ask for changes at any time.

## 3g. Direction first, then plan.md, then shots (EXPERIMENT branch rule, proposed 17 Dec 2026 - NOT approved by the owner yet)
Applies before any shot is coded, after the script is locked (section 3) and next to `beats.md`:
1. **Direction brief** in `script.json` (`"direction": {"event", "conflict", "stakes", "viewer_question"}`): the verified event, the emotional
   conflict, the stakes and the one question the viewer carries. Lines and qualifications the owner supplied stay verbatim; any change
   forced by fact-checking is flagged. No fabricated evidence, nothing the sources do not support.
2. **`videos/<slug>/plan.md`** (template: `.claude/skills/documentary-animator/template/plan.md`): for every major turn (hook, each
   chapter, twist, ending) compare at least FIVE different physical situations, pick the one that reads when muted, carries one
   distinctive detail across scales and earns its ending, and reject misleading metaphors in writing. The metaphor ban list in the
   template (train, paper bird, scale, seated pair, hamster wheel) applies to NEW metaphor choices only; existing toolkit animations stay.
3. **Shots:** open inside an action; plant a clue (`"clues"` in `script.json`: plant, payoff, new meaning); three poses per decision
   (anticipation, commit, reaction); hand each shot to the next through something already moving on screen (name it in the plan);
   gaze leads the gesture, blinks and brows land on decisions; supporting actors get their own goal and a delayed reaction;
   natural colours per location, clue colours protected, no overall amber cast.
**Shot-thinking experiment (owner, 17 Dec 2026):** `experiments/shot-thinking/README.md` is the method (shot cards + baton table of meaningful joins) and
its rules apply ONLY there: cast locked, brand colours dropped, the asset library not read, edited or used. These do not change the locked rules above.
Status: rules only. Engine helpers and QA checks for these are still to be built on this branch; hand-off, auto-zoom and amber-cast
points conflict with locked rules (FIXES 45, brand vignette) and wait for the owner's decision.

## 4. Shot plan (the "Ponzi standard")
Plan the shot list like `videos/ponzi-full`: a hook that starts mid-action, frequent visual changes, a visual beat
(card / counter / stamp / chart / dialogue / place jump) every 20-30 s, moving camera, varied angles (no repeated wides),
story-specific animation (`anim`: hand slams, stamps, newspapers, calendars, police car + spotlight), the red-flags
board in the lesson part, the creative quality check (3 frames per shot, "would adding something make it more
engaging?"). Match the *rhythm and engagement techniques*, not the Ponzi timing or content.
Then ask: **"Do you want the end screen at the end of this video, or skip it?"** (ask EVERY project).
**End screen style is LOCKED (owner, 2 Dec 2026):** 10 s, style A "The Coin" from `branding/end_screens.py` (one video left +
subscribe right, see BRAND.md). Never redesign it per video.
**Name + role tag (standing rule, owner-set 22 Nov 2026):** every time an important character appears (first appearance, and
again when they return after a long gap), show their name and role in a lower-third tag, exactly like the Ponzi video
(`widgets.lower_third(c, name, role, u)`, e.g. `'Charles Ponzi', 'Boston, 1920'`). Real people get their real name and role;
Alice Huang is always tagged "alleged". **Generic dramatised roles get NO tag** (owner, 4 Dec 2026: the "THE <ROLE> - Dramatised"
tags looked lame; the role shows through costume, props and place, and the description carries the "dramatized" note).
Put the tag in each shot's `hud` and record it in the shot hint. Never skip it for a real person and never wait for the owner to ask.

("Shorts" in the owner's point 3 means SHOTS - the shot plan - not YouTube Shorts.)

### 4a. Production rules from The Nvidia Files, Part 3 (28 Nov 2026)

- **Background movement.** Keep outdoor pedestrians on an actual exterior walking surface at the correct scale. In an
  office view, place their path behind the glass and clip it to the window so the figures stay outside the room.
- **Chapter titles.** Lengthen the fully visible hold between the entrance and exit animations. Play each title at
  normal speed and give viewers enough time to read the whole title, including longer titles.
  **Hard minimum (owner, 8 Dec 2026, after GTA 6):** the title stays FULLY visible and still (after the entrance, before the
  exit) for at least **2.5 s**, longer for long titles. The narration keeps running under it with no pause (the GTA 6 audio
  flow is the standard). GTA 6's `chap(d=2.0)` held the full title only ~1.1 s; from the next video use a total card time of
  about 3.5 s (0.6 s in + 2.5 s hold + 0.4 s out).
- **Visual variety.** Use each story background composition and graphic element for one beat. Change the main visual
  every 3 to 3.5 seconds. Break longer lines into distinct, script-relevant visual beats and plan enough scenes, props,
  diagrams, documents, or character reactions to show what each line describes.
- **Text and graphic stages (owner, 30 Nov 2026).** Never put text cards, counters and diagrams on the same background
  again and again. Type them INSIDE a story object that fits the line, using `engine/stages.py`: `desk`, `cork`, `board`,
  `monitor`, `phone`, `blur` (the scene's own set behind a frosted card), plus the old `framed` navy stage and the `black` card,
  each used sparingly. Counters go on screens and in props (`panel=False`). The same stage must not return within about
  60 seconds; `make_video.py qa` lists repeats in `out/qa_stages.txt`. Fix them all before asking to render.
- **Kill repetition: visual beats (owner, 30 Nov 2026, from the "$40 Trillion" competitor study,
  `research/competitor-style/erase_40_trillion_analysis.md`).**
  1. **Beats plan before any shot code:** run `make_video.py beats` -> `beats.md` (beats each line needs, key words, money,
     dates, matching library assets, metaphor callbacks). Fill every beat slot (what NEW element appears, on which word),
     then code `shots.py` from it. A set may stay for several lines while a new element arrives about every 3 s. Each shot
     lists its beat times in `'beats': [...]`; `make_video.py qa` writes thin shots to `out/qa_beats.txt` - fix them all.
  2. **Metaphor objects:** each video picks 3-5 physical objects for its abstract ideas (e.g. the seized coins = a gold coin
     mountain behind a vault door), listed in `script.json` `"metaphors"`, built as props at step 3, owner-approved.
  3. **Labels and date tags:** small `widgets.tag` labels on story props; `widgets.date_tag` (top-right, in the hud) on every
     time jump.
  4. **Callbacks:** every metaphor object comes back later in a changed state (pile smaller, door shut); `beats.md` flags them.
  5. **Section moods:** day look (`day/*` sets) for ordinary-life scenes, sepia (`shots.sepia(draw)`) for history
     flashbacks; everything else stays in the flat-vector illustration look (3d). No host character, except the money detective (4f).
- **Digital counters.** Center the rendered orange digits horizontally and vertically inside the border. Keep visible
  padding around the full value, including signs and symbols, throughout the count and at the final value.
- **Character acting.** Match facial expressions and body language to each spoken line and update them as the emotion
  shifts. Time subtle movements such as a hand raise, head turn, or change of posture to the dialogue and reactions.

## 4c. "Watch on mute" - every picture must explain itself (hard rule, owner-set 3 Dec 2026)
From the owner's review of the national-debt video ("animation everywhere, but no logic in most scenes"). A viewer with the
sound OFF must understand what is happening, what each number means and how it connects to the scene before. Movement is not
enough; every visual has to SHOW what the line says, at the moment it is said.
1. **Fast opening.** First 6 s: something new every 1-1.5 s. Until 0:20 no place (set) stays on screen longer than 3 s.
   Every key word (date, amount, place, action) gets its own picture on that word.
2. **One idea per frame.** Never stack counter + date + amount + moving set pieces in one frame. Show them one after another
   (calendar flips -> line rises -> counter runs). Never the same number twice in one frame.
3. **A number never floats.** Every amount sits on the thing it belongs to (a bill in a person's hand, a bond, a check, a chart,
   a pile of cash, a meter). Ask "what is this number OF?" and show that. ($117K "per person" goes on a person, not on shop signs.)
4. **Mute line per beat.** In `beats.md` every beat gets "muted, the viewer understands ___", filled from the picture alone.
   If it can't be filled, redesign the beat before coding. A picture shows who / what + what happens + the result.
5. **No odd labels.** Tags only name story things a viewer needs, in plain words; never label my own metaphor or a technical
   idea (no "ROLLOVER" tag on a revolving door).
6. **Scenes connect.** Each scene follows from the one before (cause -> effect): the same object, a character's reaction or the
   money moving carries over. A metaphor must show the relation itself (debt "coming due" = IOUs stamped DUE landing on a desk
   while a calendar flips; not a safe in an empty room with a number on navy).
7. **Counters fit.** `widgets.counter` centres the value on its real ink with clear padding; a counter on the shot's own screen
   or frame gets `box=(l, t, r, b)` so it centres and fits there.
`make_video.py qa` enforces 1 and 7 (`out/qa_beats.txt`: SLOW OPENING, SLOW HOOK, COUNTER NO BOX); 2-6 are checked by eye
with the sound off (QA_CHECKLIST section 0). Fix everything before asking to render.

## 4e. The 3D engine and the "flow" style (owner, 4 Dec 2026 - from the "MEGASPEED" competitor study)
The owner's 5 points: (1) the camera moves INTO real 3D places, (2) one continuous action - every place hands over to the next
THROUGH an object (door, window, screen, photo, beam; the owner's favourite), (3) one hero object per video that keeps coming
back changed, (4) simpler frames - the camera does the work, (5) sound never stops (music + room / city beds, -14 LUFS).
Built as `engine3d` (Remotion + three.js, `.claude/skills/documentary-animator/engine3d/README.md`) + `bridge3d.py` (our locked cast,
paper props, tags, captions and sound come from the Python engine; characters are never redrawn). Owner choices (4 Dec 2026):
Remotion + 3D, final renders on the Windows PC, cloud check stills allowed while building. **Rules loosened for engine3d scenes
(owner: "yes, loosen them"):** a camera move or the continuing action counts as the "new thing" (the 3 s element rule and the beat
checker apply to the 2D engine only); tags only where a viewer truly needs a name; text stages are not required. Name + role tags,
"watch on mute" (4c) and the brand / colour / paper rules stay. STATUS: first test = the Jho Low hook (n001-n008); owner: "mind blowing", fixes in FIXES.md 66. Places and props are Claude's own designs (3f).

## 4f. The money detective - the channel's brand character (owner, 8 Dec 2026)
Owner: "I need someone getting to conclusions during the video, like a fixed character to use as brand identity." This replaces the
old "no host character" decision.
- **Who:** cast `detective`, LOCKED 8 Dec 2026 (`engine/cast.py` BRAND_CAST, preview `characters/detective_A1_black.png`): matte black
  belted trench coat, brown fedora with the brand-gold band, black square glasses, navy tie; props `kit.magnifier()` (gold rim) and
  `kit.notebook()`. Always `hat=True`. Never restyle him; rim light in dark night scenes so the black coat never sinks into navy.
- **When:** key moments only, about 6-10 per video: the hook (opens the case), the end of each chapter (draws the conclusion: what it
  means, where the money went), and the ending ("case closed"). The story scenes stay as they are.
- **How:** he stands IN the scene where the fact happens (beside the evidence, the vault door, the receipt), never as a commentator in
  front of a board. He acts: points at the evidence, checks his notebook, raises the magnifier. "Watch on mute" applies: his gesture
  points at what the line is about.
- **Voice:** the narrator IS him (the owner's ElevenLabs narrator voice, no separate voice): the whole video is the detective showing us
  the case. Narration lines spoken while he is on screen are marked `"detective": true` in `script.json`; his mouth follows the
  narration (`kit.mouth_track`). His on-screen lines are short, plain conclusions (one sentence).
- **Format, THE DIRTY DOLLAR FILES (owner, 8 Dec 2026; study `research/CHANNEL_FORMAT_STUDY.md`):** fixed opening = a case file slides
  onto a desk with its stamp + "Let's follow the money."; chapters are case-file tabs ("EXHIBIT 1: ..."); a recurring evidence board
  (one exhibit pinned per chapter with red string) where he draws each chapter's conclusion; fixed ending = one-sentence verdict + red
  CASE CLOSED stamp, then the end screen. Catchphrases: "Follow the money." / "Case closed."
- **Emotions:** `characters/detective_emotions.py` `EMOTIONS` (happy, laughing, sad, angry, arrogant, shocked, scared, confused, thinking,
  suspicious, disgusted, case closed) - pass them to `kit.draw_char`; match the emotion to the line.
- **No name tag** (brand character, not a story person).
- First used in the video after GTA 6; the GTA 6 video stays as it is.

## 4b. Quality check BEFORE any render (hard rule, owner-set 22 Nov 2026)
After the shots are coded and before asking to render: run `make_video.py qa` (3 frames per shot, real camera), review every sheet against SKILL.md step 5, fix, re-check changed shots, and tell the owner what was found.
**How:** follow `QA_CHECKLIST.md` EVERY time (owner's standard, 22 Nov 2026): picture matches the line, props held / grounded, faces match
the emotion, every movement has a sound, stamps gold, no overflow, no repeated backdrops, new props built properly, speech-to-text on
every clip. Log findings as a numbered list, fix all, re-check. After a render, repeat it on frames from the finished video. The QA stills are part of the owner's standing workflow; the video render still needs consent.

## 4d. Visual QA Checklist (owner, 4 Dec 2026 - "Full fix pass + permanent QA upgrade") - before ANY render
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
- M6 (dialogue is retired 8 Dec 2026 - only the detective speaks) silent reactions: one shared set where the fact happens, the speakers busy with the scene's action (no commentators), the camera
  moves between them (shot / reverse-shot, over-the-shoulder, from behind, a hand in frame, split screen for a call), no slide /
  swipe / wipe between speakers, the listener reacts; a name tag only for a real person (generic roles: none)
- M7 first / last 10 frames of every shot: no stray light, flash or half-drawn element
**Layout probe (automatic on every QA still, owner 4 Dec 2026):** `make_video.py qa` re-draws every tag, name tag, stamp, counter,
prop, typed text and character onto masks with the real camera and writes `out/qa_layout.txt`: FACE COVERED, TAG HIDDEN, TAGS OVERLAP,
PROPS PILE UP, PROPS OVERLAP, COVERS TEXT, CUT AT EDGE, UNDER CAPTION, SCALE OFF (a car, bus, piece of furniture or person far too big or small next to a person
at the same depth, measured against real heights; cars painted into a set are listed in `layout_probe.BAKED`), plus `out/qa_layout_N.jpg` (each flagged frame with the items boxed in red). A finding that is the design goes in `shots.py` `QA_OK` with a reason. Every finding is fixed and the changed shots re-checked
(`QA_ONLY=...`) BEFORE the sheets go to the owner; the owner never has to point out one of these. Then review the sheets by eye for what a
probe cannot judge (picture matches the line, props grounded on a surface, scale, emotion) and fix those too - never leave a flaw "for the owner's call".
Generic silhouette people never have faces; a real person is always their locked cast character.
Details and the full list of rules behind it: `QA_CHECKLIST.md` (same section), `SCALE_REFERENCE.md`, `qa/<name>-issue-log.md`.

## 5. Never render without consent
- Never start ANY render (video, YouTube Shorts, stills, contact sheets, test frames) without the owner's explicit OK
  for that render. Build assets and shot code first, then ask.
- The PC/cloud answer from step 2 decides where; confirm it again at the moment of asking to render.

## 6. Thumbnails (final stage)
When the video is finished, ask the owner for **reference thumbnails**, then deliver **3 different variations** as
thorough, ready-to-use prompts (the `thumbnail-prompt` skill): brand kit applied (palette, character style, Alfa Slab
headline), the real characters/props/places of THIS video, composition engineered for click-through. Claude knows the
whole script and shot plan, so each prompt is specific and truthful. Say which to test first and why.

## 7. Working style
- Owner is not a developer: PowerShell commands one per code block, step by step. Owner is in India (IST).
- Listen first when feedback comes; collect the full list before changing anything. Keep usage low.
- The owner may give instructions in Hindi. Reply in English and save project notes, documentation, and other repository updates in English.
