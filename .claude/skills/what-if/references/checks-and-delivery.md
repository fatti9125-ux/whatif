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
- [ ] paused frames contain nothing awkward

Render in short chunks that can resume, 4K (3840x2160), 30 fps, H.264 yuv420p, AAC. Then on the finished file: length, size, full decode, unintended black or frozen runs, one-frame jumps, loudness and peak, sync of a few words at the start, middle and end.

Deliver **one** file. The chat send limit is about 400 MB; compress in two passes if needed and offer the bigger master. Say honestly what was not checked (for example, sound that was measured but not heard).

The owner's art, voice and scripts stay out of public repositories; only code goes in.
