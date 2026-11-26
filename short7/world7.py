"""Short 7 world: bright sunny town, the puppy, the three characters, animated crowd (no collisions)."""
import math, random, sys
import numpy as np
sys.path.insert(0, 'src'); sys.path.insert(0, 'short2')
from world import *
from chars import *

# ---------------------------------------------------------------- bright day scene
def day_scene():
    sc = Scene(sun=(-.35, -1, -.25), amb=.88, dif=.52, sky=((52, 150, 255), (190, 230, 255)),
               fog=((205, 232, 255), 70, 210, .65), shadow=.5, shadow_col=(40, 60, 30))
    sc.lights = []; sc.glows = []
    return sc

def sun(sc, t):
    glow(sc, (-14, 16, -30), 26, (255, 244, 190), .5)

def clouds(sc, t):
    for i, (x, z, s) in enumerate(((-22, -18, 1.1), (-6, -40, 1.5), (16, -26, .9), (-26, -52, 1.3), (8, -58, 1.0))):
        u = (t * .05 + i * .3) % 1.6 - .3
        cx, cz = x + u * 14, z + u * 6
        sc.sprite((cx, 15 + i * .4, cz), 5.0 * s, 2.2 * s, (255, 255, 255), shadow=False, layer=1, bias=1)
        sc.sprite((cx + 3 * s, 15.3, cz + 1.2 * s), 3.4 * s, 1.8 * s, (255, 255, 255), shadow=False, layer=1, bias=1)
        sc.sprite((cx - 3.4 * s, 15.2, cz - 1.0 * s), 3.2 * s, 1.6 * s, (255, 255, 255), shadow=False, layer=1, bias=1)

# ---------------------------------------------------------------- bright town street
SHOP = [(255, 120, 90), (90, 200, 255), (255, 200, 60), (110, 230, 120), (230, 110, 220), (255, 150, 40), (70, 220, 200), (200, 110, 240)]
def town7(sc, t, walkers=8):
    """Bright pedestrian street. Crowd uses spaced lanes so nobody walks through anyone."""
    base(sc, (96, 190, 90))                                   # grass
    tiles(sc, -14, 14, -60, 16, 3, (205, 200, 190), (196, 190, 182))   # sidewalk
    tiles(sc, -14, 14, -60, -6, 3, (120, 116, 128), (128, 124, 136))    # road
    for z in np.arange(-58, 12, 5): sc.poly([(-.3, .02, z), (-.3, .02, z + 2.5), (.3, .02, z + 2.5), (.3, .02, z)], (255, 220, 80), layer=0, bias=-4)  # road markings
    for i, z in enumerate((10, -2, -14, -26, -38, -50)):
        for sd in (-1, 1):
            k = i * 2 + (sd > 0)
            house(sc, sd * 17.5, z, SHOP[(k * 3 + 1) % 8], '+x' if sd < 0 else '-x',
                  h=10 + (k * 4) % 5, on=1.0, seed=k + 90)
    # shop signs + flower boxes for colour
    for i, z in enumerate((2, -8, -20, -32)):
        sc.box(T(-17.5, 7.0, z), (1.2, 2.2, .2), (255, 255, 255), shadow=False, bias=-.2)
        sc.text((-16.9, 7.0, z - .1), ["OPEN", "PETS", "CAFE", "TOYS"][i % 4], .9, (60, 40, 40), stroke=(255, 255, 255), bias=-.3)
    for i, (x, z) in enumerate(((-13, 2), (-13, -10), (-13, -22), (13, -4), (13, -16), (13, -28))):
        for c in range(3):
            sc.sprite((x + (c - 1) * 1.1, 1.4, z + .6), .3, .3, [(255, 90, 120), (255, 220, 60), (255, 130, 200)][c], shadow=False, bias=-.5)
    for i, (x, z, s) in enumerate(((-15, -4, 1.0), (-15, -18, 1.2), (-15, -34, .9), (15, -10, 1.1), (15, -24, .9), (15, -40, 1.15))):
        tree7(sc, x, z, s, t)
    for i, z in enumerate((-6, -18, -30, -42)):
        for sd in (-1, 1): stringlights(sc, z, 1.0, y=10.5, ph=i, t=t)
    bench(sc, -6.5, -10)
    fountain7(sc, 0, -6, t)
    clouds(sc, t)
    # ---- crowd: 4 lanes (2 walkers each), spaced in z so they never overlap
    lanes = [(-9.8, 0.0), (-8.2, 2.3), (8.2, 1.1), (9.8, 3.4)]
    for li, (x, ph) in enumerate(lanes):
        for j in range(2):
            z = ((t * 1.1 + ph + j * 4.6) % 16) - 8
            yaw = 0 if x < 0 else 180
            w = walk(t + li * .7 + j * .3, rate=1.3, amp=20)
            L = flook(li * 8 + j + 30, kid=(li % 2 == 0), face=dict(eyes='open', mouth='smile'))
            L.update(scale=.72 + ((li + j) % 4) * .04, head=1.16, sleeves='short')
            character(sc, (x, 0, z), yaw, w, L)
    # ---- two mid-side strollers, kept out of the action zone
    for i, (x, ph) in enumerate(((-5.2, 1.0), (5.2, 2.5))):
        z = ((t * .9 + ph) % 14) - 10
        yaw = 0 if x < 0 else 180
        w = walk(t + i * .5, rate=1.2, amp=18)
        L = flook(i + 50, kid=True, face=dict(eyes='open', mouth='smile'))
        L.update(scale=.74, head=1.16, sleeves='short')
        character(sc, (x, 0, z), yaw, w, L)
    # ---- background reactors near the action (fixed, spread out)
    for i, (x, z, yaw) in enumerate(((-6.8, -1.0, 35), (-7.6, -3.6, 30), (6.8, -1.6, -35), (7.6, -4.2, -30))):
        react = .5 + .5 * math.sin(t * 2 + i)
        face = dict(eyes='wide', mouth='open') if react > .75 else dict(eyes='open', mouth='smile')
        L = flook(i + 60, kid=True, face=face)
        L.update(scale=.74, head=1.16, sleeves='short')
        character(sc, (x, 0, z), yaw, dict(idle(t + i)), L)

def tree7(sc, x, z, s=1.0, t=0):
    sway = math.sin(t * 1.3 + x) * 2.0
    bx(sc, x, 2 * s, z, 1.0 * s, 4 * s, 1.0 * s, (130, 84, 50))
    M = T(x, 5.4 * s, z) @ RZ(sway * .004)
    sc.prism(M, 3.2 * s, 3.0 * s, (78, 205, 90), n=14)
    sc.prism(M @ T(-2.2 * s, .4, .4), 2.2 * s, 2.4 * s, (90, 220, 100), n=12)
    sc.prism(M @ T(2.3 * s, .2, -.4), 2.1 * s, 2.3 * s, (84, 212, 95), n=12)

def bench(sc, x, z):
    bx(sc, x, 1.1, z, 4.5, .5, 1.6, (150, 100, 60))
    bx(sc, x, 1.9, z, 4.5, .25, .5, (140, 92, 52))
    for sx in (-1, 1):
        for sz in (-1, 1): bx(sc, x + sx * 1.9, .5, z + sz * .6, .35, 1.0, .35, (110, 74, 42))

def fountain7(sc, x, z, t):
    sc.prism(T(x, .7, z), 3.2, 1.4, (215, 215, 225), n=14)
    sc.prism(T(x, 1.05, z), 2.7, .12, (120, 190, 255), n=14, shadow=False)
    b = abs(math.sin(t * 4)) * .5 + .5
    sc.prism(T(x, 1.55 + b * .7, z), .5, .9 + b * .8, (150, 220, 255), n=10, shadow=False)
    for i in range(6):
        a = t * 3 + i * 1.05
        sc.sprite((x + math.cos(a) * 2.2, 1.4 + math.sin(a * 2) * .5, z + math.sin(a) * 2.2), .18, .18, (200, 235, 255), shadow=False, bias=-2)

# ---------------------------------------------------------------- the puppy (small, Roblox-style)
PUPPY_C = (238, 205, 150); PUPPY_D = (190, 140, 90); COLLAR = (230, 60, 70)
def puppy(sc, pos, yaw, t, s=.62, wag=1.0, cry=0.0, leap=0.0, nuzzle=0.0, tag=1.0):
    """pos = body centre. s scales the whole pup (feet at pos_y - 1.0*s)."""
    M = T(*pos) @ RY(yaw)
    b = abs(math.sin(t * 14)) * .1 * s * wag
    M = M @ T(0, b + leap * s, 0)
    sc.box(M @ T(0, 1.0 * s, 0), (1.0 * s, .85 * s, 1.9 * s), PUPPY_C)                 # body
    for i, (x, z) in enumerate(((-.3, .65), (.3, .65), (-.3, -.65), (.3, -.65))):
        a = 0 if wag < .2 else math.sin(t * 14 + (0 if i in (0, 3) else math.pi)) * 30
        if not cry: sc.box(M @ T(x * s, .7 * s, z * s) @ RX(a) @ T(0, -.34 * s, 0), (.28 * s, .72 * s, .28 * s), PUPPY_D)
    tw = math.sin(t * 16) * 40 * wag
    Mt = M @ T(0, 1.15 * s, -.95 * s) @ RX(-60 + tw)
    sc.box(Mt @ T(0, .35 * s, 0), (.18 * s, .7 * s, .18 * s), PUPPY_C, shadow=False)
    Mh = M @ T(0, 1.35 * s, .95 * s) @ RX(-8 + cry * 10 + nuzzle * -14)
    sc.prism(Mh, .85 * s, .8 * s, PUPPY_C, n=14, decals=[('+z', [
        (ell(-.2, .1, .07, .09, 8), (28, 28, 32)), (ell(.2, .1, .07, .09, 8), (28, 28, 32)),
        (ell(0, -.14, .1, .06, 8), (40, 40, 46)),
        (rect(0, -.28, .18, .05) if cry > .3 else ell(0, -.18, .06, .04, 8), (40, 40, 46))])])
    for sx in (-1, 1):
        sc.box(Mh @ T(sx * .5 * s, .45 * s, -.35 * s) @ RX(-40 + 10 * math.sin(t * 9 + sx)), (.16 * s, .55 * s, .3 * s), PUPPY_D, shadow=False)
    sc.box(Mh @ T(0, -.5 * s, .62 * s), (1.02 * s, .22 * s, .98 * s), COLLAR, shadow=False, bias=-.1)
    if tag > .02:
        gl = .5 + .5 * math.sin(t * 9)
        _tp = xf(Mh, [(0, -.5 * s, .95 * s)])[0]
        sc.sprite(_tp, .22 * s, .22 * s, mix((180, 150, 60), (255, 240, 120), gl), shadow=False, bias=-.2)

def hold_puppy(sc, rc, t, wag=1.0, cry=0.0, leap=0.0, nuzzle=0.0, tag=1.0, off=(-.35, -.4, .5)):
    """Puppy held IN FRONT of the hand: the hand grips the pup's back, they never merge."""
    hp = rc['hand_r']
    p = (hp[0] + off[0], hp[1] + off[1], hp[2] + off[2])
    puppy(sc, p, math.degrees(math.atan2(0, 1)), t, wag=wag, cry=cry, leap=leap, nuzzle=nuzzle, tag=tag)

def leash(sc, a, b, t):
    """Leash cord from point a to point b - a chain of small boxes along the line."""
    a = np.asarray(a, float); b = np.asarray(b, float)
    L = float(np.linalg.norm(b - a))
    n = max(2, int(L / .12))
    for i in range(n + 1):
        u = i / n
        p = a + (b - a) * u
        sc.box(T(*p), (.07, .07, .07), (55, 55, 65), shadow=False, bias=-.2)

# ---------------------------------------------------------------- characters
REDL = dict(shirt=(238, 48, 48), pants=(44, 74, 190), hair=(84, 50, 30), skin=(242, 194, 154),
            scale=.82, head=1.2, sleeves='long', shoes=(250, 250, 250), logo='stripe')
def red(sc, pos, yaw=0, pose=None, face=None, **o):
    L = dict(REDL); L['face'] = face or {}; L.update(o)
    c = character(sc, pos, yaw, pose, L, hero=True)
    sc.box(c['torso'] @ T(0, .75, .5), (.8, .45, .06), (255, 255, 255), shadow=False, bias=-.3)   # hoodie pocket
    sc.box(c['torso'] @ T(0, 1.95, -.6), (1.4, .65, .35), (210, 36, 40), shadow=False)            # hood
    return c

BULLYL = dict(shirt=(60, 64, 150), pants=(70, 70, 80), hair=(48, 40, 34), skin=(236, 182, 138),
              scale=1.02, head=1.1, sleeves='short', shoes=(40, 40, 48), logo=None)
def bully(sc, pos, yaw=0, pose=None, face=None, **o):
    L = dict(BULLYL); L['face'] = face or dict(eyes='wide', mouth='open', brows='up'); L.update(o)
    return character(sc, pos, yaw, pose, L, hero=False)

GIRLL = dict(shirt=(255, 130, 190), pants=(120, 90, 160), hair=(245, 190, 90), skin=(246, 200, 160),
             scale=.72, head=1.2, sleeves='short', shoes=(255, 180, 200), gown=False)
def girl(sc, pos, yaw=0, pose=None, face=None, **o):
    L = dict(GIRLL); L['face'] = face or dict(eyes='happy', mouth='smile', brows='up'); L.update(o)
    c = character(sc, pos, yaw, pose, L)
    Mh = c['head']
    for sx in (-1, 1):
        sw = math.sin(_t_now[0] * 4 + sx) * 6
        sc.box(Mh @ T(sx * .85, .5, -.3) @ RZ(sx * (30 + sw)), (.2, .8, .2), (240, 180, 80), shadow=False, bias=-.3)
    return c

_t_now = [0.0]
def set_t(v): _t_now[0] = v

def crowd_laugh(sc, t, seed=3):
    r = random.Random(seed)
    for i in range(6):
        x = -9.2 + i * 3.4; z = -9.0 - (i % 3) * 2.2
        L = flook(i + 80, kid=True, face=dict(eyes='happy', mouth='open'))
        L.update(scale=.73, head=1.15, sleeves='short')
        pose = dict(idle(t + i * .7)); pose['y'] -= .02 * math.sin(t * 8 + i)
        character(sc, (x, 0, z), 10 + i * 4, pose, L)
