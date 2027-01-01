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

Deliver **one** file. The chat send limit is about 400 MB; compress in two passes if needed and offer the bigger master. Say honestly what was not checked (for example, sound that was measured but not heard).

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
