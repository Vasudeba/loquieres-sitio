"""Música original para el Reel de Lo quieres (pop alegre, 120 BPM, Do mayor) + efectos de compra.
Todo se sintetiza aquí: sin muestras ni música de terceros."""
import numpy as np
from scipy.signal import butter, lfilter
from scipy.io import wavfile

SR = 44100
DUR = 18.0
N = int(SR * DUR)
rng = np.random.default_rng(7)
L = np.zeros(N); R = np.zeros(N)

BPM = 120; BEAT = 60 / BPM; OFF = 0.2          # compases empiezan en 0.2, 2.2, 4.2 ...
DROP = 4.2                                      # entra "compara." y el ritmo completo
def midi(m): return 440 * 2 ** ((m - 69) / 12)

def add(sig, t0, gain=1.0, pan=0.0):
    i = int(round(t0 * SR))
    if i >= N: return
    s = sig[: N - i] * gain
    L[i:i + len(s)] += s * np.sqrt((1 - pan) / 2) * 1.414
    R[i:i + len(s)] += s * np.sqrt((1 + pan) / 2) * 1.414

def tt(d): return np.arange(int(d * SR)) / SR
def lp(x, fc, o=2): b, a = butter(o, fc / (SR / 2)); return lfilter(b, a, x)
def hp(x, fc, o=2): b, a = butter(o, fc / (SR / 2), 'high'); return lfilter(b, a, x)
def bp(x, lo, hi): b, a = butter(2, [lo / (SR / 2), hi / (SR / 2)], 'band'); return lfilter(b, a, x)

# ---------- instrumentos ----------
def kick():
    t = tt(0.45); f = 50 + 110 * np.exp(-t * 28)
    ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t * 7) + 0.3 * np.exp(-t * 300) * rng.standard_normal(len(t)) * 0.3

def clap():
    t = tt(0.25); n = bp(rng.standard_normal(len(t)), 900, 3500)
    env = np.exp(-t * 22)
    for d in (0.0, 0.012, 0.024): env += 0.6 * np.exp(-np.clip(t - d, 0, None) * 120) * (t >= d)
    return n * env * 0.5

def hat(open_=False):
    t = tt(0.25 if open_ else 0.06); n = hp(rng.standard_normal(len(t)), 7000)
    return n * np.exp(-t * (22 if open_ else 70))

def pluck(f, d=0.45):
    t = tt(d); s = np.zeros(len(t))
    for k, a in ((1, 1), (2, .5), (3, .25), (4, .12)):
        s += a * np.sin(2 * np.pi * f * k * t) * np.exp(-t * (5 + 3 * k))
    return s * np.minimum(1, t / 0.003)

def bass(f, d):
    t = tt(d); s = np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2 * f * t)
    env = np.minimum(1, t / 0.005) * np.minimum(1, (d - t) / 0.02) * np.exp(-t * 2)
    return lp(s * env, 900)

def pad(notes, d):
    t = tt(d); s = np.zeros(len(t))
    for m in notes:
        for det in (-0.12, 0.0, 0.12):
            f = midi(m + det); ph = (f * t + rng.random()) % 1
            s += 2 * ph - 1                              # diente de sierra
    s = lp(s / (len(notes) * 3), 1800, 2)
    env = np.minimum(1, t / 0.25) * np.minimum(1, (d - t) / 0.3)
    return s * env

def bell(f, d=1.6):
    t = tt(d); s = np.zeros(len(t))
    for r, a, dec in ((1, 1, 3), (2.76, .45, 5), (5.4, .25, 8), (8.9, .12, 12)):
        s += a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * dec)
    return s * np.minimum(1, t / 0.002)

def kaching():
    """Caja registradora: 'ka' (golpe mecánico) + 'ching' (dos campanas)."""
    t = tt(0.08); ka = bp(rng.standard_normal(len(t)), 1500, 6000) * np.exp(-t * 60)
    out = np.zeros(int(1.8 * SR)); out[:len(ka)] += ka * 0.8
    b1 = bell(midi(96)); b2 = bell(midi(100))
    i = int(0.07 * SR); out[i:i + len(b1)] += b1[: len(out) - i] * 0.5
    i = int(0.16 * SR); out[i:i + len(b2)] += b2[: len(out) - i] * 0.5
    return out

def whoosh(d=0.7):
    t = tt(d); n = rng.standard_normal(len(t))
    # barrido de filtro: mezcla de bandas según el tiempo
    lo = bp(n, 300, 1200); mid = bp(n, 1200, 4000); hi = bp(n, 4000, 10000)
    x = t / d
    s = lo * (1 - x) + mid * np.sin(np.pi * x) + hi * x
    env = np.sin(np.pi * np.clip(x, 0, 1)) ** 2
    return s * env

def riser(d):
    t = tt(d); n = hp(rng.standard_normal(len(t)), 2000)
    f = 200 * 2 ** (t / d * 3); ph = 2 * np.pi * np.cumsum(f) / SR
    return (n * 0.5 + np.sin(ph) * 0.3) * (t / d) ** 2

def tick():
    t = tt(0.03); return np.sin(2 * np.pi * 2200 * t) * np.exp(-t * 150)

def pop():
    t = tt(0.15); f = 400 + 900 * np.exp(-t * 40); ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t * 25)

# ---------- armonía: Do – Sol – Lam – Fa (un compás cada uno) ----------
CH = [(48, [60, 64, 67]), (43, [59, 62, 67]), (45, [60, 64, 69]), (41, [60, 65, 69])]
ARP = [0, 1, 2, 1, 2, 0, 1, 2]                     # índices de nota por corchea
MEL_UP = 12

musica = []  # (tipo, señal, t0, gain, pan)
bar = 0
while True:
    t0 = OFF + bar * 4 * BEAT
    if t0 >= 16.2: break
    root, notes = CH[bar % 4]
    # pad (suave en la intro, más presente después)
    g = 0.22 if t0 < DROP else 0.16
    add(pad(notes, 4 * BEAT + 0.3), t0, g, 0)
    # arpegio pluck en corcheas, con eco a la derecha
    for k in range(8):
        tk = t0 + k * BEAT / 2
        m = notes[ARP[k]] + MEL_UP
        gain = 0.16 if t0 < DROP else 0.2
        add(pluck(midi(m)), tk, gain, -0.25)
        add(pluck(midi(m)), tk + 0.375, gain * 0.35, 0.6)
    if t0 >= DROP:
        for k in range(4):                         # bombo en cada tiempo
            add(kick(), t0 + k * BEAT, 0.9)
        for k in (1, 3):                           # palmada en 2 y 4
            add(clap(), t0 + k * BEAT, 0.45, 0.05)
        for k in range(8):                         # hi-hat
            add(hat(open_=(k % 2 == 1)), t0 + k * BEAT / 2, 0.06 if k % 2 else 0.05, 0.3)
        pat = [0, 0, 12, 0, 0, 12, 0, 7]           # bajo en corcheas
        for k in range(8):
            add(bass(midi(root + pat[k]), BEAT / 2 - 0.02), t0 + k * BEAT / 2, 0.38)
    bar += 1

# preparación antes de la entrada (3.2 – 4.2): hi-hats en semicorcheas + subida
for k in range(8):
    add(hat(), 3.2 + k * BEAT / 4, 0.04 + 0.01 * k, 0.3)
add(riser(1.0), 3.2, 0.25)

# acorde final en 16.2 (Do) que se queda sonando
add(kick(), 16.2, 1.0)
add(pad([60, 64, 67, 72], 1.8), 16.2, 0.25)
for i, m in enumerate([72, 76, 79, 84]):
    add(pluck(midi(m), 1.4), 16.2 + i * 0.06, 0.18, -0.2 + 0.15 * i)

# ---------- efectos sincronizados con el video ----------
for tw in (3.2, 6.6, 10.8, 14.6):                 # cambio de escena
    add(whoosh(0.7), tw - 0.45, 0.22)
add(bell(midi(91), 1.0), DROP, 0.12)               # "compara."
add(pop(), 7.3, 0.35)                              # aparece el VS
for tk in (8.1, 8.9, 9.7):                         # aparece cada fila de la tabla
    add(pop(), tk, 0.18)
for i in range(6):                                 # aparece cada categoría
    add(pop(), 10.8 + 0.8 + 0.22 * i, 0.2, (-0.3 if i % 2 == 0 else 0.3))
add(kaching(), 13.1, 0.45)                         # "...y mucho más"
add(kaching(), 15.75, 0.4)                         # "Enlace en el perfil"

# ---------- mezcla ----------
# compresión tipo "sidechain": la música respira con el bombo después de la entrada
st = np.zeros(N)
t_all = np.arange(N) / SR
duck = np.ones(N)
k = 0
while True:
    tk = DROP + k * BEAT
    if tk > 16.2: break
    i = int(tk * SR); seg = t_all[i:] - tk
    d = 1 - 0.35 * np.exp(-seg * 10)
    duck[i:] = np.minimum(duck[i:], np.where(seg < 0.5, d, 1))
    k += 1
mix = np.stack([L, R])
mix *= duck
# entrada y salida suaves
fade = np.ones(N); fi = int(0.05 * SR); fo = int(1.2 * SR)
fade[:fi] = np.linspace(0, 1, fi); fade[-fo:] = np.linspace(1, 0, fo) ** 1.5
mix *= fade
mix = hp(mix, 30)
mix = np.tanh(mix * 1.1) / np.tanh(1.1)            # limitador suave
mix *= 0.89 / np.max(np.abs(mix))                   # pico a -1 dBFS
rms = 20 * np.log10(np.sqrt(np.mean(mix ** 2)))
print(f"pico -1.0 dBFS, RMS {rms:.1f} dBFS")
wavfile.write("/home/claude/atinada/reel/musica.wav", SR, (mix.T * 32767).astype(np.int16))
