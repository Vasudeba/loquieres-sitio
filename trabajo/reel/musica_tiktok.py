"""Pista original para el video-carrusel de TikTok de Lo quieres.
Estilo house tropical actual: 120 BPM, La menor (Lam–Fa–Do–Sol), marimba pegajosa,
bombo 4x4, bajo en contratiempo, shaker y acordes "stab". Todo sintetizado aquí.
Cambio de imagen cada 2 compases (4 s); 11 imágenes; final que se queda sonando."""
import numpy as np
from scipy.signal import butter, lfilter
from scipy.io import wavfile

SR = 44100
BPM = 120; BEAT = 60 / BPM; BAR = 4 * BEAT        # 2 s por compás
SLIDE = 2 * BAR                                    # 4 s por imagen
NSL = 11
END = (NSL - 1) * SLIDE                            # 40 s: acorde final (última imagen)
DUR = END + 6.0                                    # 46 s
N = int(SR * DUR)
rng = np.random.default_rng(11)
L = np.zeros(N); R = np.zeros(N)

def midi(m): return 440 * 2 ** ((m - 69) / 12)
def tt(d): return np.arange(int(d * SR)) / SR
def lp(x, fc, o=2): b, a = butter(o, fc / (SR / 2)); return lfilter(b, a, x)
def hp(x, fc, o=2): b, a = butter(o, fc / (SR / 2), 'high'); return lfilter(b, a, x)
def bp(x, lo, hi): b, a = butter(2, [lo / (SR / 2), hi / (SR / 2)], 'band'); return lfilter(b, a, x)

def add(sig, t0, gain=1.0, pan=0.0):
    i = int(round(t0 * SR))
    if i >= N or i < 0: return
    s = sig[: N - i] * gain
    L[i:i + len(s)] += s * np.sqrt((1 - pan) / 2) * 1.414
    R[i:i + len(s)] += s * np.sqrt((1 + pan) / 2) * 1.414

# ---------- instrumentos ----------
def kick():
    t = tt(0.4); f = 45 + 120 * np.exp(-t * 32)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 8)

def clap():
    t = tt(0.22); n = bp(rng.standard_normal(len(t)), 1000, 4000)
    env = np.exp(-t * 25)
    for d in (0.0, 0.01, 0.022): env += 0.6 * np.exp(-np.clip(t - d, 0, None) * 130) * (t >= d)
    return n * env * 0.5

def hat(open_=False):
    t = tt(0.2 if open_ else 0.05); n = hp(rng.standard_normal(len(t)), 7500)
    return n * np.exp(-t * (25 if open_ else 80))

def shaker():
    t = tt(0.07); n = bp(rng.standard_normal(len(t)), 5000, 11000)
    return n * np.sin(np.pi * t / 0.07) ** 2

def marimba(f, d=0.5):
    t = tt(d)
    s = np.sin(2 * np.pi * f * t) * np.exp(-t * 9) + 0.35 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 30) \
        + 0.12 * np.sin(2 * np.pi * f * 10 * t) * np.exp(-t * 60)
    return s * np.minimum(1, t / 0.002)

def stab(notes, d=0.22):
    t = tt(d); s = np.zeros(len(t))
    for m in notes:
        for det in (-0.1, 0.1):
            ph = (midi(m + det) * t + rng.random()) % 1; s += 2 * ph - 1
    s = lp(s / (len(notes) * 2), 2600)
    return s * np.minimum(1, t / 0.004) * np.exp(-t * 9)

def pad(notes, d, fc=1500):
    t = tt(d); s = np.zeros(len(t))
    for m in notes:
        for det in (-0.12, 0, 0.12):
            ph = (midi(m + det) * t + rng.random()) % 1; s += 2 * ph - 1
    s = lp(s / (len(notes) * 3), fc)
    return s * np.minimum(1, t / 0.3) * np.minimum(1, (d - t) / 0.4)

def bass(f, d):
    t = tt(d); s = np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2 * f * t)
    env = np.minimum(1, t / 0.004) * np.minimum(1, (d - t) / 0.02) * np.exp(-t * 3)
    return lp(s * env, 700)

def whoosh(d=0.6):
    t = tt(d); n = rng.standard_normal(len(t)); x = t / d
    s = bp(n, 300, 1200) * (1 - x) + bp(n, 1200, 4000) * np.sin(np.pi * x) + bp(n, 4000, 10000) * x
    return s * np.sin(np.pi * x) ** 2

def riser(d):
    t = tt(d); n = hp(rng.standard_normal(len(t)), 1500)
    ph = 2 * np.pi * np.cumsum(220 * 2 ** (t / d * 3)) / SR
    return (n * 0.5 + np.sin(ph) * 0.25) * (t / d) ** 2

def bell(f, d=1.4):
    t = tt(d); s = np.zeros(len(t))
    for r, a, dec in ((1, 1, 3), (2.76, .45, 5), (5.4, .25, 8)):
        s += a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * dec)
    return s * np.minimum(1, t / 0.002)

def kaching():
    t = tt(0.08); ka = bp(rng.standard_normal(len(t)), 1500, 6000) * np.exp(-t * 60)
    out = np.zeros(int(1.6 * SR)); out[:len(ka)] += ka * 0.8
    for dt, m in ((0.07, 96), (0.16, 100)):
        b = bell(midi(m)); i = int(dt * SR); out[i:i + len(b)] += b[: len(out) - i] * 0.5
    return out

# ---------- armonía y gancho ----------
# Lam – Fa – Do – Sol (un compás cada uno)
CH = [(45, [57, 60, 64]), (41, [57, 60, 65]), (48, [55, 60, 64]), (43, [55, 59, 62])]
# gancho de marimba (corcheas; None = silencio), sincopado, en registro agudo
HOOK = [
    [76, None, 72, 76, None, 79, 76, None],
    [77, None, 72, 77, None, 76, 72, None],
    [76, None, 72, 67, None, 72, 76, None],
    [74, None, 71, 74, None, 79, 74, 71],
]

nbars = int(END / BAR)                              # 20 compases de música antes del final
BREAK = (10, 11)                                    # compases 10–11 (20–24 s): respiro
for bar in range(nbars):
    t0 = bar * BAR
    root, notes = CH[bar % 4]
    intro = bar < 2
    brk = bar in BREAK
    full = not intro and not brk
    # pad
    add(pad(notes, BAR + 0.4, 900 if intro or brk else 1600), t0, 0.16 if not full else 0.11)
    # marimba (gancho), con eco
    for k, m in enumerate(HOOK[bar % 4]):
        if m is None: continue
        tk = t0 + k * BEAT / 2
        g = 0.20 if full else 0.15
        add(marimba(midi(m)), tk, g, -0.2)
        add(marimba(midi(m)), tk + 0.375, g * 0.3, 0.5)
    if full:
        for k in range(4): add(kick(), t0 + k * BEAT, 0.95)
        for k in (1, 3): add(clap(), t0 + k * BEAT, 0.42, 0.05)
        for k in range(4): add(hat(True), t0 + k * BEAT + BEAT / 2, 0.07, 0.3)      # hat en contratiempo
        for k in range(16): add(shaker(), t0 + k * BEAT / 4, 0.05 if k % 2 else 0.03, -0.35)
        for k in range(4):                                                          # bajo en contratiempo
            add(bass(midi(root), BEAT / 2 - 0.03), t0 + k * BEAT + BEAT / 2, 0.42)
        for k in (0.75, 1.5, 2.75, 3.5):                                            # stabs sincopados
            add(stab([n + 12 for n in notes]), t0 + k * BEAT, 0.11, 0.25)
    elif brk:
        add(kick(), t0, 0.7)
        for k in range(8): add(shaker(), t0 + k * BEAT / 2, 0.035, -0.35)

# preparación antes de cada entrada fuerte
for drop in (2 * BAR, 12 * BAR):
    for k in range(8): add(hat(), drop - BAR / 2 + k * BEAT / 4, 0.03 + 0.012 * k, 0.3)
    add(riser(BAR), drop - BAR, 0.22)

# final: acorde de La menor con novena + caja registradora
add(kick(), END, 1.0)
add(pad([57, 60, 64, 71], 5.5, 1400), END, 0.22)
for i, m in enumerate([69, 72, 76, 81, 83]):
    add(marimba(midi(m), 1.2), END + i * 0.07, 0.17, -0.3 + 0.15 * i)
add(kaching(), END + 0.9, 0.42)

# whoosh en cada cambio de imagen
for s in range(1, NSL):
    add(whoosh(0.6), s * SLIDE - 0.4, 0.17)

# ---------- mezcla ----------
duck = np.ones(N); t_all = np.arange(N) / SR
for bar in range(nbars):
    if bar < 2 or bar in BREAK: continue
    for k in range(4):
        tk = bar * BAR + k * BEAT; i = int(tk * SR); seg = t_all[i:i + int(0.5 * SR)] - tk
        duck[i:i + len(seg)] = np.minimum(duck[i:i + len(seg)], 1 - 0.32 * np.exp(-seg * 10))
mix = np.stack([L, R]) * duck
fade = np.ones(N); fi = int(0.03 * SR); fo = int(2.5 * SR)
fade[:fi] = np.linspace(0, 1, fi); fade[-fo:] = np.linspace(1, 0, fo) ** 1.5
mix *= fade
mix = hp(mix, 30)
mix = np.tanh(mix * 1.15) / np.tanh(1.15)
mix *= 0.89 / np.max(np.abs(mix))
print(f"duración {DUR:.1f} s, RMS {20*np.log10(np.sqrt(np.mean(mix**2))):.1f} dBFS")
wavfile.write("/home/claude/atinada/reel/musica_tiktok.wav", SR, (mix.T * 32767).astype(np.int16))
