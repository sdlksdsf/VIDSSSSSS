# Round 7 — Full Diagnosis: Why Short 6 Failed, Why the Wallet Short Worked, and the Rules for the Next (Viral-Aimed) Short

Inputs: Short 6 analytics critique from the user, YouTube analytics for "He Said I Stole His Wallet… 💀"
(1,111 views / 538 engaged / 54.3% stayed / 78.6% avg view duration), our own docs 02/05/07/08/16/17,
web research on the 2026 Shorts algorithm and story structure (see External Sources at the end).

## Part 1 — What the wallet short did right (this is the skeleton to copy)

"He Said I Stole His Wallet…" (55.1 s, 78.6% average view duration, comments praising the cop
arrival + identity reveal at 0:24–0:33) is our best performer. Line by line, what it does:

1. **Frame 1 = conflict in progress, not a description.** "I picked a wallet up off the sidewalk, and
   some guy grabbed my arm and screamed, 'THIEF!'" — action and accusation in the very first line.
   A scroller sees a kid being accused mid-grab. No setup, no "in this town", no explanation.
2. **A false accusation inside the first 4 seconds** creates the story question that only the last
   5 seconds answer: *will the liar get away with it?*
3. **A villain who lies confidently.** Kevin never doubts; each confident lie makes the viewer wait
   for the takedown.
4. **A comeback every 6–8 seconds** — "Bro, there's a bus ticket and a coupon for free fries. A moth
   flew out. Even he looked broke." / "In four seconds? I'm a kid, not a magician." No 8-second gap
   without a reward.
5. **The crowd reacts.** Background kids/laughing tell the viewer how to feel.
6. **"That's when I noticed…" clue** — the ID inside the wallet is a visible detail planted and paid off.
7. **The villain convicts himself with his own mouth** — "I didn't run three blocks with that thing
   just to lose it to a kid."
8. **An authority figure (cop) delivers the last zinger** — "You have the right to remain silent.
   I'd start now." Then a short exchange, hard cut on "No." No outro, no CTA.
9. **Bright day scene, several voices, very short lines**, word-by-word colour-coded captions.
10. **The ending loops emotionally** — Kevin asking "Can I get one fry?" / Margaret "No." makes
    viewers want to rewatch the moment.

Where it lost viewers (and what to fix): 46% swipe-away in the first seconds — the opening line is a
sentence-long setup before the scream. The fix the analytics recommends (and we now apply): open
**instantly** on the grab + scream ("THIEF! He stole my dog!") with the conflict as the very first
image/line, no lead-in words. And the late drop before the fry punchline — trim dead air so the joke
lands abruptly.

## Part 2 — Why Short 6 ("Forget A Name In This Town") failed

**Story (the fatal problem):**
- **The rule doesn't make sense, even to a child.** "When you forget someone's name, their face goes
  blurry — AND they can't hear you until you say it again" is two arbitrary rules stitched together.
  The causality is invisible, so a scroller can't build a mental model in 2 seconds and swipes.
  Compare the samples: their rules are instantly visual and self-evident (secrets become mice;
  falling = respawn; paint becomes yours). Rule = hook only works when the rule is *obvious*.
- **No conflict in the first frame.** The opening is a rule card — a description. Nobody is in
  trouble, so there is no question to wait for. The wallet short proves conflict-first beats rule-first
  for our channel.
- **The question is answered too late and the payoff is confusing.** "He's hiding from me. His face is
  fine. Mine isn't." doesn't resolve cleanly — viewers can't tell what happened or why it's funny, so
  they drop off before the end and the punchline doesn't land.
- **Weak build.** The middle is the smudge gag repeated, then the roof cave-in. No confident villain,
  no comeback ladder, no crowd reactions, no visible clue paid off, no authority figure. The emotional
  core (first day of friendship) is buried at 0:18–0:22 after viewers have already disengaged.

**Execution (production quality):**
- **Glitchy characters** — the walk cycle slides (feet never plant, classic ice-skating bug): the
  `walk()` function in `src/chars.py` only swings legs/arms sinusoidally with no foot-plant offset, so
  on any ground surface characters look like they're gliding ("walking on trivial sand").
- **Static NPCs** — background characters don't move, so the world reads as dead.
- **Weak character design** — the hero wasn't built as a proper Roblox-style blocky character with
  readable proportions and a hoodie; the world wasn't bright/saturated enough vs. the samples.
- **Over-busy overlays/captions** (fixed last round).

## Part 3 — The 2026 Shorts algorithm (research synthesis)

- **Swipe-away rate is the master signal.** Seed test in the first minutes; a high first-second
  swipe-away stops distribution before anyone watches. Target: first-2-second swipe-away **under 40%**,
  **70%+ average retention**. Below ~30% swipe-through the Short effectively stops growing.
- **Shorts sweet spot: 22–45 s** (most sources: 25–40 s). Our 55–62 s shorts are too long — trim to
  ~40–45 s to lift average percentage viewed. Word budget ≈ 130–150 words for 40–45 s.
- **Replays are the strongest velocity signal** after swipe-through. Build a loop: callback line at
  the end, final frame visually echoing the opening, end mid-momentum (no freeze, no black).
- **Shares are the strongest secondary signal** — give the story a beat worth sharing (the dog's
  gratitude, the "No." ending).
- **Re-hooks every 10–15 s** and **pattern breaks every 2–4 s** (camera move, angle change, SFX,
  text pop) — attention drifts without new information.
- **~85% of Shorts are watched muted** — captions + visual storytelling carry the story; accurate,
  readable, high-contrast captions are the content.
- **Breadcrumb lines** ("That's mistake number one. The second is worse.") keep viewers past natural
  drop-off points.

## Part 4 — Story-craft rules (movies/series level, applied to a 45-second Short)

Three-act structure, compressed: **Act 1 setup (0–7 s)** — inciting incident, "me" in trouble, clear
stakes. **Act 2 confrontation (7–35 s)** — rising obstacles, a midpoint twist (the clue), each beat
raising the stakes or reframing; cut anything that doesn't raise the stakes. **Act 3 resolution
(35–45 s)** — climax = the reveal/self-conviction, then a short, hard-hitting punchline resolution.

- **Conflict first, in sentence 1, on screen in frame 1.** Drop the audience into tension.
- **One character, one problem, clear stakes** — expressible in one sentence; a child must be able to
  explain it after watching.
- **Write the ending first**, then write backwards so the opening plants it.
- **A question planted by second 5, answered only in the last 5.**
- **A joke/reversal every 6–8 seconds.** Dialogue jokes land harder than narration jokes.
- **The villain is confident, and convicts themselves with their own words.**
- **An authority figure (or the straight man) gets the last line. Hard cut.** No CTA, no subscribe
  ask, no "watch till the end", no outro.
- **Emotional core small and human** — one honest beat (the dog thanking the hero) that gives the
  story impact beyond the joke.

## Part 5 — Production fixes for the next short (animation engine)

1. **Fix the walk/run cycle** in `src/chars.py`: add foot-plant compensation so feet touch the ground
   at the bottom of each stride (no sliding), plus a proper heel-strike and toe-off; keep the bob.
2. **Animate NPCs**: every background character gets idle + walk + reaction motion (laugh, point,
   turn heads at the accusation) so the town feels alive.
3. **Rebuild Red as a true Roblox-style hero**: blocky proportions, hoodie with sleeves that move,
   readable face decals (eyes/mouth react to every line), white sneakers; bright saturated palette.
4. **Bright, detailed town**: sky gradient, sun flare, coloured shop fronts, trees with sway,
   moving clouds, sidewalk texture — matching the bright reference style.
5. **Camera**: pattern break every 2–4 s — push-ins, angle changes, quick cuts on each beat; match
   the final frame to the opening for the loop.
6. **SFX on every gag** (poof, wobble, thud, sparkle) + new background music bed.
7. **Voices**: reuse the proven old voices (user instruction) — Red = `voice-02`, the confident
   liar = `voice-04`, the authority/straight man = `voice-06`. Audition exactly ONE new voice: the
   little girl who owns the dog. No short-6 voices.

## External sources (fetched this round)

- GrowthOS — "How to Create Viral YouTube Shorts in 2026": 4-beat spine (hook/context/payoff/loop),
  3-second muted test, no dead zones, breadcrumb lines. https://growthos.in/blog/how-to-make-your-youtube-shorts-go-viral
- Virvid — "Looping Structure: The Hidden Retention Trick in Viral Shorts": write ending first,
  callback hook, visual match cut, end mid-momentum. https://virvid.ai/blog/looping-structure-shorts-retention-2026
- Techpresso Academy — "16 Best ChatGPT Prompts for YouTube Shorts": 30/60-s script templates,
  re-hooks every 10–15 s, climax-first hooks. https://academy.techpresso.co/prompts/chatgpt-prompts-youtube-shorts
- Fastlane — "The YouTube Shorts Algorithm in 2026": swipe-away dominant, <30% swipe-through stops
  distribution, 22–45 s band, 70%+ retention thresholds. https://www.fastlane.ai/blog/youtube-shorts-algorithm-2026
- Quso — "The YouTube Shorts Algorithm: Your 2026 Guide": signal order, seed pool, captions lift APVD. https://quso.ai/blog/youtube-shorts-algorithm
- Reelforge — "How the YouTube Shorts Algorithm Works in 2026": staged distribution, signal weight
  table (1-second retention + completion dominant, re-watches/shares high). https://reelforgeai.io/blog/youtube-shorts-algorithm-2026-complete-guide
- DirectAI — "YouTube Shorts Algorithm: A 2026 Creator's Guide": 70%+ retention target, <40% first-2-s
  swipe-away, loop rate >100%, sweet spot 25–40 s. https://www.directai.app/blog/youtube-shorts-algorithm
- PlanetSpark / Turner Stories / Squibler / TCK Publishing — three-act structure, inciting incident,
  midpoint twist, clear stakes, conflict-first openings, cut scenes that don't raise the stakes.
