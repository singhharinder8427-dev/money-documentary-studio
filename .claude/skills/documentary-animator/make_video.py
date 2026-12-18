"""Runner for one video. Usage (from the video's folder, e.g. videos/<slug>/):
   python <skill>/make_video.py voices   # Kokoro character lines + cut the ElevenLabs narration into line clips
   python <skill>/make_video.py stills   # contact sheet of the busiest frames -> check before the long render
   python <skill>/make_video.py beats    # BEFORE coding shots: Astra 1+3 direction.json -> beats.md (see DIRECTION.md)
   python <skill>/make_video.py qa       # MANDATORY creative quality check: 3 frames per shot (start/mid/end) -> out/qa_sheet_N.jpg
   python <skill>/make_video.py render   # ASK THE OWNER FIRST: PC or cloud? Renders every shot (parallel)
   python <skill>/make_video.py audio    # voices + code music by mood + SFX, ducked, -14 LUFS
   python <skill>/make_video.py final    # join shots + mux audio -> out/final.mp4, frame sheet
   python <skill>/make_video.py check    # speech-to-text of the final mix vs the script
The video folder holds: script.json (documentary-script skill), narration.wav/mp3 (owner's ElevenLabs file, narrator
lines only, in script order), shots.py (written per video from template/shots.py: def build(tl) -> list of shots)."""
import os, sys, json, glob, pathlib, importlib.util
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent)); sys.stdout.reconfigure(encoding='utf-8', errors='replace')   # Hindi words in messages
from engine import direction

# Directing works before voice recording and without graphics/audio dependencies.
if __name__ == '__main__' and sys.argv[1:2] == ['beats']:
    folder = pathlib.Path.cwd()
    try:
        direction.plan(folder, json.loads((folder / 'script.json').read_text(encoding='utf-8')), sys.argv[2:])
    except (ValueError, OSError, KeyError) as exc:
        sys.exit(f'Direction: {exc}')
    sys.exit(0)

import numpy as np, soundfile as sf
from engine import render, audio as A, timeline as T

V = pathlib.Path.cwd(); OUT = V / 'out'; VO = V / os.environ.get('VOICES_DIR', 'voices'); OUT.mkdir(exist_ok=True); VO.mkdir(exist_ok=True)   # VOICES_DIR=voices_estimate: QA on estimated line lengths before the narration exists
def script(): return json.load(open(V / 'script.json', encoding='utf-8'))
def spoken(l): return l.get('say') or l['text']   # Hindi videos: 'say' = Devanagari for the voice, 'text' = Hinglish (Roman) caption
def clips():
    c = json.load(open(VO / 'clips.json')) if (VO / 'clips.json').exists() else {}
    return {k: tuple(v) for k, v in c.items()}
def shots_mod():
    spec = importlib.util.spec_from_file_location('shots_video', V / 'shots.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m
def timeline():
    s = script(); m = shots_mod() if (V / 'shots.py').exists() else None; return T.build(s['lines'], clips(), shot_breaks=getattr(m, 'SHOT_BREAKS', ()), title_after=s.get('title_after'), end_screen=s.get('end_screen', 18.0))
def shot_list():
    tl = timeline(); sh = shots_mod().build(tl); t = 0.0
    direction.check(V, script(), sh, render.FPS)
    for i, x in enumerate(sh): x.setdefault('name', f'{i:03d}'); x['t0'] = t; t += x['dur']
    if getattr(shots_mod(), 'TRANSITIONS', None) == 'auto':   # engine upgrade 1: smooth joins (engine/transitions.py), opt-in per video
        from engine import transitions as TR; TR.auto(sh)
        for x in sh:                                            # owner, 4 Dec 2026: every transition plays a sound that fits its motion
            k = TR.spec(x.get('trans'))[0] if x.get('trans') else None
            if k in TR.SFX and not x.get('trans_silent'): n, d, g = TR.SFX[k]; x['sfx'] = [(0.0, n, d, g)] + list(x.get('sfx', ()))
    from engine import sfxmix; sfxmix.spread(sh)               # no sound more than 2x in a row or 3x in 15 s (engine/sfxmix.py)
    return tl, sh

def _caps(tl, x):
    """Small burned-in captions only (absolute time = shot start + t). CAPTIONS=0 turns them off."""
    if os.environ.get('CAPTIONS', '1') == '0': return None
    from engine.captions import Captions
    cap = Captions(tl); t0 = x['t0']; cy = getattr(x['draw'], 'cap_y', None)
    return lambda c, t: cap.draw(c, t0 + t, cy)
def _cam_kw(x, i=0):
    """Camera settings of a shot for render.render_shot / frame_at (keyed camera + handheld are opt-in per shot)."""
    return dict(zoom=x.get('zoom', (1.0, 1.07)), focus=x.get('focus', (960, 540)), rot=x.get('rot', (0, 0)), shake=x.get('shake'),
                cam=x.get('cam'), cam_float=x.get('cam_float', 0), cam_drift=x.get('cam_drift'), seed=float(i % 7))
def _prev(sh, i):
    """The outgoing shot, for a transition into shot i (None = hard cut)."""
    if i == 0 or not sh[i].get('trans'): return None
    from engine import render as R_
    a = sh[i - 1]; return dict(draw=a['draw'], dur=a['dur'], hud=a.get('hud'), cs=R_.camset(**_cam_kw(a, i - 1)))

def cmd_voices():
    from engine import voices as Vc
    s = script(); Vc.LANG = s.get('lang', 'en'); res = clips()
    narr = [(l['id'], spoken(l)) for l in s['lines'] if l.get('speaker', 'NARRATOR') == 'NARRATOR' and not l.get('silent')]
    nf = next(iter(glob.glob(str(V / 'narration.*'))), None)
    if nf: res.update(Vc.split_narration(nf, narr, str(VO), s.get('max_pause')))   # max_pause: shorten long pauses inside lines (seconds)
    else: print('No narration.* yet - narrator lines use Kokoro placeholders until the ElevenLabs file arrives.')
    for l in s['lines']:
        sp = l.get('speaker', 'NARRATOR').lower()
        if l.get('silent') or l['id'] in res: continue
        who = l.get('voice') or (sp if sp in Vc.CHARACTER_VOICES else 'retiree' if sp == 'narrator' else None)   # 'voice' = which cast voice a real person uses
        if who is None: print('unknown speaker', sp, '-> add it to CHARACTER_VOICES'); continue
        res[l['id']] = Vc.character_line(spoken(l), who, str(VO / f"{l['id']}.wav"))
    json.dump(res, open(VO / 'clips.json', 'w'), indent=1); print(len(res), 'voice clips ready')

def cmd_stills():
    tl, sh = shot_list(); pick = [x for x in sh if x.get('check', True)]
    pick = pick[:: max(1, len(pick) // 9)][:9]
    paths = [render.still(x['draw'], x['dur'] * .6, str(OUT / f"still_{x['name']}.png"), x.get('zoom', (1, 1.07))[0], x.get('focus', (960, 540)), _with_captions(tl, x)) for x in pick]
    print(render.contact_sheet(paths, str(OUT / 'stills.jpg')))

def _with_captions(tl, x):
    """Shot HUD + small burned-in captions (absolute time = shot start + t). CAPTIONS=0 turns them off."""
    if os.environ.get('CAPTIONS', '1') == '0': return x.get('hud')
    from engine.captions import Captions
    cap = Captions(tl); hud = x.get('hud'); t0 = x['t0']; cy = getattr(x['draw'], 'cap_y', None)
    def h(c, t):
        if hud: hud(c, t)
        cap.draw(c, t0 + t, cy)
    return h
def _render_one(i):
    tl, sh = shot_list(); x = sh[i]; f = str(OUT / f"shot_{x['name']}.mp4")
    if os.path.exists(f) and not os.environ.get('FORCE'): return f
    k = _cam_kw(x, i)
    return render.render_shot(f, x['dur'], x['draw'], k['zoom'], k['focus'], k['rot'], x.get('whip_in', False), x.get('whip_out', False), k['shake'],
                              x.get('hud'), cam=k['cam'], cam_float=k['cam_float'], cam_drift=k['cam_drift'], seed=k['seed'],
                              trans=x.get('trans'), prev=_prev(sh, i), caps=_caps(tl, x))
def cmd_render():
    tl, sh = shot_list(); print(f'{len(sh)} shots, {sum(x["dur"] for x in sh):.1f} s')
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(max(1, (os.cpu_count() or 2) - 1)) as ex: list(ex.map(_render_one, range(len(sh))))
    print('shots rendered')

def cmd_audio():
    tl, sh = shot_list(); total = sum(x['dur'] for x in sh)
    narr = [k for k, v in tl.clips.items() if tl.by_id[k].get('speaker', 'NARRATOR') == 'NARRATOR']
    ref = np.mean([A.rms(A.voice_chain(A.load(tl.clips[k][0]), 'narrator')) for k in narr[:6]]) if narr else None
    voice = tl.voice_track(ref, script().get('narrator_gain', 1.0))   # per video: script.json "narrator_gain" (1.0 = as before)
    files = {m: str(p) for m in A.MOODS for p in V.glob(f'music_{m}.wav')}          # optional real tracks per mood
    mus = A.music(tl.mood_segments(), total, files=files or None)
    sfx = np.zeros(int(total * A.SR) + A.SR)
    from engine import sfxmix; plays = {}
    def hit(clip, t, g=1.0, name=''):                                                # owner, 4 Dec 2026: repeats vary in pitch + level
        n = plays.get(name, 0); plays[name] = n + 1; r, gg = sfxmix.jitter(name, n)
        if r != 1.0: clip = np.interp(np.arange(0, len(clip) - 1, r), np.arange(len(clip)), clip)
        A.add(sfx, clip, t, g * gg)
    for x in sh:                                                                      # per-shot SFX events
        for ev in x.get('sfx', ()):
            tr, name = ev[0], ev[1]; d = ev[2] if len(ev) > 2 else None   # (t, name) or (t, name, duration) for runs / beds
            if name == 'flips': A.add(sfx, A.page_flips(d), x['t0'] + tr, .9)
            elif name == 'ring': A.add(sfx, A.phone_ring(d), x['t0'] + tr, .3)   # owner 22 Nov: ring was too loud
            elif name == 'steps': A.add(sfx, A.footsteps(d), x['t0'] + tr, .8)
            elif name.startswith('amb:'): A.add(sfx, A.room_tone(name[4:], d or x['dur']), x['t0'] + tr, .55)
            elif name.startswith('lib:'): hit(A.lib(name[4:], d), x['t0'] + tr, ev[3] if len(ev) > 3 else 1.0, name)   # owner's recorded SFX (assets/sfx)
            else: hit(A.SFX[name]() if callable(A.SFX[name]) else A.SFX[name], x['t0'] + tr, ev[3] if len(ev) > 3 and ev[3] else 1.0, name)
        if x.get('whip_out'): A.add(sfx, A.whoosh(), x['t0'] + x['dur'] - .2, .8)
        if getattr(x['draw'], 'amb_sound', None):                                    # living-background sounds, synced to the pictures
            from engine import ambience
            set_name, amb, st0 = x['draw'].amb_sound
            for tr, name, g, d in ambience.sound_events(set_name, amb, st0, x['dur']):
                if name == 'steps': A.add(sfx, A.footsteps(d), x['t0'] + tr, g)
                elif name.startswith('amb:'): A.add(sfx, A.room_tone(name[4:], d), x['t0'] + tr, g)
                else: A.add(sfx, A.SFX[name](), x['t0'] + tr, g)
    for e in tl.events:                                                               # cards
        if e['kind'] == 'title': A.add(sfx, A.sound_logo(), e['t0'] + .05)
        if e['kind'] == 'chapter': A.add(sfx, A.boom() * .2, e['t0'])   # owner 22 Nov: softer
        if e['kind'] == 'outro': A.add(sfx, A.sound_logo(), e['t0'] + .05)
    for l in tl.lines:                                                                # text cards type, counters tick
        t0, d = tl.cues[l['id']]
        if l.get('card'):
            from engine.widgets import type_times
            A.add(sfx, A.typing(type_times(l['text'], d), l['text']), t0, .25)   # owner 22 Nov: typing softer   # one key per letter, synced to the card
        if l.get('counter'):
            A.add(sfx, A.counter_ticks(1.4), t0 + .2, .6); A.add(sfx, A.low_tone() if l['counter'].get('colour') == 'orange' else A.ding(), t0 + 1.6, .7)
    out = A.mix(voice[:int(total * A.SR)], mus, sfx[:int(total * A.SR)], str(OUT / 'mix.wav')); print(out)

def cmd_final():
    tl, sh = shot_list(); files = [str(OUT / f"shot_{x['name']}.mp4") for x in sh]
    v = render.join(files, str(OUT / 'video_noaudio.mp4')); f = render.mux(v, str(OUT / 'mix.wav'), str(OUT / 'final.mp4'))
    from engine.captions import srt
    print(f, render.frame_sheet(f, str(OUT / 'frames.jpg')), srt(tl, str(OUT / 'captions.srt')))

def _beat_check(sh, frozen=False):
    """Owner rule (30 Nov 2026): a new visual element about every 3-3.5 s. Engine upgrade 3: gaps inside a shot, places that come
    back within 60 s, and (QA_FROZEN=1) a real picture-change measurement. Everything goes to out/qa_beats.txt."""
    from engine import beats as B
    out = B.check(sh) + B.set_repeats(sh) + B.opening(sh) + B.counter_boxes((V / 'shots.py').read_text(encoding='utf-8'))   # + opening pace, counter boxes (owner, 3 Dec 2026)
    if frozen: out += B.frozen(sh, _small_frame)
    (OUT / 'qa_beats.txt').write_text(chr(10).join(out) or 'every shot has enough beats', encoding='utf-8')
    print(f'beat check: {len(out)} finding(s) -> out/qa_beats.txt' if out else 'beat check: ok')

def _small_frame(x, t):
    """192x108 greyscale picture of a shot's world + HUD labels at time t (camera still, no captions) for the frozen-picture check."""
    import skia
    from engine import camera as CM
    CM.NOW.update(z=1.0, fx=960.0, fy=540.0, t=t); s = skia.Surface(192, 108); c = s.getCanvas(); c.clear(skia.ColorBLACK); c.scale(.1, .1); x['draw'](c, t)
    if x.get('hud'): x['hud'](c, t)
    return s.makeImageSnapshot().toarray()[..., :3].mean(axis=2)

def stage_repeats(sh, gap=60.0):
    """Owner rule (30 Nov 2026): the same text/graphic stage (framed, black, desk, cork, board, monitor, phone, blur) must not
    come back within ~60 s. Prints every repeat and writes out/qa_stages.txt; fix them before asking to render."""
    t, last, out = 0.0, {}, []
    for x in sh:
        st = getattr(x['draw'], 'stage', None)
        if st in last and t - last[st][0] < gap: out.append(f"REPEAT {st}: {last[st][1]} ({last[st][0]:.0f}s) -> {x['name']} ({t:.0f}s)")
        if st: last[st] = (t, x['name'])
        t += x['dur']
    (OUT / 'qa_stages.txt').write_text(chr(10).join(out) or 'no stage repeats', encoding='utf-8')
    print(chr(10).join(out) or 'stage check: no repeats within 60 s')

def cmd_qa():
    """MANDATORY creative quality check (SKILL.md step 5): 3 frames per shot (start / middle / end) with the real camera move,
    HUD and captions, on compact sheets (out/qa_sheet_N.jpg, 6 shots per sheet, labelled). Review every shot, fix, re-run on changed shots:
    QA_ONLY=n012,n013 python make_video.py qa"""
    from PIL import Image, ImageDraw
    tl, allsh = shot_list(); stage_repeats(allsh); _beat_check(allsh, os.environ.get('QA_FROZEN') == '1'); only = set(filter(None, os.environ.get('QA_ONLY', '').split(',')))
    idx = {id(x): i for i, x in enumerate(allsh)}; sh = [x for x in allsh if not only or x['name'] in only]
    per = 6; cw, chh = 640, 360
    from engine import layout_probe as LP
    LP.install(V); found = []; pics = []                                              # owner, 4 Dec 2026: layout probe on every QA still
    for si in range(0, len(sh), per):
        grp = sh[si:si + per]; S = Image.new('RGB', (cw * 3 + 150, chh * len(grp)), (12, 18, 36)); d = ImageDraw.Draw(S)
        for r, x in enumerate(grp):
            i = idx[id(x)]; dur = x['dur']; tr = x.get('trans'); kw = _cam_kw(x, i)
            d.text((8, r * chh + 8), f"{x['name']}\n{dur:.1f}s" + (f"\nin: {tr if isinstance(tr, str) else tr[0]}" if tr else ''), fill=(252, 163, 17))
            for k, tt in enumerate((min(.25, dur * .2), dur / 2, max(dur - .25, dur * .8))):   # first frame lands inside the transition when there is one
                if k: LP.start()                                                       # frame 0 sits inside the transition: not probed
                img = render.frame_at(x['draw'], tt, dur, hud=x.get('hud'), trans=tr, prev=_prev(allsh, i), caps=LP.caption(_caps(tl, x)) if k else _caps(tl, x), **kw)
                if k:
                    ok_ = getattr(shots_mod(), 'QA_OK', {}).get(x['name'].split('_')[0], ())   # findings a shot declares as its design
                    fx = [f for f in LP.finish(x['name'], tt) if not any(o in f for o in ok_)]; found += fx
                    if fx:                                             # picture of the flagged frame, problem items boxed
                        pics.append((img, list(LP.flagged), x['name'], tt, fx))
                tmp = str(OUT / '_qa.png'); img.save(tmp, __import__('skia').kPNG); S.paste(Image.open(tmp).convert('RGB').resize((cw, chh)), (150 + k * cw, r * chh))
        p = OUT / f'qa_sheet_{si // per + 1}.jpg'; S.save(p, quality=86); print(p)
    for pi in range(0, len(pics), 8):                                       # out/qa_layout_N.jpg: 8 flagged frames per sheet
        grp = pics[pi:pi + 8]; P2 = Image.new('RGB', (2 * 960, 4 * 600), (12, 18, 36)); d2 = ImageDraw.Draw(P2)
        for j, (img, boxes, nm_, tt, fx) in enumerate(grp):
            tmp = str(OUT / '_qa.png'); img.save(tmp, __import__('skia').kPNG); fr = Image.open(tmp).convert('RGB'); dd = ImageDraw.Draw(fr)
            for (bx0, by0, bx1, by1), bn in boxes: dd.rectangle([bx0, by0, bx1, by1], outline=(255, 40, 40), width=6); dd.text((max(0, bx0) + 8, max(0, by0) + 6), bn, fill=(255, 40, 40))
            ox, oy = (j % 2) * 960, (j // 2) * 600; P2.paste(fr.resize((960, 540)), (ox, oy))
            d2.text((ox + 8, oy + 544), f'{nm_} {tt:.2f}s', fill=(252, 163, 17)); d2.text((ox + 8, oy + 562), ' | '.join(f.split('s  ', 1)[1].strip() for f in fx)[:150], fill=(255, 255, 255))
        P2.save(OUT / f'qa_layout_{pi // 8 + 1}.jpg', quality=85)
    (OUT / 'qa_layout.txt').write_text('\n'.join(found) + '\n' if found else 'layout probe: no findings\n')
    print(f'layout probe: {len(found)} finding(s) -> out/qa_layout.txt' if found else 'layout probe: ok')

def cmd_check():
    from engine import voices as Vc
    s = script(); Vc.LANG = s.get('lang', 'en'); txt = ' '.join(spoken(l) for l in s['lines'] if not l.get('silent'))
    print('transcript match:', round(Vc.transcript_check(str(OUT / 'mix.wav'), txt), 3), '(aim > 0.9; the owner still watches once for timing)')

if __name__ == '__main__':
    {'voices': cmd_voices, 'stills': cmd_stills, 'render': cmd_render, 'audio': cmd_audio, 'final': cmd_final, 'qa': cmd_qa, 'check': cmd_check}[sys.argv[1]]()
