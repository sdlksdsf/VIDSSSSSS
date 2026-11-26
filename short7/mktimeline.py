"""Provisional timeline for frame testing (real one comes from vo.py after all clips exist)."""
import json
lines = [
 ("R", 0.0, 1.6, "I picked up a lost puppy — and a kid grabbed my arm:"),
 ("B", 2.2, 3.4, "THIEF! He stole my dog, bro!"),
 ("R", 4.4, 5.8, "It was sitting on the sidewalk, crying."),
 ("B", 6.2, 7.6, "I've been looking for him all day!"),
 ("R", 8.4, 9.6, "If it's really yours… what's his name?"),
 ("B", 10.4, 11.2, "Baron."),
 ("B", 11.6, 12.6, "…No, wait. Buster."),
 ("B", 13.0, 13.8, "…Rocky!"),
 ("R", 14.6, 16.4, 'That\'s when I saw the tag. "Biscuit."'),
 ("B", 17.4, 19.6, "Biscuit! No cap, that's what I was gonna say!"),
 ("B", 20.2, 21.2, "I feed him every day—"),
 ("R", 21.6, 22.4, "—From your window?"),
 ("B", 23.2, 24.4, "He followed me home!"),
 ("B", 25.2, 25.8, "…Twice."),
 ("G", 26.4, 27.2, "BISCUIT!"),
 ("G", 27.6, 30.4, "Thank you — he's been lost for two days!"),
 ("R", 31.2, 32.4, "He wasn't lost."),
 ("R", 33.0, 35.0, "He was waiting for someone nice."),
 ("B", 35.4, 36.8, "Can I at least hold the leash?"),
 ("G", 37.4, 37.9, "No."),
 ("G", 39.2, 41.0, "But you can walk him home."),
]
out = []
for spk, t0, t1, text in lines:
    words = text.split(); n = len(words); wts = []
    for i, w in enumerate(words):
        a = t0 + (t1 - t0) * i / n; b = t0 + (t1 - t0) * (i + 1) / n
        wts.append({"w": w, "t0": a, "t1": b})
    out.append({"spk": spk, "text": text, "t0": t0, "t1": t1, "words": wts})
json.dump({"lines": out}, open("build/s7/timeline.json", "w"), indent=1)
print("provisional timeline:", len(out), "lines, dur", round(out[-1]["t1"] + .75, 2))
