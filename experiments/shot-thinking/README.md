# Shot-thinking experiment (branch `claude/direction-workflow-experiment-*`, started 17 Dec 2026)

Goal: the THINKING that happens before any shot is coded - every shot planned so that each join to the next one means something.
This folder is method + worked example only. No engine code, no render.

## Experiment rules (owner, 17 Dec 2026) - apply ONLY inside this experiment
1. **Cast locked.** The existing characters (`engine/cast.py`, drawn by `kit.draw_char`) may be used exactly as they are. Never restyle one.
2. **Brand colours dropped.** No navy / gold / orange requirement, no brand vignette, no gold light behind the subject, no "gold = money".
   Every location gets its own natural colours; one CLUE colour per video is protected and never washed over by grade, fog or light.
   No overall tint (no amber or navy cast). The locked cast stays as drawn.
3. **Asset library off limits.** Do not open, edit or add to `ASSET_LIBRARY.md`. Do not use any place, prop, animation, widget or
   stock sound listed there (no `flatlib`, `flat/*`, `night/*`, `day/*`, `engine/paper.py` props, `anim.*`, `assets/icons`, `assets/sfx`).
   Everything a shot needs is invented for that shot, from the thinking below. Nothing made here is added to the library.
4. **Think first, code later.** Nothing is coded until every shot card and every join in the baton table passes the checks below and the owner has read them.
5. The facts, proven-vs-alleged wording and "watch on mute" still apply (they are about truth, not style).

## Step 0 of every plan: make sense of every animation (the core of this experiment)
Before a single shot card is written, every major turn (a moment where the viewer's belief changes: hook, each chapter's key idea, the twist, the ending)
gets a SENSE CHECK, written in `plan.md` using `ANIMATION_SENSE_TEMPLATE.md`. Worked generic example: `EXAMPLE_sense_check.md` (an invented
illustration of the method, not tied to any video).
1. **Compare at least five different physical situations** that could carry the idea (different objects, places and actions - not five versions of one).
2. **Pick the one that passes all four tests:**
   - *Mute test:* with the sound off, a stranger says in one sentence what the situation shows and what it means, and it is the idea we want.
   - *Scale test:* it carries ONE distinctive detail (a shape, a mark, a bent part, a colour) that can be drawn at three scales - in hand, in the room, in the
     wider world - so the same picture grows with the story instead of being swapped for a new one.
   - *Ending test:* the situation has its own natural last moment, and that moment IS the story's ending or turn (it is earned, not bolted on).
   - *Mechanism test:* each visible part maps one-to-one to a real part of the story (who, what moves, what runs out). If a part has no counterpart, cut it.
3. **Reject misleading metaphors in writing.** Ask "what would a viewer wrongly conclude?" about size (proportion), cause (who did it), intent (accident or
   deliberate), speed (sudden or slow) and morality (who is the victim). If the wrong conclusion is not supported by the sources, the candidate is out.
   Overused or banned pictures (train, paper bird, scale, seated pair, hamster wheel) are out for new choices.
4. **Every animation in the shot plan carries a sense line:** "shows ___ because ___; muted, the viewer concludes ___". No sense line, no animation.

## How a shot gets planned (in this order)
**A. The turns.** The winners of Step 0 become the spine; each turn's picked situation is built from its one distinctive detail, shown at scale 1, 2 and 3 across the shots of that turn.
**B. The shot card** (one per shot, `SHOT_CARD_TEMPLATE.md`):
1. *What must the viewer understand, muted?* One sentence.
2. *What does the viewer want to see next?* The shot answers it, or deliberately withholds it.
3. *Three candidate pictures* (what moves, who looks at what). Pick one, write why the others lose.
4. *First frame* = inherited from the previous shot's exit (never a fresh establishing view by default). *Last frame* = chosen to hand over.
5. *Action in verbs.* Who does what, in which order: gaze first, then the gesture; the blink and brow land on the decision.
   Decisions get three poses: anticipation, commit, reaction. Supporting actors get their own goal and a delayed reaction (seconds).
6. *Where the camera is and why it moves.* A move needs a reason in the picture (a gaze, a falling object, a pulled string). No decorative push-ins.
7. *Colour plan.* Natural palette of this place; where the clue colour appears.
8. *Sound that leads.* What is heard before the join, so the ear arrives first.
**C. The join** (one row per join in the baton table). Name the CARRIER: something already moving on screen when the shot ends.
Kinds of meaningful join (pick by what the story says there, not by variety for its own sake):
- **match on action**: the same gesture continues in a new place or person (a grab becomes a flip)
- **match on shape / colour / position**: a red ring becomes a red beacon at the same spot on the screen
- **scale hop**: a small object's detail opens into its large consequence (a stamp mark into a tower light)
- **gaze hand-off**: a character looks off-frame, the next shot shows what they see
- **object travels**: the thing itself moves between places (a banknote, a string, a torn ticket)
- **passing-lens cover**: something already crossing the lens hides the cut
- **changed state**: the same object returns altered (the vault, slack string) and that IS the time or consequence jump
- **sound bridge**: the sound of the next place begins under the end of this one
**D. Join tests** (all must pass; otherwise redesign):
1. *Swap test:* if a plain cut or dissolve would lose nothing, the join is generic - redesign it.
2. *Says-something test:* write what the join says in 6 words or fewer ("the ticket money became the tower light").
3. *No false claim:* the join must not imply a cause the sources do not support (parallel or chronological joins stay neutral).
4. *Variety:* no carrier kind twice in a row; at least two joins in every five are object-travels or changed-state.
5. *Mute test:* with sound off, the eye can follow the carrier across the cut.
**E. The chain.** Read the baton table top to bottom: does the carried detail (clue colour / object) build, and does the last shot answer the first?
