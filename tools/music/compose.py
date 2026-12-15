import sys, numpy as np
sys.path.insert(0, __import__('os').path.dirname(__file__))
from synth import *
R = np.random.default_rng(3)

CH = {'Dm': [50, 57, 62, 65], 'Bb': [46, 53, 62, 65], 'Gm': [43, 50, 58, 62], 'Asus': [45, 52, 57, 62], 'A': [45, 52, 57, 61],
      'Eb': [51, 55, 58, 63], 'C': [48, 55, 60, 64], 'D': [50, 57, 62, 66], 'Bm': [47, 54, 62, 66], 'G': [43, 50, 59, 62]}
ROOT = {'Dm': 38, 'Bb': 34, 'Gm': 31, 'Asus': 33, 'A': 33, 'Eb': 39, 'C': 36, 'D': 38, 'Bm': 35, 'G': 31}
ARP = {'Dm': [62, 69, 74, 77, 74, 69, 74, 81], 'Bb': [58, 65, 70, 74, 77, 74, 70, 65], 'Gm': [55, 62, 67, 70, 74, 70, 67, 62], 'Asus': [57, 64, 69, 74, 76, 74, 69, 64],
       'A': [57, 64, 69, 73, 76, 73, 69, 64], 'Eb': [63, 67, 70, 75, 79, 75, 70, 67], 'C': [60, 67, 72, 76, 79, 76, 72, 67],
       'D': [62, 66, 69, 74, 78, 74, 69, 66], 'Bm': [59, 62, 66, 71, 74, 71, 66, 62], 'G': [55, 62, 67, 71, 74, 71, 67, 62]}

def melody(mx, notes, start, b, tr=0, vel=.55, pan=.15, send=.45, slide=-1):
    t = start
    for m, d in notes:
        if m: mx.add(shaku(m + tr, d * b * .98, vel, slide=slide if d >= 1 else -.4), t, pan, send)
        t += d * b

def calm():
    bpm = 64; b = 60 / bpm; bar = 4 * b; bars = 16; mx = Mix(bars * bar)
    prog = ['Dm', 'Bb', 'Gm', 'Asus'] * 4
    mx.add(wind(bars * bar), 0, 0, .2, .8)
    for i, c in enumerate(prog):
        t0 = i * bar
        mx.add(strings(CH[c], bar * 1.02, .32), t0, 0, .55)
        if i % 4 == 0: mx.add(sub(ROOT[c], bar, .25), t0, 0, .1)
        for k in range(8):
            if R.random() < (.55 if k % 2 else .8):
                n = ARP[c][k]; mx.add(koto(n, 3, .38 + .1 * R.random(), bend=1 if (k == 4 and R.random() < .4) else 0), t0 + k * b / 2 + R.random() * .012, -.35 + .1 * k, .45)
    for at in (0, 8): mx.add(bell(86, .5, 6), at * bar, .4, .7); mx.add(taiko('o', .35), at * bar, -.1, .6)
    A = [(74, 1.5), (75, .5), (74, 1), (70, 1), (69, 3), (67, 1)]; B = [(70, 1), (69, 1), (67, 1), (62, 1), (63, 2), (62, 2)]
    for s in (2, 6, 10): melody(mx, A + B, s * bar, b)
    melody(mx, [(74, 2), (77, 2), (75, 1), (74, 1), (70, 2), (69, 4), (62, 4)], 13 * bar, b)
    mx.render('calm', rt=3.2, wetgain=.7)

def battle_core(name, bpm, bars, prog, sections, mel, tr=0, choir_from=99, final=False):
    b = 60 / bpm; bar = 4 * b; s16 = b / 4; mx = Mix(bars * bar)
    OST = [0, 7, 8, 7, 0, 7, 12, 7, 0, 7, 8, 7, 13, 12, 8, 7]
    for i in range(bars):
        c = prog[i % len(prog)]; t0 = i * bar; sec = sections(i)
        root = ROOT[c] + tr
        # taiko ensemble
        if sec != 'intro' or i % 2 == 0:
            for st in ([0, 6, 8, 14] if final else [0, 10] + ([8] if sec == 'B' else [])):
                mx.add(taiko('o', .85 if st == 0 else .6), t0 + st * s16, -.05, .35)
        if sec in ('A', 'B', 'intro'):
            for st in (4, 12): mx.add(taiko('c', .75), t0 + st * s16, .25, .3)
            if i % 4 == 3:
                for st in range(12, 16): mx.add(taiko('c', .45 + .1 * (st - 12)), t0 + st * s16, -.25 + .1 * (st - 12), .3)
            for st in range(0, 16, 1 if final else 2):
                acc = st in (0, 6, 12)
                mx.add(taiko('s', .5 if acc else .25), t0 + st * s16 + R.random() * .004, .45, .2)
        if sec == 'break':
            mx.add(taiko('s', .3), t0 + 8 * s16, .4, .3)
        # koto ostinato
        if sec in ('A', 'B') or (sec == 'intro' and i >= 2):
            base = 62 + (root - 38)
            while base > 66: base -= 12
            for st in range(16):
                n = base + OST[st]
                mx.add(koto(n, .45, .3 + (.12 if st % 4 == 0 else 0), bright=1.4), t0 + st * s16, -.4, .25)
        elif sec == 'break':
            for k in range(0, 8, 2): mx.add(koto(ARP[c][k] + tr, 2.5, .35), t0 + k * b / 2, -.3, .5)
        # bass + strings
        if sec != 'intro':
            for st in (0, 8): mx.add(sub(root, bar / 2 * .95, .5), t0 + st * s16, 0, .05)
            mx.add(strings([m + tr for m in CH[c]], bar * 1.01, .4 if sec != 'B' else .55, att=.25 if sec != 'break' else 1.2, rel=.6, cutoff=3200), t0, 0, .45)
        if i >= choir_from and sec in ('B', 'A'):
            mx.add(choir([m + tr + 12 for m in CH[c][1:]], bar * 1.01, .45, 'a', att=.35, rel=.8), t0, .1, .6)
    for (start, notes, ttr) in mel(bar, b):
        melody(mx, notes, start, b, tr=ttr, vel=.62, pan=.2, send=.5)
    mx.render(name, rt=2.0, wetgain=.5)

def battle():
    def sec(i): return 'intro' if i < 4 else 'A' if i < 16 else 'break' if i < 20 else 'B'
    def mel(bar, b):
        A = [(69, 1.5), (70, .5), (69, 1), (67, 1), (74, 3), (0, 1), (75, 1), (74, 1), (70, 1), (69, 1), (69, 4),
             (67, 1), (69, 1), (70, 2), (74, 2), (75, 1), (74, 1), (70, 1.5), (69, .5), (67, 2), (62, 4)]
        Bm = [(81, 2), (82, 1), (81, 1), (79, 2), (74, 2), (75, 1.5), (74, .5), (70, 2), (69, 4), (74, 1), (75, 1), (79, 2), (81, 4), (82, 2), (81, 1), (79, 1), (74, 8)]
        return [(8 * bar, A, 0), (24 * bar, Bm, -12)]
    battle_core('battle', 128, 32, ['Dm', 'Bb', 'Eb', 'Asus'], sec, mel, choir_from=20)

def final():
    def sec(i): return 'intro' if i < 2 else 'A' if i < 16 else 'break' if i < 18 else 'B'
    def mel(bar, b):
        H = [(74, 2), (77, 1), (79, 1), (81, 3), (79, 1), (77, 1), (76, 1), (74, 2), (72, 2), (74, 2), (69, 4), (0, 2),
             (77, 2), (79, 2), (81, 2), (84, 4), (82, 2), (81, 2), (79, 2), (77, 1), (76, 1), (74, 8)]
        return [(4 * bar, [(m - 12 if m else 0, d) for m, d in H], 0), (20 * bar, [(m - 12 if m else 0, d) for m, d in H], 2)]
    def battle_tr(name):
        pass
    # key change: render as two halves sharing one mix
    b = 60 / 148; bar = 4 * b
    battle_core_final()

def battle_core_final():
    bpm = 148; b = 60 / bpm; bar = 4 * b; s16 = b / 4; bars = 36; mx = Mix(bars * bar)
    prog = ['Dm', 'Bb', 'C', 'A']; OST = [0, 7, 12, 7, 3, 7, 12, 7, 0, 7, 12, 15, 14, 12, 7, 3]
    for i in range(bars):
        tr = 0 if i < 18 else 2; c = prog[i % 4]; t0 = i * bar; root = ROOT[c] + tr
        quiet = i in (16, 17)
        for st in ([0, 6, 8, 14] if not quiet else [0]): mx.add(taiko('o', .9 if st == 0 else .65), t0 + st * s16, 0, .35)
        if not quiet:
            for st in (4, 12): mx.add(taiko('c', .8), t0 + st * s16, .25, .3)
            if i % 2 == 1:
                for st in range(8, 16): mx.add(taiko('c', .35 + .06 * (st - 8)), t0 + st * s16, -.3 + .08 * (st - 8), .3)
            for st in range(16): mx.add(taiko('s', .45 if st % 4 == 0 else .22), t0 + st * s16, .5, .15)
            base = 62 + (root - 38)
            while base > 66: base -= 12
            for st in range(16): mx.add(koto(base + OST[st], .4, .3 + (.12 if st % 4 == 0 else 0), bright=1.5), t0 + st * s16, -.45, .25)
            for st in (0, 8): mx.add(sub(root, bar / 2 * .95, .55), t0 + st * s16, 0, .05)
        mx.add(strings([m + tr for m in CH[c]], bar * 1.01, .55, att=.2 if not quiet else 1.5, rel=.6, cutoff=3600), t0, 0, .45)
        mx.add(choir([m + tr + 12 for m in CH[c][1:]], bar * 1.01, .55 if i >= 18 else .4, 'a', att=.3, rel=.8), t0, .1, .6)
    H = [(62, 2), (65, 1), (67, 1), (69, 3), (67, 1), (65, 1), (64, 1), (62, 2), (60, 2), (62, 2), (57, 4), (0, 2),
         (65, 2), (67, 2), (69, 2), (72, 4), (70, 2), (69, 2), (67, 2), (65, 1), (64, 1), (62, 8)]
    melody(mx, H, 2 * bar, b, tr=12, vel=.65, pan=.2, send=.5)
    melody(mx, H, 19 * bar, b, tr=14, vel=.7, pan=.2, send=.5)
    mx.render('final', rt=2.2, wetgain=.55)

def ink():
    bpm = 92; b = 60 / bpm; bar = 4 * b; s16 = b / 4; bars = 24; mx = Mix(bars * bar)
    mx.add(drone(38, bars * bar + 2, .9), 0, 0, .4); mx.add(drone(39, bars * bar + 2, .35), 0, .3, .4)
    mx.add(wind(bars * bar, .35), 0, -.2, .6)
    for i in range(bars):
        t0 = i * bar
        if i % 2 == 0: mx.add(taiko('o', .8), t0, 0, .5)
        if i % 4 == 3: mx.add(taiko('c', .6), t0 + 2 * b, .3, .5); mx.add(taiko('c', .7), t0 + 3 * b, -.2, .5)
        for st in (0, 3): mx.add(sub(26, b * .6, .45), t0 + st * b * .5 + (0 if st == 0 else b * .25), 0, 0)
        if i >= 4:
            for st in range(16):
                v = .12 + .22 * (st / 16) * (1 if i % 4 == 3 else .6)
                mx.add(koto(50 if st % 2 == 0 else 51, .25, v, bright=.8), t0 + st * s16, -.45, .3)
        if i % 8 == 5: mx.add(bell(87, .35, 5), t0 + b, .5, .8)
        mx.add(strings([50, 51, 57], bar * 1.01, .22, att=1.5, rel=1.5, cutoff=1400), t0, .1, .6) if i % 2 == 0 else None
    P = [(74, 3), (75, 1), (74, 2), (70, 2), (69, 6), (0, 2), (67, 1), (69, 1), (70, 2), (69, 1.5), (67, .5), (63, 2), (62, 8)]
    for s in (2, 10, 18): melody(mx, P, s * bar, b, vel=.6, send=.6, slide=-2)
    mx.render('ink', rt=3.0, wetgain=.75)

def mirror():
    bpm = 108; b = 60 / bpm; bar = 4 * b; bars = 28; mx = Mix(bars * bar)
    prog = ['Dm', 'Gm', 'Eb', 'Bb']
    for i in range(bars):
        c = prog[i % 4]; t0 = i * bar
        mx.add(choir([m + 12 for m in CH[c][1:]], bar * 1.01, .38 + (.15 if i >= 16 else 0), 'u', att=1.0, rel=1.2), t0, -.1, .7)
        mx.add(bell([86, 82, 81, 79][i % 4], .35, 5), t0, .5 if i % 2 else -.5, .8)
        arp = ARP[c]; seq = arp[:5] + arp[4::-1][1:]
        for k in range(8): mx.add(koto(seq[k] + (12 if i >= 20 else 0), 2, .3, bright=1.2), t0 + k * b / 2, -.3 + .08 * k, .5)
        if i >= 4:
            mx.add(taiko('o', .7), t0, 0, .4); mx.add(taiko('c', .6), t0 + 2 * b, .2, .4)
        if i >= 8:
            for st in range(1, 8, 2): mx.add(taiko('s', .25), t0 + st * b / 2, .45, .2)
        if i >= 16:
            for st in (0, 2): mx.add(sub(ROOT[c], b * 1.8, .45), t0 + st * b, 0, 0)
            mx.add(strings(CH[c], bar * 1.01, .35, att=.5), t0, 0, .5)
    P = [(74, 2), (70, 1), (69, 1), (67, 2), (69, 2), (70, 4), (0, 4), (75, 2), (74, 1), (70, 1), (69, 2), (67, 2), (62, 8),
         (74, 1), (75, 1), (79, 2), (81, 4), (79, 2), (75, 2), (74, 8)]
    melody(mx, P, 12 * bar, b, vel=.58, send=.6)
    mx.render('mirror', rt=3.4, wetgain=.8)

def clash():
    bpm = 160; b = 60 / bpm; bar = 4 * b; s16 = b / 4; bars = 16; mx = Mix(bars * bar)
    prog = ['Dm', 'Dm', 'Bb', 'A']
    for i in range(bars):
        c = prog[(i // 2) % 4]; t0 = i * bar; ph = (i % 4) / 3
        for st in range(4): mx.add(taiko('o', .7), t0 + st * b, 0, .35)
        for st in range(16): mx.add(taiko('c', .25 + .45 * ph * (st / 16) + .1), t0 + st * s16, -.3 + .04 * st, .3)
        for st in range(16): mx.add(taiko('s', .3), t0 + st * s16, .5, .15)
        n = int(bar * 1.01 * SR); t = np.arange(n + int(.6 * SR)) / SR
        s = strings([m + (12 if i % 4 >= 2 else 0) for m in CH[c]], bar * 1.01, .6, att=.15, rel=.6, cutoff=4200)
        s = s * (0.6 + .4 * np.sin(2 * np.pi * 13 * t[:len(s)]) ** 2)
        mx.add(s, t0, 0, .4)
        mx.add(choir([m + 12 for m in CH[c][1:]], bar * 1.01, .55, 'a', att=.2, rel=.6), t0, .1, .6)
        mx.add(sub(ROOT[c], bar * .95, .6), t0, 0, 0)
    mx.render('clash', rt=1.8, wetgain=.5)

def finale():
    bpm = 60; b = 60 / bpm; bar = 4 * b; bars = 16; mx = Mix(bars * bar)
    prog = ['D', 'Bm', 'G', 'A']
    mx.add(wind(bars * bar, .12), 0, 0, .8)
    for i in range(bars):
        c = prog[i % 4]; t0 = i * bar
        mx.add(strings(CH[c], bar * 1.02, .42, att=1.0, rel=1.4, cutoff=2400), t0, 0, .6)
        mx.add(sub(ROOT[c], bar, .3), t0, 0, .1)
        for k in range(8):
            if R.random() < .75: mx.add(koto(ARP[c][k], 3.5, .34, bright=1.1), t0 + k * b / 2, -.4 + .1 * k, .5)
        if i % 4 == 0: mx.add(bell(86 if i % 8 == 0 else 81, .35, 6), t0, .4, .8)
        if i >= 8: mx.add(choir([m + 12 for m in CH[c][1:]], bar * 1.02, .28, 'o', att=1.2, rel=1.4), t0, -.1, .7)
    mx.add(taiko('o', .4), 0, 0, .6); mx.add(taiko('o', .35), 8 * bar, 0, .6)
    T = [(74, 2), (76, 1), (78, 1), (81, 3), (78, 1), (76, 2), (74, 2), (71, 4), (74, 2), (76, 2), (78, 4), (76, 2), (74, 2), (69, 4), (71, 2), (74, 2), (76, 4), (74, 8)]
    melody(mx, T, 2 * bar, b, vel=.55, send=.6, slide=-.6)
    mx.render('finale', rt=3.4, wetgain=.75)

if __name__ == '__main__':
    import os; os.makedirs('music', exist_ok=True)
    OLD = {'calm': calm, 'battle': battle, 'ink': ink, 'mirror': mirror, 'final': battle_core_final, 'clash': clash, 'finale': finale}
    which = sys.argv[1:] or list(OLD)
    for w in which:
        if w in OLD: OLD[w]()

# ---------------- new themes ----------------
def title():
    """Main theme: koto + bells intro, shakuhachi leitmotif over strings, full choir/taiko statement, soft outro."""
    bpm = 84; b = 60 / bpm; bar = 4 * b; bars = 24; mx = Mix(bars * bar)
    prog = ['Dm', 'Bb', 'Gm', 'Asus', 'Dm', 'Bb', 'Eb', 'A']
    LM = [(62, 1), (69, 1), (70, 1), (69, 1), (67, 2), (69, 2), (74, 3), (75, 1), (74, 2), (70, 2),
          (69, 1.5), (70, .5), (67, 1), (63, 1), (62, 4), (0, 4),
          (74, 1), (77, 1), (79, 2), (81, 3), (79, 1), (77, 2), (75, 2), (74, 4), (70, 2), (69, 2), (74, 8)]
    mx.add(wind(bars * bar, .15), 0, 0, .7)
    for i in range(bars):
        c = prog[i % 8]; t0 = i * bar; sec = 'intro' if i < 4 else 'A' if i < 12 else 'B' if i < 20 else 'out'
        if sec != 'intro': mx.add(strings(CH[c], bar * 1.02, .3 if sec == 'A' else .5 if sec == 'B' else .32, att=.6 if sec != 'B' else .3, rel=1.2), t0, 0, .55)
        if sec in ('A', 'B', 'out'): mx.add(sub(ROOT[c], bar * .95, .32 if sec != 'B' else .45), t0, 0, .05)
        for k in range(8):
            if sec == 'intro' or R.random() < (.8 if sec == 'B' else .6):
                mx.add(koto(ARP[c][k], 2.6, .32 + (.08 if k % 4 == 0 else 0), bend=1 if (k == 4 and R.random() < .35) else 0), t0 + k * b / 2, -.4 + .1 * k, .45)
        if sec == 'B':
            mx.add(choir([m + 12 for m in CH[c][1:]], bar * 1.02, .5, 'a', att=.5, rel=1), t0, .1, .65)
            for st in (0, 6, 8): mx.add(taiko('o', .8 if st == 0 else .55), t0 + st * b / 4, 0, .45)
            for st in (4, 12): mx.add(taiko('c', .55), t0 + st * b / 4, .25, .4)
            if i % 2 == 1:
                for st in range(12, 16): mx.add(taiko('c', .35 + .08 * (st - 12)), t0 + st * b / 4, -.2, .35)
        if i in (0, 4, 12, 20): mx.add(bell(86 if i != 12 else 81, .5, 6), t0, .4, .75); mx.add(taiko('o', .5 if i != 12 else .9), t0, 0, .55)
    melody(mx, LM, 4 * bar, b, vel=.62, send=.55)
    melody(mx, [(m + 12 if m else 0, d) for m, d in LM[:16]], 12 * bar, b, vel=.55, send=.55, tr=0)
    for k, (m, d) in enumerate(LM[16:]):
        pass
    t = 12 * bar
    for m, d in LM:
        if m: mx.add(strings([m + 12], d * b * .98, .5, att=.08, rel=.4, cutoff=4200), t, -.2, .5)
        t += d * b
        if t > 20 * bar: break
    mx.render('title', rt=3.0, wetgain=.7)

def dojo():
    bpm = 78; b = 60 / bpm; bar = 4 * b; bars = 20; mx = Mix(bars * bar)
    prog = ['D', 'G', 'Bm', 'A']
    for i in range(bars):
        c = prog[i % 4]; t0 = i * bar
        mx.add(strings(CH[c], bar * 1.02, .22, att=1.0, rel=1.2, cutoff=1800), t0, 0, .6)
        mx.add(sub(ROOT[c], bar * .9, .3), t0, 0, .05)
        pat = [0, 2, 4, 5, 4, 2, 6, 4]
        for k in range(8):
            if R.random() < .82: mx.add(koto(ARP[c][pat[k]], 2.2, .3, bright=1.1), t0 + k * b / 2 + (b / 6 if k % 2 else 0), -.35, .45)
        for st in (0, 3, 4, 6): mx.add(taiko('s', .14 if st else .2), t0 + st * b / 2, .4, .3)
        if i % 4 == 0: mx.add(taiko('c', .25), t0, -.1, .5)
        if i % 8 == 0: mx.add(bell(86, .3, 5), t0 + b, .5, .8)
    T = [(74, 2), (76, 1), (78, 1), (81, 2), (78, 2), (76, 3), (74, 1), (71, 4), (74, 2), (78, 2), (76, 2), (74, 1), (71, 1), (69, 8)]
    melody(mx, T, 4 * bar, b, vel=.45, send=.6, slide=-.5); melody(mx, T, 12 * bar, b, vel=.45, send=.6, slide=-.5, tr=-12)
    mx.render('dojo', rt=2.6, wetgain=.6)

def rin():
    """Violet thunder rival: driving 144 bpm, staccato strings, fast koto, lightning sweeps."""
    bpm = 144; b = 60 / bpm; bar = 4 * b; s16 = b / 4; bars = 32; mx = Mix(bars * bar)
    prog = ['Gm', 'Eb', 'Bb', 'A']; OST = [0, 12, 7, 12, 3, 12, 7, 12, 0, 12, 7, 10, 8, 7, 3, 2]
    for i in range(bars):
        c = prog[(i // 2) % 4]; t0 = i * bar; root = ROOT[c]; full = 4 <= i < 28 and not (16 <= i < 18)
        for st in ([0, 3, 8, 11] if full else [0, 8]): mx.add(taiko('o', .8 if st == 0 else .55), t0 + st * s16, 0, .35)
        if full:
            for st in (4, 12): mx.add(taiko('c', .75), t0 + st * s16, .25, .3)
            for st in range(16): mx.add(taiko('s', .4 if st % 4 == 2 else .18), t0 + st * s16, .5, .15)
            for st in range(0, 16, 2): mx.add(strings([m + 12 for m in CH[c][1:]], s16 * 1.4, .45, att=.01, rel=.15, cutoff=5000), t0 + st * s16, -.1, .35)
            for st in (0, 8): mx.add(sub(root, bar / 2 * .9, .55), t0 + st * s16, 0, 0)
        base = 55 + (root - 31)
        while base > 62: base -= 12
        for st in range(16): mx.add(koto(base + OST[st], .35, .3 + (.12 if st % 4 == 0 else 0), bright=1.6), t0 + st * s16, -.45, .22)
        if i % 4 == 3:
            n = int(bar * SR); t = np.arange(n) / SR
            sw = sosfilt(bp(1500, 7000), np.random.default_rng(i).standard_normal(n)) * np.exp(-((t - bar * .75) * 6) ** 2) * .35
            mx.add(sw, t0, (-1) ** i * .6, .6)
    P = [(67, 1), (70, 1), (74, 2), (75, 1), (74, 1), (70, 2), (69, 1), (70, 1), (69, 1), (67, 1), (62, 4),
         (67, 1), (70, 1), (74, 2), (79, 2), (77, 1), (75, 1), (74, 2), (75, 1), (74, .5), (70, .5), (69, 4)]
    melody(mx, P, 6 * bar, b, vel=.6, send=.45); melody(mx, P, 20 * bar, b, vel=.65, send=.45, tr=12)
    mx.render('rin', rt=1.9, wetgain=.5)

def snow():
    """Crimson ronin in the snow pass: heavy odaiko, tremolo strings, lamenting shakuhachi, bells, wind."""
    bpm = 116; b = 60 / bpm; bar = 4 * b; s16 = b / 4; bars = 28; mx = Mix(bars * bar)
    prog = ['Dm', 'Gm', 'Bb', 'A']
    mx.add(wind(bars * bar, .45), 0, -.3, .7)
    for i in range(bars):
        c = prog[i % 4]; t0 = i * bar; sec = 'intro' if i < 4 else 'A' if i < 14 else 'break' if i < 16 else 'B'
        for st in ([0, 8] if sec in ('intro', 'break') else [0, 6, 8, 14]): mx.add(taiko('o', .9 if st == 0 else .6), t0 + st * s16, 0, .45)
        if sec in ('A', 'B'):
            for st in (4, 12): mx.add(taiko('c', .7), t0 + st * s16, .2, .35)
            if sec == 'B':
                for st in range(16): mx.add(taiko('s', .2 + (.15 if st % 4 == 0 else 0)), t0 + st * s16, .45, .2)
            n = int(bar * 1.01 * SR) + int(.6 * SR); t = np.arange(n) / SR
            s = strings(CH[c], bar * 1.01, .5 if sec == 'B' else .38, att=.2, rel=.6, cutoff=3600)
            mx.add(s * (.55 + .45 * np.sin(2 * np.pi * 11 * t[:len(s)]) ** 2), t0, 0, .5)
            for st in (0, 8): mx.add(sub(ROOT[c], bar / 2 * .9, .5), t0 + st * s16, 0, 0)
        if sec == 'B': mx.add(choir([m + 12 for m in CH[c][1:]], bar * 1.01, .4, 'o', att=.4, rel=1), t0, .1, .65)
        for k in range(0, 8, 2 if sec != 'B' else 1): mx.add(koto(ARP[c][k], 1.6, .25, bright=.9), t0 + k * b / 2, -.4, .45)
        if i % 4 == 0: mx.add(bell(86 if i % 8 == 0 else 85, .35, 6), t0 + b, .5, .8)
    L = [(74, 3), (75, 1), (74, 2), (70, 2), (69, 4), (67, 2), (69, 2), (70, 3), (69, 1), (67, 2), (63, 2), (62, 8),
         (74, 2), (77, 2), (79, 3), (77, 1), (75, 2), (74, 2), (70, 4), (69, 2), (70, 1), (69, 1), (62, 8)]
    melody(mx, L, 4 * bar, b, vel=.62, send=.6, slide=-2); melody(mx, L[:12], 18 * bar, b, vel=.66, send=.6, slide=-2, tr=12)
    mx.render('snow', rt=3.2, wetgain=.72)

NEW = {'title': title, 'dojo': dojo, 'rin': rin, 'snow': snow}
if __name__ == '__main__' and sys.argv[1:] and all(a in NEW for a in sys.argv[1:]):
    for a in sys.argv[1:]: NEW[a]()
