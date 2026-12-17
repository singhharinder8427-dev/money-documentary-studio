import json, sys, collections, pathlib
sys.path.insert(0, '.')
import hk_video as V, hk_core as HC
SH = V.finish(); S = '/tmp/claude-0/s/329914248579/scratchpad/'
D = {}
for g in 't0', 't1', 't2': D.update(json.load(open(S + g + '.json')))
def shot(t): i = HC.shot_at(t); return SH[i]['name'] if i is not None else '-'
F = collections.defaultdict(list)
def vis(r, cb=None):
    l, t, rr, b = r[1:5]; ar = max(1, (rr - l) * (b - t))
    L, T, R, B = max(l, 0), max(t, 0), min(rr, 1920), min(b, 1080)
    if cb: L, T, R, B = max(L, cb[0]), max(T, cb[1]), min(R, cb[2]), min(B, cb[3])
    return max(0, R - L) * max(0, B - T) / ar
for ts, R in D.items():
    t = float(ts); R = [r for r in R if not r[7] and len(r[0].strip()) > 1 and r[6] > 60 and r[5] != [0, 0, 0, 0]]
    for r in R:
        s, l, tp, rr, b, cb, al, _ = r; f = vis(r); fc = vis(r, cb)
        if f <= .02: continue
        if f < .97: F[(shot(t), 'CUT AT SCREEN EDGE', s)].append((t, f'{l},{tp},{rr},{b} visible {f:.0%}'))
        elif l < 36 or rr > 1884 or tp < 36 or b > 1044: F[(shot(t), 'TOO CLOSE TO EDGE', s)].append((t, f'{l},{tp},{rr},{b}'))
        if f - fc > .08 and fc > .02: F[(shot(t), 'CLIPPED BY A BOX', s)].append((t, f'{l},{tp},{rr},{b} clip {cb} visible {fc:.0%}'))
        if (rr - l) > 20 and (b - tp) < 15 and al > 150: F[(shot(t), 'TINY TEXT', s)].append((t, f'h={b-tp}'))
    for i in range(len(R)):
        for j in range(i + 1, len(R)):
            A, B = R[i], R[j]
            if A[0] == B[0] or vis(A) < .9 or vis(B) < .9 or A[6] < 150 or B[6] < 150: continue
            ix = min(A[3], B[3]) - max(A[1], B[1]); iy = min(A[4], B[4]) - max(A[2], B[2])
            if ix > 6 and iy > 6:
                sm = min((A[3] - A[1]) * (A[4] - A[2]), (B[3] - B[1]) * (B[4] - B[2]))
                if ix * iy > .2 * sm: F[(shot(t), 'TEXT OVERLAPS TEXT', A[0] + ' | ' + B[0])].append((t, f'{ix}x{iy} at {A[1]},{A[2]}'))
rows = []
for (sh, k, s), v in F.items(): rows.append((v[0][0], v[-1][0], sh, k, s, v[0][1], len(v)))
rows.sort()
out = [f'{a:7.2f}-{b:7.2f} {k:20s} {sh:24s} "{s[:40]}" {d} x{n}' for a, b, sh, k, s, d, n in rows]
pathlib.Path('/home/user/money-documentary-v1/qa/gta6-hacker-textqa.txt').write_text('\n'.join(out)); print('\n'.join(out)); print(len(out))
