# Directing a new shot with Astra 1+3

Adapted from [Astra direction](https://github.com/singhharinder8427-dev/astra-1plus3/blob/main/engine/Direction.md)
and the [migration study](https://github.com/singhharinder8427-dev/astra-1plus3/blob/main/studies/migration/Planner.md).
The coding assistant or human director supplies original staging. Python records and checks the board.
Use Studio's approved detective, cast, production renderer, narration rules, approval steps and File 07 finish.
Use this method for standalone studies too. A still can show the decisive instant of a planned event.

## Decide what changes before choosing a set

Read the script and sources. Preserve narration unless adaptation was requested. Mark every significant
change of meaning. One turn can span several lines and several shots. In the video folder run
`python ../../.claude/skills/documentary-animator/make_video.py beats n001 n004` with the actual first
line ID of each turn in order. Omit IDs for a single turn. This creates direction.json without rendering.
Group or split turns by moving intact source rows. Keep all rows in order, including silent lines.

1. Complete claim, possible false inference, stakes, audience question, ordinary state and change.
   Separate documented events, illustrative amounts and invented staging. Treat earlier shot hints as suggestions.
2. Develop five physical options. Vary at least two of object, setting and action between each pair.
   Give each a consequence. Assess accuracy, readability without words, a recognizable detail across
   scales and the ending's connection to what follows. Discard options that imply an unsupported fact.
3. Set chosen to 1 through 5. Give the reason, the clue and its payoff. For a question, design the
   ending first. Now choose or build the assets the action needs. Keep the normal owner review.
4. Duplicate the shot card as needed. Include titles and ending shots in build order. For each card
   specify the spoken or physical cue, opening pose, change and consequence. Describe gaze, hand contact,
   reaction delay and each extra's job. For an empty room explain what replaces a human reaction.
   Track the clue's screen position from start to finish. Stage near, middle and distant motion,
   one still anchor, the light source, camera path, sound cause and purposeful silence. Link the last
   movement, look or sound to the next shot or justify a cut. Write what each beat communicates muted.
5. Time against performed narration and timeline markers. Include holds and gaps. At 30 fps, round each
   cumulative boundary and subtract the preceding rounded boundary for frames. Beats are interior
   frame offsets from the shot start, e.g. [36, 78]. Use [] for no interior change. Keep Studio's pacing
   checks. Use reactions within an event where appropriate. Never estimate final timing from word count.
6. Run `make_video.py beats` again without IDs. Review beats.md with the owner before coding.
   If a manual beats.md exists, the output is astra-beats.md. Edit direction.json and regenerate.
   In shots.py implement each function as a named draw(c, t) callback. Set beats in seconds.
   On the shot performing the chosen action, include its exact action text, for example
   `dict(draw=break_seal, dur=3.0, beats=[1.2], action="Break the seal")`.
   Use named wrappers for library draws. Changing a selection must change the actual staging.

## Example of a decision

Illustrative line: “The deposit arrived after the rent was due.” The question is why a payment failed.
A stalled lift suggests a breakdown. A traffic jam invents a cause. A race between envelopes implies
postal delay. A closing shop shutter suggests a missed opening time. A bank ledger can show the rent
debit failing just before the deposit posts without guessing why the money was late. Select the ledger.
Hold the balance column still. Follow the detective's fingertip from the failed debit to the later deposit.
Let the second entry change the balance while the failed row stays visible. Carry the failure mark into
the next shot. Do not imply that the bank automatically retried rent.

## Check the implementation

The shared shot builder checks source coverage, choices, selected action labels, callback names, order,
timing and beats. Existing episode folders retain their old builds until a board is added. These checks
cannot judge the images. With render consent inspect the ordinary state, change and result, plus both
sides of each cut. Review muted, audio alone and at phone size. Ask a fresh viewer what changed and
which detail revealed it when possible. Record actual observations, fixes and files run in the QA notes.
Follow SCENE_QUALITY.md and QA_CHECKLIST.md. Never report an unperformed review as passed.
