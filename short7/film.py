"""Short 7: 'He Said I Stole His Dog…' - shots (rebuilt, properly framed), clean captions, renderer."""
import json, math, random, sys, os
sys.path.insert(0, 'src'); sys.path.insert(0, 'short2'); sys.path.insert(0, 'short7')
import numpy as np
from PIL import Image, ImageDraw
from world import *
import world7
from world7 import *

LG = "fonts/LuckiestGuy-Regular.ttf"
TL = json.load(open("build/s7/timeline.json")); P = TL["lines"]; FPS = 24
def ps(i): return P[i]["t0"]
def pe(i): return P[i]["t1"]
LEAD = 0.06
def cut(i): return ps(i) - LEAD
END = pe(20) + .75; DUR = END + .15
def talk(t, spk):
    for p in P:
        if p['spk'] == spk and p['t0'] - .02 <= t <= p['t1']: return .25 + .75 * abs(math.sin(t * 23))
    return None
def pulse(lt, t0, d=.25): return clamp(1 - (lt - t0) / d) if lt >= t0 else 0.0
def yaw_to(p, q): return math.degrees(math.atan2(q[0] - p[0], q[2] - p[2]))
def F(spk, t, **f):
    tk = talk(t, spk)
    if tk is not None: f = dict(f); f['talk'] = tk
    return f

# ---------------------------------------------------------------- captions (clean shorts 1-3 style)
SPK = dict(R=((255, 255, 255), (255, 226, 50)), B=((150, 205, 255), (60, 150, 255)), G=((255, 230, 245), (230, 110, 170)))
def _groups():
    G_ = []
    for p in P:
        words = p['text'].split(); n = len(words); dur = max(.01, p['t1'] - p['t0'])
        wts = [p['t0'] + dur * i / n for i in range(n + 1)]
        cur = []
        for i, w in enumerate(words):
            if cur and (len(cur) >= 3 or sum(len(x) for x in cur) + len(w) > 13):
                g0 = wts[i - len(cur)]; g1 = wts[i]
                G_.append((cur, p['spk'], g0, g1, [(g0 + (g1 - g0) * q / len(cur), g0 + (g1 - g0) * (q + 1) / len(cur)) for q in range(len(cur))]))
                cur = []
            cur.append(w)
        if cur:
            g0 = wts[n - len(cur)]; g1 = wts[n]
            G_.append((cur, p['spk'], g0, g1, [(g0 + (g1 - g0) * q / len(cur), g0 + (g1 - g0) * (q + 1) / len(cur)) for q in range(len(cur))]))
    return G_
GROUPS = _groups()
def captions(img, t):
    for gi, (g, spk, t0, t1, wwins) in enumerate(GROUPS):
        if t0 - .04 <= t < t1 + .14:
            if gi + 1 < len(GROUPS): t1 = min(t1, GROUPS[gi + 1][2] - .04)
            if t0 <= t < t1 and t < END: break
    else: return img
    k = clamp((t - t0) / .09); sc_ = .78 + .22 * ease_out(k) + .06 * math.sin(k * math.pi)
    size = int((112 if spk != 'R' else 104) * sc_); f = font(size, LG); dr = ImageDraw.Draw(img)
    words = [w.upper() for w in g]
    widths = [dr.textlength(w, font=f) for w in words]; sp = size * .26
    lines = [[]]; lw = 0
    for i, wd in enumerate(widths):
        if lines[-1] and lw + wd > W * .86: lines.append([]); lw = 0
        lines[-1].append(i); lw += wd + sp
    y = int(H * .715) - (len(lines) - 1) * size * .55
    base, hi = SPK[spk]
    for ln in lines:
        tw_ = sum(widths[i] for i in ln) + sp * (len(ln) - 1); x = (W - tw_) / 2
        for i in ln:
            a, b_ = wwins[i]; act = a - .03 <= t < b_ + .03 or (i == len(g) - 1 and t >= a)
            dr.text((x + 5, y + 7), words[i], font=f, fill=(0, 0, 0), anchor='ls', stroke_width=int(size * .1), stroke_fill=(0, 0, 0))
            dr.text((x, y), words[i], font=f, fill=hi if act else base, anchor='ls', stroke_width=int(size * .1), stroke_fill=(12, 12, 16))
            x += widths[i] + sp
        y += size * 1.1
    return img

# ---------------------------------------------------------------- overlays (subtle, no flash/shake)
def PP(**k):
    d = dict(sat=1.28, bloom=.38, vig=.14, con=1.05, tint=(1.04, 1.0, .97)); d.update(k); return d

# ---------------------------------------------------------------- shots
# Framing: wide shots use fov 52 at z~12-13 (fits the whole street + 3 characters),
# medium fov 48-50 at z~9-10, close fov 40 at z~5-8 (puppy + tag readable, never fills the frame).
PULL = 1.35
class Cam2(Cam):
    def __init__(s, pos, target, fov=40, roll=0, pull=None):
        pos = V(*pos); target = V(*target); Cam.__init__(s, target + (pos - target) * (pull or PULL), target, fov, roll)

def A0(lt, d, t):       # 0-3.6: hook - pickup, grab, scream
    set_t(t)
    sc = day_scene(); town7(sc, t); sun(sc, t)
    lift = ease_out(clamp(lt / .5))
    pose = dict(al=(55 + 25 * lift, 8), ar=(-50 - 20 * lift, 18), head=(8, 4), y=-.45 + .3 * lift,
                ll=22, lr=-22)
    rc = red(sc, (-.4, 0, 3.1), 10, pose, F('R', t, eyes='open', mouth='smile', brows='up'))
    # puppy on the ground, lifted to the hand
    pw = (rc['hand_r'][0], .12 + lift * (rc['hand_r'][1] - .12), rc['hand_r'][2] + .55)
    puppy(sc, pw, yaw_to(pw, (pw[0], pw[1], pw[2] + 1)), t, wag=.4 + .6 * lift, cry=1 - .8 * lift, tag=.3 + .7 * lift)
    # bully lunging in, arm reaching across to grab Red's arm (bodies stay apart)
    grab = pulse(lt, .15, .35)
    bc = bully(sc, (-2.4, 0, 3.6), yaw_to((-2.4, 0, 3.6), (-.4, 0, 3.1)),
               dict(al=(105 + grab * 15, 14), ar=(-30, 30), head=(12, -8), y=.03 * math.sin(t * 9),
                    ll=12, lr=-12), F('B', t, **SCREAM))
    cam = Cam2(V(.6, 4.3, lerp(12.6, 11.8, ease_out(lt / d))), V(-1.3, 3.0, 2.9), 52)
    return sc, cam, PP()

def A1a(lt, d, t):      # 3.6-6.2: wide - shake, crowd, puppy
    set_t(t)
    sc = day_scene(); town7(sc, t); sun(sc, t)
    rc = red(sc, (-.4, 0, 3.0), 10, dict(al=(60, 10), ar=(-45, 20), head=(6, 4), y=-.15, ll=14, lr=-14),
             F('R', t, eyes='wide', mouth='o', brows='up'))
    hold_puppy(sc, rc, t, wag=1.2, cry=.6, tag=1)
    bc = bully(sc, (-2.4, 0, 3.5), yaw_to((-2.4, 0, 3.5), (-.4, 0, 3.0)),
               dict(al=(95, 12), ar=(-25, 30), head=(12, -8), y=.03 * math.sin(t * 8), ll=12, lr=-12),
               F('B', t, **SCREAM))
    crowd_laugh(sc, t, 7)
    cam = Cam2(V(.2, 4.5, lerp(13.2, 12.6, lt / d)), V(-1.2, 3.0, 2.9), 52)
    return sc, cam, PP()

def A1b(lt, d, t):      # 6.2-8.4: bully confident, push-in on the question
    set_t(t)
    sc = day_scene(); town7(sc, t); sun(sc, t)
    bc = bully(sc, (-2.4, 0, 3.4), yaw_to((-2.4, 0, 3.4), (-.4, 0, 3.0)),
               dict(al=(45, 20), ar=(-20, 30), head=(6, -4), y=.02 * math.sin(t * 7), ll=8, lr=-8),
               F('B', t, eyes='open', mouth='grin', brows='up'))
    k = ease_out(clamp((lt - .2) / (d - .2)))
    rc = red(sc, (-.3, 0, 3.0), 10, dict(al=(55, 10), ar=(-40, 18), head=(10, 4), y=.02 * math.sin(t * 8), ll=6, lr=-6),
             F('R', t, eyes='wide', mouth='o', brows='up'))
    hold_puppy(sc, rc, t, wag=.8, cry=.3, tag=1)
    cam = Cam2(V(-1.2, 3.7, lerp(10.6, 9.6, k)), V(-1.7, 2.9, 2.8), 50)
    return sc, cam, PP()

def C(lt, d, t):        # 8.4-14.6: three wrong names, crowd laughing
    set_t(t)
    sc = day_scene(); town7(sc, t); sun(sc, t)
    rc = red(sc, (-.3, 0, 3.0), 10, dict(al=(50, 12), ar=(-35, 18), head=(4, 4), y=.02 * math.sin(t * 9), ll=6, lr=-6),
             F('R', t, eyes='wide', mouth='o', brows='up'))
    hold_puppy(sc, rc, t, wag=1.4, cry=.2, tag=1)
    guess = clamp(lt / d * 3)
    fi = int(guess); lf = guess - fi
    ang = [-8, 6, -3][min(fi, 2)]
    bc = bully(sc, (-2.4, 0, 3.4), yaw_to((-2.4, 0, 3.4), (-.3, 0, 3.0)),
               dict(al=(55 + 25 * math.sin(t * 14), 20), ar=(-20 - 20 * lf, 30),
                    head=(14 * math.sin(t * 12) + ang, -6 - 10 * lf), y=.04 * math.sin(t * 9), ll=8, lr=-8),
               F('B', t, **(SCREAM if fi == 0 else dict(eyes='wide', mouth='open', brows='up'))))
    crowd_laugh(sc, t, 11 + fi)
    cam = Cam2(V(-1.9, 3.5, lerp(9.8, 9.0, ease_out(clamp(lt / d)))), V(-2.4, 2.8, 2.8), 46)
    return sc, cam, PP(sat=1.3, bloom=.42)

def D(lt, d, t):        # 14.6-17.4: the tag glints "Biscuit" (readable, puppy never fills the frame)
    set_t(t)
    sc = day_scene(); town7(sc, t); sun(sc, t)
    rc = red(sc, (-.3, 0, 3.0), 10, dict(al=(45, 10), ar=(-40, 18), head=(2, 2), y=.02 * math.sin(t * 8), ll=6, lr=-6),
             F('R', t, eyes='wide', mouth='o', brows='up'))
    hold_puppy(sc, rc, t, wag=.5, cry=.1, tag=1 + .8 * math.sin(t * 9))
    k = ease_out(clamp(lt / .6))
    cam = Cam2(V(-.1, 2.7, lerp(8.2, 7.2, k)), V(-.1, 2.0, 3.0), 40)
    return sc, cam, PP(bloom=.45)

def E(lt, d, t):        # 17.4-23.9: Biscuit! no cap, window, twice - volleys
    set_t(t)
    sc = day_scene(); town7(sc, t); sun(sc, t)
    rc = red(sc, (-.3, 0, 3.0), 10, dict(al=(60, 12), ar=(-35, 18), head=(10, 4), y=.02 * math.sin(t * 9), ll=6, lr=-6),
             F('R', t, eyes='wide', mouth='o', brows='up'))
    hold_puppy(sc, rc, t, wag=1.1, cry=.1, tag=1)
    def_by = pulse(lt, d - .8, .6)
    bc = bully(sc, (-2.4, 0, 3.4), yaw_to((-2.4, 0, 3.4), (-.3, 0, 3.0)),
               dict(al=(60 + 30 * math.sin(t * 16), 18), ar=(-25, 30),
                    head=(16 * math.sin(t * 13) - 8 * def_by, -6 - 12 * def_by),
                    y=.04 * math.sin(t * 9) - .1 * def_by, ll=10 - 6 * def_by, lr=-10 + 6 * def_by),
               F('B', t, **(dict(eyes='wide', mouth='open', brows='up') if def_by < .5 else dict(eyes='sad', mouth='o', brows='sad'))))
    if lt > .5: crowd_laugh(sc, t, 21)
    cam = Cam2(V(-1.6, 3.5, lerp(10.2, 9.4, ease_out(clamp(lt / d)))), V(-1.9, 2.9, 2.9), 50)
    return sc, cam, PP()

def FS(lt, d, t):       # 23.9-29.9: girl runs in, BISCUIT, leap + nuzzle
    set_t(t)
    sc = day_scene(); town7(sc, t); sun(sc, t)
    rc = red(sc, (-.3, 0, 3.0), 10, dict(al=(30, 14), ar=(-30, 18), head=(6, 4), y=.02 * math.sin(t * 8), ll=6, lr=-6),
             F('R', t, eyes='happy', mouth='smile', brows='up'))
    hold_puppy(sc, rc, t, wag=1.0, cry=0, tag=1)
    run_in = ease_out(clamp(lt / .8))
    gx = lerp(5.8, 1.8, run_in); gz = lerp(2.0, 3.0, run_in)
    _r = run(t * 1.0, 3.4, 50); _r['al'] = (55, 14); _r['ar'] = (-30, 16)
    gc = girl(sc, (gx, 0, gz), yaw_to((gx, 0, gz), (-.3, 0, 3.0)), _r,
              F('G', t, eyes='happy', mouth='open', brows='up'))
    ghead = xf(gc['head'], [(0, 0, 0)])[0]
    pstart = (rc['hand_r'][0], rc['hand_r'][1], rc['hand_r'][2] + .55)
    leap_k = clamp((lt - .3) / .5)
    if leap_k < .5:
        u = leap_k * 2
        px = lerp(pstart[0], ghead[0], u); py = pstart[1] + math.sin(u * math.pi) * 2.0; pz = lerp(pstart[2], ghead[2], u)
        puppy(sc, (px, py, pz), yaw_to((px, py, pz), (ghead[0], py, ghead[2])), t, wag=1.6, leap=0, tag=1)
    else:
        u = (leap_k - .5) * 2
        px = lerp(ghead[0], pstart[0], u); py = ghead[1] + math.sin(u * math.pi) * 1.2; pz = lerp(ghead[2], pstart[2], u)
        puppy(sc, (px, py, pz), yaw_to((px, py, pz), (pstart[0], py, pstart[2] + 1)), t, wag=1.8, nuzzle=1.0, tag=1)
    cam = Cam2(V(1.5, 4.2, lerp(12.6, 11.8, ease_out(clamp(lt / d)))), V(2.0, 3.0, 2.9), 52)
    return sc, cam, PP(tint=(1.05, 1.0, .98), bloom=.42)

def G(lt, d, t):        # 29.9-33.5: hug, thank you, the emotional beat
    set_t(t)
    sc = day_scene(); town7(sc, t); sun(sc, t)
    rc = red(sc, (-.3, 0, 3.0), 10, dict(al=(25, 14), ar=(-25, 16), head=(4, 2), y=.02 * math.sin(t * 7), ll=6, lr=-6),
             F('R', t, eyes='happy', mouth='smile', brows='up'))
    hold_puppy(sc, rc, t, wag=1.2, nuzzle=1.0, tag=.6)
    _g = dict(idle(t)); _g['al'] = (78, 12); _g['ar'] = (-20, 16)
    gc = girl(sc, (1.4, 0, 2.9), yaw_to((1.4, 0, 2.9), (rc['hand_r'][0], rc['hand_r'][1], rc['hand_r'][2])), _g,
              F('G', t, eyes='happy', mouth='smile', brows='up'))
    cam = Cam2(V(.3, 3.6, lerp(10.8, 10.0, ease_out(clamp(lt / d)))), V(.4, 2.9, 2.9), 50)
    return sc, cam, PP(tint=(1.06, 1.0, .96), bloom=.42)

def HS(lt, d, t):       # 33.5-42: leash? No. walk him home - real walk-off, camera tracks
    set_t(t)
    sc = day_scene(); town7(sc, t); sun(sc, t)
    # bully left behind, deflated
    bc = bully(sc, (-2.6, 0, 3.6), 170, dict(al=(20, 20), ar=(-15, 30), head=(-10, -8), y=.02 * math.sin(t * 7), ll=6, lr=-6),
               F('B', t, eyes='sad', mouth='o', brows='sad'))
    # Red + girl + puppy walk away along the street; camera tracks them
    prog = ease_out(clamp(lt / d))
    z0 = 3.0 - prog * 7.0
    wk = walk(t, 2.0, 30)
    rc = red(sc, (-.4, 0, z0), 10, wk, F('R', t, eyes='happy', mouth='grin', brows='up'))
    hold_puppy(sc, rc, t, wag=1.4, tag=.5)
    gc = girl(sc, (1.2, 0, z0 + .4), yaw_to((1.2, 0, z0 + .4), (-.4, 0, z0)), wk,
              F('G', t, eyes='happy', mouth='smile', brows='up'))
    pup_p = (rc['hand_r'][0] - .35, rc['hand_r'][1] - .4, rc['hand_r'][2] + .5)
    leash(sc, (gc['hand_r'][0], gc['hand_r'][1] - .3, gc['hand_r'][2]), (pup_p[0], pup_p[1] + .25, pup_p[2]), t)
    crowd_laugh(sc, t, 31)
    cam = Cam2(V(-.2, 4.3, lerp(12.4, 15.4, prog)), V(-.2, 2.9, lerp(3.0, -4.0, prog)), 52)
    return sc, cam, PP(tint=(1.06, 1.0, .96), bloom=.42)

SHOTS = [(0, A0), (cut(2), A1a), (cut(4), A1b), (cut(5), C), (cut(8), D), (cut(9), E), (cut(14), FS), (cut(16), G), (cut(18), HS), (END, None)]

def events():
    ix = {fn.__name__: i for i, (t0, fn) in enumerate(SHOTS) if fn}; st = {n: SHOTS[i][0] for n, i in ix.items()}
    return dict(st=st, cuts=[t for t, f in SHOTS], end=END, dur=DUR,
                grab=st['A0'] + .3, scream=st['A0'] + 1.6, shake=st['A1a'] + .3,
                guess1=ps(5), guess2=ps(6), guess3=ps(7), tag=ps(8), nocap=ps(9),
                window=ps(11), twice=ps(13), bisc=ps(14), leap=st['FS'] + .4, hug=st['G'] + .4,
                warm=ps(20), walkoff=st['HS'] + 1.0)

def shot_at(t):
    for i in range(len(SHOTS) - 1):
        if SHOTS[i][0] <= t < SHOTS[i + 1][0]: return i
    return None
def frame(t, caps=True):
    i = shot_at(t)
    if i is None or SHOTS[i][1] is None: return Image.new('RGB', (W, H), (0, 0, 0))
    t0, fn = SHOTS[i]; d = SHOTS[i + 1][0] - t0
    sc, cam, P_2 = fn(t - t0, d, t)
    img = post(sc.render(cam), sc, cam, P_2)
    return captions(img, t) if caps else img
def sheet(ims, out, cols=6):
    n = len(ims); cols = min(n, cols); rows = (n + cols - 1) // cols
    sh = Image.new('RGB', (cols * 270, rows * 480))
    for k, im in enumerate(ims): sh.paste(im.resize((270, 480)), ((k % cols) * 270, (k // cols) * 480))
    sh.save(out, quality=85)

if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "sheet":
        ids = [int(x) for x in sys.argv[3].split(',')] if len(sys.argv) > 3 and sys.argv[3] != 'all' else range(len(SHOTS) - 1)
        fr = float(sys.argv[2]); ims = []
        for i in ids:
            t0 = SHOTS[i][0]; d = SHOTS[i + 1][0] - t0
            try: ims.append(frame(t0 + d * fr))
            except Exception:
                import traceback; traceback.print_exc(); print("shot", i, SHOTS[i][1].__name__); ims.append(Image.new('RGB', (270, 480), (255, 0, 255)))
        sheet(ims, sys.argv[4])
    elif mode == "strip":
        sheet([frame(float(x)) for x in sys.argv[3:]], sys.argv[2])
    elif mode == "render":
        part, nparts = int(sys.argv[2]), int(sys.argv[3]); out = sys.argv[4]; os.makedirs(out, exist_ok=True)
        N_ = int(math.ceil(DUR * FPS)); only = None if len(sys.argv) < 6 else [int(x) for x in sys.argv[5].split(',')]
        for n in range(N_):
            if n % nparts != part: continue
            t = n / FPS
            if only is not None and shot_at(t) not in only: continue
            frame(t).save(f"{out}/{n:05d}.jpg", quality=92)
        print("done", part)
