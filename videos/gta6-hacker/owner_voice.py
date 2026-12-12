"""Owner's ElevenLabs narration -> tightened narration + real word times, for "The GTA 6 Hacker" (9 Dec 2026).
   python3 owner_voice.py               (run from videos/gta6-hacker)
In:  audio/src_1.mp3 .. src_4.mp3      the owner's 4 ElevenLabs files in script order (ElevenLabs 13:02, 13:03, 13:07, 13:08)
Out: audio/narration.wav               every pause longer than 0.15 s cut to 0.12 s (no pauses, GTA 6 standard, FIXES 75);
                                       the 3 holds marked in voice_script.md (n063, n102, n120) keep 0.4 s
     timing.json                       {"lines": {id: {t0, dur}}, "words": [[word, start, end], ...]} in VIDEO time (voice starts at OFFSET)
     qa/gta6-hacker-narration-report.md   pauses before / after, speech-to-text check against the script
Words are never sped up or stretched: only silence is removed (10 ms fades, no clicks). Uses the GTA 6 video's tighten / align
(videos/gta6-one-day/make_narration.py). The .wav is not saved in git: re-run to rebuild it from the src mp3s."""
import sys, json, pathlib
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / 'videos' / 'gta6-one-day'))
import make_narration as MN                                     # tighten / align / load / save (no side effects on import)
from engine import voices as Vc

SR, OFFSET, KEEP = MN.SR, 0.4, MN.KEEP
HOLD = 0.4; HOLDS = ('n063', 'n102', 'n120')                     # voice_script.md "*(hold)*" lines
AUD = HERE / 'audio'; S = json.loads((HERE / 'script.json').read_text(encoding='utf-8'))
LINES = [(l['id'], l['text']) for l in S['lines']]

if __name__ == '__main__':
    raw = [MN.load(AUD / f'src_{i}.mp3') for i in range(1, 5)]
    tight = []; before = []
    for y in raw:
        t, b = MN.tighten(y); tight.append(t); before += b
    full = np.concatenate(sum(([t, np.zeros(int(KEEP * SR), np.float32)] for t in tight), [])[:-1])
    tmp = AUD / '_full_tight.wav'; MN.save(tmp, full)
    Vc.WHISPER = 'small.en'; Vc.LANG = 'en'
    heard = Vc.words_with_times(str(tmp))
    # voice fixes (owner, 10 Dec: "change them later during mixing"): cut the extra words the voice added - "Lapsus [dollars]" (the $ read aloud, n010 + n025)
    # and the stray "[Bill]" after "bail" (n029). The other 4 flagged words are checked against the words heard (qa/gta6-hacker-voice-flags.md).
    norm = lambda w: ''.join(ch for ch in w.lower() if ch.isalpha())
    spans = [(heard[i][1], heard[i][2]) for i in range(1, len(heard))
             if (norm(heard[i][0]) in ('dollar', 'dollars') and norm(heard[i - 1][0]).startswith('laps')) or (norm(heard[i][0]) == 'bill' and norm(heard[i - 1][0]) == 'bail')]
    for s0, e0 in sorted(spans, reverse=True):
        a_, b_ = int(max(0, s0 - .015) * SR), int((e0 + .01) * SR); fade = np.linspace(1, 0, 240); fi = np.linspace(0, 1, 240)
        full = np.concatenate([full[:a_ - 240], full[a_ - 240:a_] * fade + full[b_:b_ + 240] * fi, full[b_ + 240:]])
        print(f'voice fix: cut {e0 - s0 + .025:.2f} s at {s0:.2f} s')
    if spans: MN.save(tmp, full); heard = Vc.words_with_times(str(tmp))
    tmp.unlink()
    words = [(lid, w) for lid, tx in LINES for w in tx.split()]
    times, holes = MN.align([w for _, w in words], heard)
    times = [list(t) for t in times]
    # the holds: open the gap after each held line to HOLD seconds (the last line just gets a HOLD tail)
    for lid in HOLDS:
        k = max(i for i, (l, _) in enumerate(words) if l == lid)
        if k + 1 < len(words):
            at = int((times[k][1] + times[k + 1][0]) / 2 * SR); add = HOLD - max(KEEP, times[k + 1][0] - times[k][1])
            if add > 0:
                full = np.concatenate([full[:at], np.zeros(int(add * SR), np.float32), full[at:]])
                for t in times[k + 1:]: t[0] += add; t[1] += add
    end = int(min(times[-1][1] + HOLD, len(full) / SR) * SR); full = full[:end]
    MN.save(AUD / 'narration.wav', full)
    lines = {}; out_words = []
    for (lid, w), (s, e) in zip(words, times):
        out_words.append([w, round(s + OFFSET, 3), round(e + OFFSET, 3)])
        L = lines.setdefault(lid, [s + OFFSET, e + OFFSET]); L[1] = e + OFFSET
    tim = dict(source='owner ElevenLabs narration (Alex), pauses tightened (owner_voice.py)', offset=OFFSET,
               lines={k: dict(t0=round(a, 3), dur=round(b - a, 3)) for k, (a, b) in lines.items()}, words=out_words)
    (HERE / 'timing.json').write_text(json.dumps(tim, indent=0), encoding='utf-8')
    after = MN.gaps(full)
    rawdur = sum(len(y) for y in raw) / SR; newdur = len(full) / SR
    big = [(w, d) for w, d in holes if len(w) > 6 or d > 3]
    rep = ['# GTA 6 Hacker - narration report (owner_voice.py)', '',
           f'- Source: 4 ElevenLabs files, {rawdur:.1f} s in total. After tightening: {newdur:.1f} s ({newdur / 60:.2f} min).',
           f'- Pauses before: {len(before)} longer than {MN.MAX_GAP} s, {sum(before):.1f} s in all, longest {max(before):.2f} s, {sum(x > .35 for x in before)} longer than 0.35 s.',
           f'- Pauses after: at most {KEEP} s except the holds ({", ".join(HOLDS)} = {HOLD} s); measured: {len(after)} gaps of 0.12 s or more, longest {max(after, default=0):.2f} s, {sum(x > .35 for x in after)} longer than 0.35 s.',
           f'- Pace: {len(out_words)} words in {(out_words[-1][2] - out_words[0][1]):.1f} s = {len(out_words) / (out_words[-1][2] - out_words[0][1]) * 60:.0f} words a minute.',
           f'- Speech-to-text: {len(heard)} words heard; {sum(len(w) for w, _ in holes)} script words timed from their neighbours (numbers heard as digits, names).',
           '- Words timed from neighbours: ' + ('; '.join(f'"{" ".join(w)}"' for w, _ in holes) or 'none'),
           '- Gaps that need a listen (more than 6 words or 3 s not matched): ' + ('none' if not big else '; '.join(f'"{" ".join(w)}" ({d} s)' for w, d in big)), '',
           '| Line | Start (video s) | Length s |', '|---|---|---|'] + [f'| {k} | {v["t0"]:.2f} | {v["dur"]:.2f} |' for k, v in tim['lines'].items()]
    (REPO / 'qa' / 'gta6-hacker-narration-report.md').write_text('\n'.join(rep) + '\n', encoding='utf-8')
    print('\n'.join(rep[2:10]))
