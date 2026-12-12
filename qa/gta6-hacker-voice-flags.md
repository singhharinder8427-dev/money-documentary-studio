# GTA 6 Hacker - voice words to fix at mixing (flagged 10 Dec 2026, owner: "change them later during mixing")

Speech-to-text heard these spots differently from the script (`owner_voice.py`, ElevenLabs "Alex").
Listening file: `videos/gta6-hacker/audio/listen_check.mp3` (one beep before each clip, in this order).
Times are video seconds in the current `timing.json`.

| # | Line | Script | Heard | Video time | Likely fix |
|---|---|---|---|---|---|
| 1 | n010 | calls itself **Lapsus$** | "Lapsus dollars" | 30.4 s | re-generate the line with "Lapsus" (the $ was read aloud) |
| 2 | n025 | in the **Lapsus$** case | "Lapsus dollar" | 91.6 s | re-generate with "Lapsus" |
| 3 | n029 | Out on **bail**. Watched by police | "bail bill" (an extra word?) | 106.6 s | listen; cut the extra word if it is there |
| 4 | n032 | Uber's staff **open** their work chat | "opened" | 117.9 s | listen; probably fine |
| 5 | n046 | A woman in the **lead** | "league" | 165.6 s | listen; probably a mishearing |
| 6 | n052 | Four days after the **leak** | "league" | 187.8 s | listen; probably a mishearing |
| 7 | n111 | So who really **paid**? | "pay" | 402.2 s | listen; probably fine |

When the fixed clips arrive: splice them into `audio/src_N.mp3` (or add `audio/fix_*.mp3`), re-run `python3 owner_voice.py`, then
re-check the shot times (`make_shot_plan.py`); every shot follows the new word times automatically.
