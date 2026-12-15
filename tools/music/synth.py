import numpy as np, sys, subprocess
from scipy.signal import butter, sosfilt, fftconvolve
SR = 44100
rng = np.random.default_rng(7)
mf = lambda m: 440.0 * 2 ** ((m - 69) / 12)
IN = [0, 1, 5, 7, 8]          # miyako-bushi / in scale on D
YO = [0, 2, 5, 7, 9]          # yo scale (warm, major-ish)

def deg(d, scale=IN, root=62):
    o, k = divmod(d, 5)
    return root + scale[k] + 12 * o

def bp(lo, hi, order=2):
    return butter(order, [lo, hi], 'bandpass', fs=SR, output='sos')

def lp(f, order=2):
    return butter(order, f, 'lowpass', fs=SR, output='sos')

def hp(f, order=2):
    return butter(order, f, 'highpass', fs=SR, output='sos')

# ---------------- instruments ----------------
def koto(m, dur=2.5, vel=.6, bend=0.0, bright=1.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = mf(m)
    fr = np.ones(n)
    if bend:  # oshi: press string after the pluck
        fr = 1 + (2 ** (bend / 12) - 1) * np.clip((t - .18) / .14, 0, 1)
    ph = 2 * np.pi * f * np.cumsum(fr) / SR
    out = np.zeros(n)
    pos = .17 + rng.random() * .04
    for k in range(1, 18):
        fk = f * k * np.sqrt(1 + .00035 * k * k)
        if fk > 15000: break
        amp = (np.sin(np.pi * k * pos) ** 2 + .03) / k ** 1.05
        out += amp * np.exp(-t * (1.6 + .75 * k ** 1.35) / bright) * np.sin(ph * (fk / f) + rng.random() * 6.28)
    nz = rng.standard_normal(n) * np.exp(-t * 260); out += sosfilt(hp(2500), nz) * .18
    out *= np.clip(t / .002, 0, 1)
    return out * vel * .5

def shaku(m, dur, vel=.5, slide=-1.0, vib=.006, breath=.32):
    n = int(dur * SR); t = np.arange(n) / SR; f = mf(m)
    sl = 2 ** ((slide * np.exp(-t * 18)) / 12)
    v = 1 + vib * np.sin(2 * np.pi * 5.1 * t) * np.clip((t - .35) / .4, 0, 1)
    ph = 2 * np.pi * f * np.cumsum(sl * v) / SR
    tone = np.sin(ph) + .32 * np.sin(2 * ph) + .1 * np.sin(3 * ph) + .04 * np.sin(4 * ph)
    nz = rng.standard_normal(n)
    br = sosfilt(bp(f * 1.2, min(f * 4, 9000)), nz) * breath
    chiff = sosfilt(hp(2000), nz) * np.exp(-t * 35) * .6
    a = min(.14, dur * .3); r = min(.35, dur * .4)
    env = np.clip(t / a, 0, 1) * np.clip((dur - t) / r, 0, 1) * (1 + .15 * np.sin(np.pi * np.clip(t / dur, 0, 1)))
    return (tone * .5 + br + chiff) * env * vel * .45

def taiko(kind='o', vel=.8):
    f0, dur, modes = {'o': (52, 2.2, [1, 1.59, 2.14, 2.3]), 'c': (98, 1.0, [1, 1.59, 2.14, 2.65]), 's': (330, .28, [1, 1.47, 2.1])}[kind]
    n = int(dur * SR); t = np.arange(n) / SR
    out = np.zeros(n)
    for i, r in enumerate(modes):
        fr = f0 * r * (1 + .45 * np.exp(-t * 28))
        out += np.sin(2 * np.pi * np.cumsum(fr) / SR) * np.exp(-t * (3.2 + i * 2.4) * (2.6 if kind == 's' else 1)) / (1 + i * .9)
    nz = rng.standard_normal(n)
    thump = sosfilt(lp(500 if kind != 's' else 2500), nz) * np.exp(-t * (30 if kind != 's' else 60)) * 1.4
    click = sosfilt(hp(3000), nz) * np.exp(-t * 400) * (.28 if kind == "s" else .14)
    return (out + thump + click) * vel * (.9 if kind == 'o' else .6)

def saw_voice(f, n, t, maxh=24, fm=None):
    out = np.zeros(n); ph0 = rng.random() * 6.28
    ph = 2 * np.pi * f * (np.cumsum(fm) / SR if fm is not None else t)
    for k in range(1, maxh):
        if f * k > 9000: break
        out += np.sin(ph * k + ph0 * k) / k
    return out

def strings(ms, dur, vel=.4, att=.7, rel=1.2, cutoff=2600):
    n = int((dur + rel) * SR); t = np.arange(n) / SR; out = np.zeros(n)
    for m in ms:
        for d in (-.09, 0, .08):
            f = mf(m) * 2 ** (d / 12)
            out += saw_voice(f, n, t, 18, 1 + .0025 * np.sin(2 * np.pi * (5 + rng.random()) * t))
    out = sosfilt(lp(cutoff, 2), out)
    env = np.clip(t / att, 0, 1) * np.clip((dur + rel - t) / rel, 0, 1)
    return out * env * vel * .07 / max(1, len(ms) ** .5)

FORM = {'a': [(730, 90), (1090, 110), (2440, 160)], 'o': [(570, 80), (840, 100), (2410, 160)], 'u': [(300, 60), (870, 90), (2240, 150)]}
def choir(ms, dur, vel=.4, vowel='a', att=.9, rel=1.4):
    n = int((dur + rel) * SR); t = np.arange(n) / SR; src = np.zeros(n)
    for m in ms:
        for d in (-.12, -.04, .05, .13):
            f = mf(m) * 2 ** (d / 12)
            src += saw_voice(f, n, t, 30, 1 + .006 * np.sin(2 * np.pi * (4.6 + rng.random()) * t + rng.random() * 6))
    out = np.zeros(n)
    for fc, bw in FORM[vowel]:
        out += sosfilt(bp(fc - bw, fc + bw, 2), src) * (1.0 if fc < 1500 else .45)
    env = np.clip(t / att, 0, 1) * np.clip((dur + rel - t) / rel, 0, 1)
    return out * env * vel * .5 / max(1, len(ms) ** .5)

def bell(m, vel=.4, dur=5.0):
    n = int(dur * SR); t = np.arange(n) / SR; f = mf(m); out = np.zeros(n)
    for r, a, d in [(1, 1, .7), (2.76, .5, 1.3), (5.4, .3, 2.2), (8.93, .15, 3.4), (1.003, .6, .6)]:
        out += a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * d)
    return out * vel * .3 * np.clip(t / .002, 0, 1)

def sub(m, dur, vel=.5):
    n = int(dur * SR); t = np.arange(n) / SR
    return np.sin(2 * np.pi * mf(m) * t) * np.clip(t / .01, 0, 1) * np.clip((dur - t) / .1, 0, 1) * vel * .6

def drone(m, dur, vel=.25):
    n = int(dur * SR); t = np.arange(n) / SR; out = np.zeros(n)
    for d in (-.05, .05):
        out += saw_voice(mf(m) * 2 ** (d / 12), n, t, 12)
    out = sosfilt(lp(420), out)
    return out * np.clip(t / 1.5, 0, 1) * np.clip((dur - t) / 1.5, 0, 1) * vel * .12

def wind(dur, vel=.2):
    n = int(dur * SR); t = np.arange(n) / SR
    nz = sosfilt(bp(300, 1400), rng.standard_normal(n))
    return nz * (.5 + .5 * np.sin(2 * np.pi * .13 * t) ** 2) * vel * .4 * np.clip(t / 2, 0, 1)

# ---------------- mixer ----------------
class Mix:
    def __init__(s, seconds):
        s.L = int(seconds * SR); s.N = s.L + int(6 * SR)
        s.dry = np.zeros((2, s.N)); s.wet = np.zeros((2, s.N))
    def add(s, sig, at, pan=0., send=.3, gain=1.):
        i = int(at * SR)
        if i >= s.L: return
        sig = sig[:s.N - i] * gain
        l, r = np.cos((pan + 1) * np.pi / 4), np.sin((pan + 1) * np.pi / 4)
        s.dry[0, i:i + len(sig)] += sig * l; s.dry[1, i:i + len(sig)] += sig * r
        s.wet[0, i:i + len(sig)] += sig * l * send; s.wet[1, i:i + len(sig)] += sig * r * send
    def render(s, name, rt=2.4, wetgain=.55):
        n = int(rt * 1.4 * SR); t = np.arange(n) / SR
        out = s.dry.copy()
        for ch in range(2):
            ir = rng.standard_normal(n) * np.exp(-t * 6.9 / rt)
            ir = sosfilt(lp(5200), ir); ir[:int(.018 * SR)] = 0; ir /= np.sqrt(np.sum(ir ** 2))
            out[ch] += fftconvolve(s.wet[ch], ir)[:s.N] * wetgain
        # seamless loop: fold the tail into the start
        loop = out[:, :s.L].copy(); tail = out[:, s.L:]
        loop[:, :tail.shape[1]] += tail[:, :s.L]
        loop = sosfilt(hp(28), loop, axis=1)
        loop /= np.max(np.abs(loop)) + 1e-9
        loop = np.tanh(loop * 1.25) / np.tanh(1.25) * .93
        pcm = (loop.T * 32767).astype(np.int16)
        p = subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 's16le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'libmp3lame', '-b:a', '160k', f'music/{name}.mp3'], input=pcm.tobytes())
        print(name, s.L / SR, 's', 'ok' if p.returncode == 0 else 'FAIL')
