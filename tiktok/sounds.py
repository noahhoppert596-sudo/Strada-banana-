"""Selbst erzeugte Soundeffekte für schnitt.py (keine Lizenzfragen).

pop     – Wort/Text erscheint
klick   – kurzer Klick
tippen  – Tastatur-Geräusch für Überschriften
whoosh  – Übergang zwischen zwei Teilen
riser   – Spannung am Anfang
boom    – Überraschung / großer Moment
"""
import numpy as np, wave

SR = 44100
rng = np.random.default_rng(7)


def _t(d):
    return np.arange(int(d * SR)) / SR


def _env(n, a=0.003, r=None):
    e = np.ones(n)
    k = max(1, int(a * SR)); e[:k] = np.linspace(0, 1, k)
    return e if r is None else e * np.exp(-np.arange(n) / (r * SR))


def _tiefpass(x, cutoff):
    """Einpoliger Tiefpass, cutoff in Hz (Zahl oder Array pro Sample)."""
    c = np.broadcast_to(np.asarray(cutoff, float), x.shape)
    a = 1 - np.exp(-2 * np.pi * c / SR)
    y = np.empty_like(x); s = 0.0
    for i in range(len(x)):
        s += a[i] * (x[i] - s); y[i] = s
    return y


def pop():
    t = _t(0.09)
    f = 950 * np.exp(-t * 28) + 260
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(len(t), 0.001, 0.025)
    return x * 0.9


def klick():
    n = int(0.018 * SR)
    x = rng.standard_normal(n)
    x = x - _tiefpass(x, 2500)
    return x * _env(n, 0.0005, 0.004) * 1.3


def tippen(dauer):
    x = np.zeros(int(dauer * SR) + SR // 10)
    t = 0.0
    while t < dauer:
        k = klick() * rng.uniform(.5, 1)
        i = int(t * SR); x[i:i + len(k)] += k[:len(x) - i]
        t += rng.uniform(0.045, 0.11)
    return x


def whoosh(dauer=0.45):
    t = _t(dauer); n = len(t)
    x = rng.standard_normal(n)
    p = t / dauer
    cut = 300 + 5200 * np.sin(np.pi * p) ** 2
    y = _tiefpass(x, cut) - _tiefpass(x, 150)
    hülle = np.sin(np.pi * p) ** 1.5
    return y * hülle * 0.55


def riser(dauer=1.2):
    t = _t(dauer); p = t / dauer
    f = 180 + 900 * p ** 2
    ton = np.sin(2 * np.pi * np.cumsum(f) / SR) * 0.25 + np.sin(2 * np.pi * np.cumsum(f * 1.5) / SR) * 0.12
    rausch = _tiefpass(rng.standard_normal(len(t)), 400 + 6000 * p) * 0.35
    hülle = p ** 2 * (1 - np.clip((p - .97) / .03, 0, 1))
    return (ton + rausch) * hülle


def boom():
    t = _t(0.9)
    f = 75 * np.exp(-t * 3) + 38
    x = np.sin(2 * np.pi * np.cumsum(f) / SR) * _env(len(t), 0.002, 0.28)
    schlag = _tiefpass(rng.standard_normal(len(t)), 900) * _env(len(t), 0.0005, 0.04) * 1.5
    return np.tanh((x + schlag) * 1.6) * 0.9


EFFEKTE = {"pop": pop, "klick": klick, "whoosh": whoosh, "riser": riser, "boom": boom}


def spur(ereignisse, laenge, pfad, lautstaerke=0.55):
    """ereignisse: Liste (zeit_s, samples) → Stereo-WAV mit Gesamtlänge laenge."""
    out = np.zeros(int(laenge * SR) + 1)
    for zeit, x in ereignisse:
        i = max(0, int(zeit * SR))
        if i >= len(out):
            continue
        x = x[:len(out) - i]
        out[i:i + len(x)] += x
    out *= lautstaerke
    out = np.tanh(out * 1.2) / 1.2
    pcm = (np.clip(out, -1, 1) * 32767).astype(np.int16)
    with wave.open(pfad, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(np.repeat(pcm, 2).tobytes())
