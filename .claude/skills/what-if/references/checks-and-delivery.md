# Checks and delivery

Before the long render, look at real frames (strips of 6-10 frames through every move, not just one still per shot):
- [ ] arms attached, elbows natural, thumbs right, nothing crossing the belly by accident
- [ ] feet planted, right direction, on the floor
- [ ] eyes match the sheet, both pupils look at the same thing
- [ ] speaker's mouth moves with the words, others' do not
- [ ] face matches the line; no neutral faces on a joke
- [ ] props in the hand; no prop or lettering over a face
- [ ] heads inside the frame, no large empty top, no picture edge or stretched border visible
- [ ] every shot declares every background it uses
- [ ] every character blinks inside the shot (except a deliberate stare or closed eyes)
- [ ] signs, boards and notes have movement and someone reacting
- [ ] unmasked or transformed characters have one skin colour from head to hands
- [ ] paused frames contain nothing awkward

Render in short chunks that can resume, 4K (3840x2160), 30 fps, H.264 yuv420p, AAC. Then on the finished file: length, size, full decode, unintended black or frozen runs, one-frame jumps, loudness and peak, sync of a few words at the start, middle and end.

Deliver **one** file. The chat send limit is about 400 MB; compress in two passes if needed and offer the bigger master. Measure the peak on the finished file, not on the mix: the sound compression once added a 0 dB spike to a mix that peaked at -1.8 dB; a limiter at -2 dB and re-encoding only the sound (picture copied) cured it. Say honestly what was not checked (for example, sound that was measured but not heard).

The owner's art, voice and scripts stay out of public repositories; only code goes in.

## Long films (over 5 minutes)
- Draw every moment about 0.4 s apart at tiny size first, in parallel, to catch crashes before a render.
- Watch the small render as sheets of two frames a second for the whole film, then the walks at 6-9 frames a second.
- Look for: text hidden behind a head, props or icons cut at the frame edge, a small object alone in a big empty frame, a still that does not move for over a second.
- Most one-frame "jumps" a checker reports are blinks. Look at three frames around each before changing anything.
- Measure movement on the whole film, by quarter. Short samples once read 3-6% near-still frames when the real film had 10-21%. Quote only numbers taken from the finished file.
- A late fix does not need a full render: list the shots that use the changed part, delete every chunk those shots touch, render only those, then join and encode again. Recheck the finished file.
- Look at a few finished frames at full size. Contact sheets hide small faults such as a neck in the wrong colour.
- Do not edit the scene code while a chunked render is running: later chunks would use the new version.

## Fast order for daily episodes
1. Copy the newest episode folder; keep rig, kit, engine, tools. Replace cast, backgrounds and scenes.
2. Trace sheets, run the cut check, view the line-up once at full size. Fix cut-outs before any scene exists.
3. Write all shots in 3-4 scene files, with a crash test and stills per file as you go.
4. Low-resolution film. Then, together: strips of the whole film, arm scan, shake scan, blink count, motion measure. Collect every fault before fixing.
5. Fix, scan again, and only then start the 4K render, from a frozen copy of the code.
6. Mix the sound and write the skill notes while it renders. Encode, then check the finished file.
- Starting the 4K render before the scans are read costs a restart.
- A large frame-difference number alone proves nothing; look at the difference picture, then track the movement.
- Whole-film scans in Python (`bounce.py`) are slow on a 14-minute film: cut the film into four time ranges and run them together.
- A 40-second strip at 2.5 frames a second (10 x 10 tiles) shows a whole minute of story at a glance: good for acting and framing, too small for faults in a face. Follow it with full-size stills of each character's blink, open mouth and raised arms.
- Busy 4K scenes (rain, crowds) can need about 9 Mbit/s. Render near-lossless chunks, then encode once to fit the send limit.
- View one frame per shot (about 60% into it) at 480 px wide, 28 to a sheet, before the 4K render. This pass found what strips and number scans missed: a whistle under the chin, a grabbing hand that landed below the waist, a wrong leg colour, and a label whose letters the font does not have (empty boxes).
- Hands that grab, polish or hold stay at chest height, never in front of the hips of anybody on screen.
- Render from a frozen copy only after linking `node_modules` into it, and compare one frame with lettering from the first finished chunk. Once a whole 4K render came out in a plain fallback font because the copy could not find the fonts. The engine now stops when a font is missing.

## Small fix after the full 4K encode
- Before rendering, draw every traced head on bright green: a see-through sliver shows at once (the coach had one). Put skin behind it.
- A prop that moves to the mouth or hand must disappear from where it hung (the coach had two whistles).
- No need to re-encode the whole film: redraw the shots from one keyframe to another, encode them with `-crf` chosen so the SPS/PPS bytes equal the film's (25 in this episode), split the film with `-f segment -segment_frames … -c copy`, join with the concat demuxer, then check frame count, timestamps, full decode and the frames at each join.

- After the scans, look at every jump the arm scan lists as five consecutive frames side by side. Most are cuts inside a shot; the real faults show at once.
- An underline drawn under lettering must be checked as a still: a few pixels too high and it crosses the words out.
- Count blinks with `mafia/tools/blinks.sh <workdir>`: it lists everyone on screen for over 1.2 s without one. A shot with several parts needs the shot clock reset at each part (`CLK.t0 = start of the part`), or people who arrive late never blink.
- Do not run whole-film scans beside the 4K render: both slow down badly. Run the blink count, arm scan and walk strips on the low-resolution film first.
- A fix may go into the frozen copy during a render only when no chunk of those shots has started. Replace the file in one move and compare both folders afterwards.
