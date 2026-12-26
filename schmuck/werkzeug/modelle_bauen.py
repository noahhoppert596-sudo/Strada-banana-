#!/usr/bin/env python3
"""Wandelt die Netze aus den 3D-Builds in die Modelldateien der Schmuckseite um.

Aufruf: python3 modelle_bauen.py QUELLORDNER ZIELORDNER
Quelle: engel.json, blautopas.json (altes Format) und stern/sonne/stuck/jesus.mesh.txt (preview.mesh).
Ziel:   je Stück eine JSON-Datei mit Teilen, Kopien und benannten Einzelstücken ("pieces").
Punkte und Ecken sind Differenzen zum Vorgänger; Punkt * scale = Millimeter. Alles steht mit Y nach oben.
"""
import base64, gzip, json, math, sys
from pathlib import Path
import numpy as np

SRC, DST = Path(sys.argv[1]), Path(sys.argv[2])
UP = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, -1, 0, 0], [0, 0, 0, 1]], float)   # Z oben -> Y oben

def pts(p): return np.array(p['points']).reshape(-1, 3).cumsum(0).astype(float)
def mat(c): return np.array(c['matrix'], float).reshape(4, 4).T
def volume(p, s):
    P = pts(p) * s; t = P[np.array(p['corners']).cumsum().reshape(-1, 3)]
    return np.einsum('ij,ij->i', t[:, 0], np.cross(t[:, 1], t[:, 2])).sum() / 6   # Vertiefungen zählen negativ
def mid(p):
    P = pts(p); return (P.min(0) + P.max(0)) / 2

def load(name):
    if (SRC / f'{name}.json').exists():
        d = json.loads((SRC / f'{name}.json').read_text()); return d['parts'], d['scale']
    raw = (SRC / f'{name}.mesh.txt').read_text().split(',', 1)[1]
    return json.loads(gzip.decompress(base64.b64decode(raw))), None

def extent(parts, i):
    c = np.array([(mat(k) @ np.append(mid(parts[i]), 1))[:3] for k in parts[i]['copies']])
    return np.ptp(c, 0)

def write(name, parts, scale, names, kinds, rot=None, hosted=()):
    """names: Teil -> Name oder None (gehört zum Stück mit gleicher Lage bzw. nächster Lage)."""
    out, pieces, where = [], [], []
    order = sorted(range(len(parts)), key=lambda i: names[i] is None)
    copies = {}
    for i in order:
        p, m0 = parts[i], np.append(mid(parts[i]), 1); copies[i] = []
        for c in p['copies']:
            M = mat(c)
            if rot is not None: M = rot @ M
            ctr = (M @ m0)[:3]
            if names[i] is None:                       # an das nächste passende Stück hängen
                pool = [j for j, w in enumerate(where) if kinds[i][1] in (None, w[1])]
                k = min(pool, key=lambda j: np.linalg.norm(where[j][0] - ctr))
            else:
                k = len(pieces); where.append((ctr, i))
                pc = {'name': names[i], 'vol': 0}
                if i in hosted:                        # Stein oder Bild sitzt in einem Glied
                    pool = [j for j, w in enumerate(where[:-1]) if w[1] == hosted[i]]
                    pc['host'] = min(pool, key=lambda j: np.linalg.norm(where[j][0] - ctr))
                pieces.append(pc)
            kind = kinds[i][0]
            if isinstance(kind, dict): kind = kind[c['color']]
            if kind not in ('stone', 'picture'): pieces[k]['vol'] += volume(p, scale)
            e = {'matrix': [round(float(x), 5) for x in M.T.flatten()], 'kind': kind, 'piece': k}
            if kind == 'picture': e['color'] = c['color']
            copies[i].append(e)
    for i, p in enumerate(parts):
        out.append({'points': p['points'], 'corners': p['corners'], 'copies': copies[i]})
    for pc in pieces: pc['vol'] = round(pc['vol'], 2)
    vol = sum(pc['vol'] for pc in pieces)
    lo, hi = [], []
    for p in out:
        P = pts(p)
        for c in p['copies']:
            W = P @ mat(c)[:3, :3].T + mat(c)[:3, 3]; lo.append(W.min(0)); hi.append(W.max(0))
    size = (np.max(hi, 0) - np.min(lo, 0)) * scale
    (DST / f'{name}.json').write_text(json.dumps({'scale': scale, 'pieces': pieces, 'parts': out}, separators=(',', ':')))
    count = {}
    for pc in pieces: count[pc['name']] = count.get(pc['name'], 0) + 1
    print(f'{name}: {len(pieces)} Stücke, {vol:.0f} mm³, {vol*10.36/1000:.1f} g Silber, {size.round(1)} mm', count)

M, A, D = ('metal', None), ('accent', None), 'dark'

# Engelskette
P, s = load('engel')
write('engel', P, s,
      ['Engel', None, None, 'Goldrahmen', 'Goldrahmen', 'Engel Mitte', None, None, 'Dreieck', 'Karabiner', 'Endöse', 'Endöse', 'Ring', 'Ring', 'Ring'],
      [M, (D, 0), (D, 0), A, A, M, (D, 5), (D, 5), M, M, M, M, M, A, ({0xcfd1d4: 'metal', 0xd9a441: 'accent'}, None)])

# Blautopas-Kette
P, s = load('blautopas'); BLAU, BS = P, s
BN = ['Dreieck', 'Pyramide', 'Auge', 'Karabiner', 'Endring', 'Blautopas', 'Ring', 'Ring', 'Ring']
BK = [M, M, M, M, M, ('stone', None), M, M, M]
write('blautopas', P, s, BN, BK, hosted={5: 2})

# Gliederkette mit Sternen: Sternmitten liegen laut Entwurf 2 x 70,766 mm auseinander
P, _ = load('stern'); s = 2 * 70.766 / extent(P, 0)[0]
write('sterne', P, s, ['Stern', 'Glied', 'Karabiner', 'Ring'], [M] * 4, rot=UP)

# Sonnen, Bilder, Sterne: Sonnenmitten 2 x 57,627 mm
P, _ = load('sonne'); s = 2 * 57.627 / extent(P, 0)[0]
write('sonnen', P, s, ['Sonne', 'Bildfassung', 'Bild'] + [None] * 11 + ['Stern', 'Karabiner', 'Ring'],
      [M, M, ('picture', None)] + [('picture', 2)] * 11 + [M] * 3, rot=UP, hosted={2: 1})

# Stuckkette: Ringe außen 5,5 und 6,8 mm
P, _ = load('stuck'); s = (5.5 + 6.8) / (np.ptp(pts(P[4]), 0)[0] + np.ptp(pts(P[3]), 0)[0])
write('stuck', P, s, ['Stuck-Ornament', 'Dornenkranz', 'Karabiner', 'Endring', 'Ring'], [M, ('satin', None), M, M, M])

# Jesus-Anhänger: 47 mm hoch
P, _ = load('jesus'); s = 47 / np.ptp(pts(P[0]), 0)[2]
write('jesus', P, s, ['Jesus-Relief'], [M], rot=UP)

# ---------- Blautopas-Armband aus den Original-Gliedern ----------
rings = [mat(c) @ np.append(mid(BLAU[8]), 1) for c in BLAU[8]['copies']]
def joints(i):
    """Mittlere Lage der Ringe links und rechts, in den Achsen des Glieds."""
    L, R, w = [], [], np.ptp(pts(BLAU[i]), 0)[0]; m = mid(BLAU[i])
    for c in BLAU[i]['copies']:
        I = np.linalg.inv(mat(c))
        for r in rings:
            q = (I @ r)[:3]
            if abs(q[1] - m[1]) < 120 and abs(q[0]) < w * .22: L.append(q)
            if abs(q[1] - m[1]) < 120 and abs(q[0] - w) < w * .22: R.append(q)
    a, b = np.mean(L, 0), np.mean(R, 0); y = (a[1] + b[1]) / 2
    return np.array([a[0], y, m[2]]), np.array([b[0], y, m[2]])
J = {i: joints(i) for i in (0, 1, 2)}
w = np.ptp(pts(BLAU[3]), 0); mc = mid(BLAU[3])
half = np.ptp(pts(BLAU[8]), 0)[0] / 2 - 20                      # Ring greift in die Öse
J[3] = (np.array([20., mc[1], mc[2]]), np.array([w[0] - 20., mc[1], mc[2]]))
seq = [0, 2, 1, 2, 0, 2, 1, 2, 0, 2, 3]                          # Dreieck, Auge, Pyramide, Auge ... Karabiner
chord = [J[i][1][0] - J[i][0][0] for i in seq]
lo, hi = max(chord) / 2 + 1, 1e5
for _ in range(80):
    r = (lo + hi) / 2
    if sum(2 * math.asin(c / 2 / r) for c in chord) > 2 * math.pi: lo = r
    else: hi = r
new = [dict(points=p['points'], corners=p['corners'], copies=[]) for p in BLAU]
def frame(x, z, o):
    F = np.eye(4); F[:3, 0] = x; F[:3, 1] = [0, 1, 0]; F[:3, 2] = z; F[:3, 3] = o; return F
ang = [2 * math.asin(c / 2 / r) for c in chord]
a = -sum(ang[:5]) - ang[5] / 2                                    # mittleres Glied zeigt nach vorn
stone_rel = min((np.linalg.inv(mat(BLAU[2]['copies'][0])) @ mat(c) for c in BLAU[5]['copies']), key=lambda q: np.linalg.norm(q[:3, 3]))
for i, da in zip(seq, ang):
    p0 = r * np.array([math.sin(a), 0, math.cos(a)]); p1 = r * np.array([math.sin(a + da), 0, math.cos(a + da)])
    x = (p1 - p0) / np.linalg.norm(p1 - p0); z = np.cross(x, [0, 1, 0])
    F = frame(x, z, p0); T = np.eye(4); T[:3, 3] = -J[i][0]
    B = F @ T; new[i]['copies'].append({'matrix': B.T.flatten().tolist(), 'color': 0})
    if i == 2: new[5]['copies'].append({'matrix': (B @ stone_rel).T.flatten().tolist(), 'color': 0})
    T2 = np.eye(4); T2[:3, 3] = -mid(BLAU[8])
    zr = np.array([math.sin(a), 0, math.cos(a)]); xr = np.array([math.cos(a), 0, -math.sin(a)])
    new[8]['copies'].append({'matrix': (frame(xr, zr, p0) @ T2).T.flatten().tolist(), 'color': 0})
    a += da
keep = [i for i in range(9) if new[i]['copies']]
print('Armband: Länge', round(sum(chord) * BS, 1), 'mm, Radius', round(r * BS, 1), 'mm')
write('armband', [new[i] for i in keep], BS, [BN[i] for i in keep], [BK[i] for i in keep], hosted={keep.index(5): keep.index(2)})
