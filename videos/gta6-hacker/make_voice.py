"""30 s test: PLACEHOLDER narration with Kokoro (owner, 8 Dec 2026: "use kokoro for 30 sec voice gen") -> no pauses.
   python3 make_voice.py            (run from videos/gta6-hacker)
Out: audio/narration.wav  every line synthesized with one calm US male Kokoro voice, joined with 0.12 s gaps,
                          every silence longer than 0.15 s cut to 0.12 s (same rule as the GTA 6 video)
     timing.json          {"lines": {id: {t0, dur}}, "words": [[w, start, end]]} in VIDEO time (voice starts at OFFSET)
When the owner's ElevenLabs file arrives (audio/src_1.mp3), it replaces this voice (same timing.json format)."""
import sys, json, re, pathlib, os
import numpy as np
HERE = pathlib.Path(__file__).resolve().parent; REPO = HERE.parents[1]
sys.path.insert(0, str(REPO / 'videos' / 'gta6-one-day')); sys.path.insert(0, str(REPO / '.claude' / 'skills' / 'documentary-animator'))
from engine import voices as Vc
import make_narration as MN                                     # tighten / align / save from the GTA 6 pipeline

VOICE, SPEED = os.environ.get('HK_VOICE', 'am_michael'), float(os.environ.get('HK_SPEED', '1.05'))
OFFSET = .4; SR = MN.SR
S = json.loads((HERE / 'script.json').read_text(encoding='utf-8')); LINES = [(l['id'], l['text']) for l in S['lines']]

if __name__ == '__main__':
    os.chdir(HERE); (HERE / 'audio').mkdir(exist_ok=True)
    PREP = {lid: Vc.prepare_text(tx.replace('Lapsus$', 'Lapsus')) for lid, tx in LINES}   # writes lex_extra.txt BEFORE Kokoro loads its dictionary
    tts = Vc.kokoro(); parts = []
    for lid, tx in LINES:
        a = tts.generate(PREP[lid], sid=Vc.KOKORO_IDS[VOICE], speed=SPEED)
        y = np.array(a.samples, np.float32); idx = np.where(np.abs(y) > .012 * np.abs(y).max())[0]; y = y[max(idx[0] - 200, 0): idx[-1] + 800]
        y = np.interp(np.arange(0, len(y), a.sample_rate / SR), np.arange(len(y)), y).astype(np.float32)
        t, _ = MN.tighten(y); parts += [t, np.zeros(int(MN.KEEP * SR), np.float32)]
    full = np.concatenate(parts[:-1]); MN.save(HERE / 'audio' / 'narration.wav', full)
    Vc.WHISPER = 'small.en'; Vc.LANG = 'en'
    heard = Vc.words_with_times(str(HERE / 'audio' / 'narration.wav'))
    words = [(lid, w) for lid, tx in LINES for w in tx.split()]
    times, holes = MN.align([w for _, w in words], heard)
    lines = {}; out = []
    for (lid, w), (s, e) in zip(words, times):
        out.append([w, round(s + OFFSET, 3), round(e + OFFSET, 3)])
        L = lines.setdefault(lid, [s + OFFSET, e + OFFSET]); L[1] = e + OFFSET
    tim = dict(source=f'Kokoro {VOICE} placeholder, pauses tightened (make_voice.py)', offset=OFFSET,
               lines={k: dict(t0=round(a, 3), dur=round(b - a, 3)) for k, (a, b) in lines.items()}, words=out)
    (HERE / 'timing.json').write_text(json.dumps(tim, indent=0), encoding='utf-8')
    print(f'voice {len(full) / SR:.2f} s; heard: {" ".join(w for w, _, _ in heard)}')
    print('timed from neighbours:', holes or 'none')
