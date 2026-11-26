"""Short 7 soundtrack: bright playful bed + story sfx mixed with narration -> build/s7/mix.wav"""
import numpy as np, wave, sys
from scipy.signal import fftconvolve, butter, lfilter
sys.path.insert(0, 'short7')
import film
SR = 44100; E = film.events(); DUR = E['dur']; N = int(DUR * SR) + SR
rng = np.random.default_rng(77)
src = open('src/audio.py').read()
exec(src[src.index('def tt('):src.index('music = np.zeros(N)')])
music = np.zeros(N); sfx = np.zeros(N); dry = np.zeros(N)
def ding(f=1568, d=.8):
    t = tt(d); return (np.sin(2 * np.pi * f * t) + .4 * np.sin(2 * np.pi * f * 2.01 * t)) * np.exp(-t * 6)
def sparkle(f=2637, d=.5):
    t = tt(d); return (np.sin(2 * np.pi * f * t) + .5 * np.sin(2 * np.pi * f * 1.5 * t)) * np.exp(-t * 10)
def whine(d=5.8):
    t = tt(d); out = np.zeros_like(t)
    for i in range(len(t)):
        ph = 2 * np.pi * (700 + 180 * np.sin(t[i] * 7)) * t[i]
        out[i] = np.sin(ph) * (0.5 + 0.5 * np.sin(t[i] * 11))
    env = np.minimum(1, t / .3) * np.exp(-t * .35)
    return out * env * .35
# ---- bed: bright playful pizzicato + plucks, 118 bpm, G major
beat = 60 / 118; t = .6; k = 0
chords = [(43, 50, 55), (48, 52, 55), (50, 54, 57), (48, 52, 55)]   # G, C, D, C
while t < E['end'] - .3:
    c = chords[(k // 4) % 4]
    if k % 4 == 0:
        put(music, pad([note(n) for n in c], beat * 4 + .5), t, .22); put(music, bassn(note(c[0] - 12), .9), t, .34)
    put(music, marimba(note(c[k % 3] + 12), .35), t, .3)
    put(music, marimba(note(c[(k + 2) % 3] + 24), .28), t + beat / 2, .18)
    if k % 2 == 1: put(music, tick(True), t + beat * .75, .09)
    if k % 8 == 5: put(music, sparkle(), t + beat * .5, .12)
    t += beat; k += 1
# lift at the reveal + warm resolution
put(music, pad([note(55), note(59), note(62)], 2.2), E['tag'], .2)
put(music, sparkle(3136, .8), E['tag'] + .1, .16)
put(music, pad([note(50), note(55), note(59)], 2.6), E['warm'], .24)
put(music, ding(1046, 1.4), E['warm'] + .05, .2)
# ---- sfx
put(sfx, whine(6.0), .2, .9)
for c in E['cuts']: put(sfx, whoosh(.26, 500, 4000), c - .16, .16)
put(dry, impact(), E['grab'], .8); put(sfx, crunch(), E['grab'] + .04, .5); put(sfx, whoosh(.3, 300, 1800), E['grab'] - .12, .25)
put(dry, bonk(), E['guess1'], .6); put(dry, bonk(), E['guess2'], .55); put(dry, bonk(), E['guess3'], .5)
put(sfx, sparkle(), E['tag'], .5); put(dry, ding(2093, .7), E['tag'] + .05, .4)
put(dry, pop(), E['nocap'], .6); put(sfx, cheer(1.1), E['nocap'] + .05, .35)
put(dry, thud(), E['twice'], .7); put(sfx, whoosh(.4, 200, 900), E['twice'] - .08, .2)
put(dry, ding(1760, .9), E['bisc'], .6); put(sfx, whoosh(.5, 800, 3000), E['bisc'] - .1, .25)
put(dry, pop(), E['leap'], .5); put(sfx, cheer(.9), E['leap'] + .1, .3)
put(dry, heart(), E['hug'], .5)
put(dry, pop(), E['walkoff'], .4); put(sfx, cheer(1.0), E['walkoff'] + .1, .3)
ir_t = tt(1.2); ir = rng.standard_normal(len(ir_t)) * np.exp(-ir_t * 6); ir = filt(ir, 200, 6000); ir /= np.sqrt((ir ** 2).sum())
def rev(x, wet): return x + fftconvolve(x, ir)[:len(x)] * wet
music = rev(music, .22); sfx = rev(sfx, .18)
cutn = int((E['end'] + .03) * SR); music[cutn:] = 0; sfx[cutn:] = 0; dry[cutn:] = 0
w = wave.open("build/s7/vo.wav"); vo = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768; w.close()
vo = filt(vo, 70); v = np.zeros(N); v[:min(N, len(vo))] = vo[:N]
e = np.sqrt(np.maximum(1e-9, lfilter([1 - .999], [1, -.999], v * v))); g = np.minimum(1.0, (0.16 / np.maximum(e, 1e-4)) ** .4); v = v * g; v /= np.abs(v).max() / .92
ve = np.sqrt(lfilter([1 - .9995], [1, -.9995], v * v)); duck = 1 - .4 * np.clip(ve / .08, 0, 1)
def arms(x, m=None):
    m = np.abs(x) > 1e-4 if m is None else m
    return np.sqrt((x[m] ** 2).mean()) if m.any() else 0
vr = arms(v, ve > .03); mus = music * duck; mus *= (.2 * vr) / arms(mus)
fx = (sfx * .55 + dry * .5) * (1 - .35 * np.clip(ve / .08, 0, 1)); fx *= min(1.0, .55 / np.abs(fx).max())
mix = (np.tanh((v + mus + fx) * 1.1) * .97)[:int(DUR * SR)]
w = wave.open("build/s7/mix.wav", "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.stack([mix, mix], 1) * 32767).astype(np.int16).tobytes()); w.close()
print("mix ok", len(mix) / SR)
