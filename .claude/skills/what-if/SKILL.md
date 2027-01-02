---
name: what-if
description: Make animated episodes for the "What If" cartoon story channel from a script, a voiceover and the owner's character sheets/backgrounds. Use whenever asked for a new What If episode, a 1-5 minute cut or a full film, or to fix the animation, expressions, blinks, arms, walking, lip-sync, sound or export of one, or for a thumbnail idea or image. Covers the channel look, acting and comedy timing, layered vector rigs, sound, checks and 4K delivery.
---

# What If - story animation

Funny second-person stories ("What if you were born as..."): bright hand-drawn cartoon style, dark outline, fast cuts, deadpan narration. The viewer must want the next line. Three things decide whether an episode is good: **the faces sell the jokes**, **everyone on screen is acting** (blinks, gestures, leans, reactions), and **nothing about the bodies looks broken**.

Read [references/animation-rules.md](references/animation-rules.md) before drawing or moving a character, [references/comedy-and-expressions.md](references/comedy-and-expressions.md) before planning shots, [references/sound.md](references/sound.md) before mixing, and [references/checks-and-delivery.md](references/checks-and-delivery.md) before any long render. For a thumbnail, read [references/thumbnail.md](references/thumbnail.md).

## Order of work
1. **Collect.** Script, voiceover, artwork. If the owner says artwork is coming, wait for it. Look at every sheet and background, and read any notes in the pack. Work out how much of the script the requested length covers; stop on a punchline or a finished thought, never mid-sentence.
2. **Time the voice.** Script timestamps are guesses. Align words and sounds to the recording, and first run free recognition over the opening minute: narrators often read out stage directions that the script marks as visuals. Everything is placed on spoken words, not on round seconds.
3. **Cast.** Use the owner's characters, matched to the illustrated sheet (face, eyes, hair, colours, badge). If simple SVG puppets and richer sheets disagree, follow the richest sheet. Build each as separate vector layers. Make a line-up picture and an expression sheet and compare them with the original before animating.
4. **Shot list.** One idea per shot, usually 1.2-4 s. For each: background, framing, who acts, the expression *before* and *after* the line, the prop, the sound, the joke.
5. **Opening first.** The first 5 seconds must already be moving, funny and clear. No logo, no slow establishing shot.
6. **Animate, then look.** Put the acting layer on every shot from the start, not as a repair at the end. Stills of every shot, then a low-resolution film watched in frame strips. Fix, repeat.
7. **Sound**, then checks, then one 4K file.
8. **Offer a thumbnail idea** with the finished film.
9. **Update this skill** with whatever the owner corrected.

## Look
- Sharp at any zoom: characters, props and lettering are vectors. Never enlarge a small picture of a character. Backgrounds stay sharp; no blur, no shaking picture.
- Fill the frame. No big empty area above heads, no cut-off heads. Medium and close shots carry the talking; wides are short.
- Captions are rare, big, and never cover a face, a hat or hands.
- Nothing that could be misread as crude or controversial when paused. Check silhouettes and hand positions in stills.

## Starting point
- If the project holds an earlier episode's code, start from the newest one (rig, acting layer, lip-sync, render and check tools) and replace the cast and scenes. Do not rebuild the rig from nothing.
- Newest episode code: `mafia/` (mafia boss at the richest school, complete 18-minute film; money counter and spoken title cards in `src/h2.mjs`, seated, kneeling and back-view figures, crowds of guests, `tools/par.sh` for four stills sheets at once, `tools/voice.py` for cutting one word out of the narration, `tools/still.py` for frozen stretches and flashes, `tools/blinks.sh` for missing blinks, `tools/flip.sh` for sheets of the whole film, and a mix split into cues, score and rooms). Before it, `grades/` (bad-grade superpowers, complete 15-minute film; cleanest heads, scene sets and giant-character props in `src/n.mjs`, separately moving animals, `tools/face.mjs`, `tools/line.mjs` and `tools/bgs.mjs` contact sheets). Before it, `excuses/` (14 minutes; jointed rig with live hands on traced heads, acting layer, `K`/`S`/`R` shot helpers, sound mixer, and the scan tools `heads.mjs`, `armscan.sh`, `bounce.py`, `cutcheck.py`, `smoke.mjs`, `stills.mjs`). `aliens/` holds the vector space sets and bending whole-figure poses.
- The quality target is the last film the owner praised (the genie film). Watch it frame by frame before animating, and compare with it again before sending.

## The owner's standing notes
"No eye blink and no proper animation" was the verdict on a film whose drawings were correct: clean bodies alone are not enough. Hands, arms and walking are where earlier episodes failed. Correct attachments, natural resting arms, planted feet, real mouth shapes, emotion on every face, props *in* the hand, sound effects and music in every episode, and fun all the way to the last second. One single file at the end.
