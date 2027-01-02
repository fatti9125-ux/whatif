# Animation rules

## Layers
Every part that moves is its own layer: head, hair, each eye, pupils, lids, brows, mouth, torso, upper arm, forearm, hand, legs, shoes, props. Paint the features out of a traced head and draw them live. Draw crowds from the back to the front, or people look as if they stand on each other.

## Arms and hands
- An arm is one continuous shape from inside the shoulder to the wrist (a bent tube with sleeve and cuff). No visible joint, gap or doubled outline at shoulder, elbow or wrist.
- At rest: arms hang at the sides, slightly bent, elbows down and back. Hand ends near the hip or upper thigh.
- Elbows never point up or in front of the belly unless the action needs it. Raised hand: elbow stays below the hand and outside the body.
- Thumbs: palm to viewer or back to viewer decides the side. Check left and right separately. Fingers follow the forearm.
- An arm crosses the front of the body only for a reason (holding, pointing across, shy hands).
- Front or three-quarter view: BOTH arms are drawn behind the torso, and the torso keeps its own closed, inked armhole that covers the sleeve root. Never paste a sleeve or a coloured disc over the chest. Only the forearm and hand of an arm that crosses the body is drawn again in front, cut at the elbow.
- Side view only: near arm in front of the torso, far arm behind it.
- Hand at the chin or mouth: elbow low and close to the body, never sticking out sideways.
- Walking towards or across the view: hands swing outwards from the hips and never meet in front of the body.
- When a pose changes, blend the elbow as well as the wrist. Scan every frame for elbows that jump further than the hand did.
- Take limb outline width from the body. After any change to arm code, look at one close-up: a sleeve with a thin outline is a bug.
- Both arms of a character do different things. Mirrored arms look like a puppet.

## Holding things
The object sits in or over the palm, with fingers or thumb in front of part of it. It moves with the hand on every frame. Small objects rest on top of the hand, not below it. Props never cover the mouth of a speaker.

## Eyes and blinks
- Live eyes sit at the exact place and size they have on the character sheet, checked at full size against it. The painted-out area underneath uses the exact skin or fur colour, so no patch shows (dog, baby and pets too).
- A blink squashes the eye down to one thick curved line, about 0.24 s in total. No skin-coloured lid block, no wedge line. Lashes stay on the closed eye. The rhythm belongs to the character and does not change while they walk.

## Walking
- Feet and face point the way the character travels. Walking away means the back view; towards us means the front view. Never slide backwards.
- The planted foot stays still on the ground while the body passes over it. Step length x cadence = distance covered.
- Body lifts as the legs pass and drops at contact; opposite arm swings with each leg; the head follows a little late.
- Feet on the floor of the background, with a contact shadow. Scale matches the perspective. People in the background walk or stand; they do not bounce or dance.

## Talking
- Mouth shapes from the aligned sounds: closed for M/B/P, teeth on lip for F/V, wide, round, open, rest. Only the person speaking moves their mouth; narration moves nobody's.
- A speaker also leans, gestures once per phrase, blinks and shifts gaze. The listener reacts.

## Acting layer (the owner called a film without it "no proper animation")
Moving lips on a still body is not acting. In every shot, every character on screen needs:
- **A blink inside the shot.** Time blinks from the start of the shot, not from a film-wide timer: the first at 0.4-1.0 s, then every 1.8-2.6 s. Most shots last under 3 s, so a global timer lets many end before anyone blinks. Count blinks per shot; none may be zero.
- **A pose for the feeling**: head tilt, lean from planted feet, shoulders, arms. Listeners take one too (hand on hip, clenched, shrug).
- **A new gesture per phrase** for the speaker. Do not repeat one gesture (such as fist on chest) shot after shot.
- **Accents on stressed words**: brow and eye lift, small nod, arm beat.
- **Expressions pushed past "correct"** so they read on a phone, with a quick squash on the change.
- Animals: head sway, panting, tail, ears.

Move with purpose: anticipation, action, overshoot, settle. No constant bobbing and no camera shake.
Pose changes are keyframed. Switching a pose with an if/else makes the arm jump in one frame. Blend a hand from a prop target back to the body pose with a weight.
Signs, notes, boards and props go dead fastest: put a reacting character beside them, let a marker do the writing, let papers sway, drift leaves or confetti. Measure the WHOLE film shot by shot, not a sample, and fix the quietest shots first.
Measure it: compare moving picture area and near-still frames with the last film the owner praised (that film: 2.4-6% moving area, 4-10% near-still frames). `mafia/tools/motion.py` gives the numbers for each shot, so you can see which shots are still. The still ones are nearly always prop close-ups with nobody in them: let things arrive one by one, swing or tremble on the spoken word, and add a few drifting dust specks (`motes` in `mafia/src/h2.mjs`). Leave planned silences quiet.
- Never fade a character out: the layers fade separately and the eyes stay floating in the air. Let them vanish in a puff, walk off, or cut away.

## Costumes, masks and transformations
- **One skin per creature.** When a mask comes off, the neck, hands and any bare arm take the creature's own colour. Check every unmasked character close up, not only in the crowd.
- **A strange body must look deliberate.** A story clue (zip on the neck, extra arms) that appears without a beat of its own looks like a drawing mistake. Give it a reaction, a sound or a close look the first time, and tell the owner about such clues when sending the film.

## Hugs and many-armed characters
A hug is one character's arms from their own shoulders, behind the other body, with only the forearms drawn in front. Both faces stay visible. Extra arms use the same arm rig; never loose sleeves. Lowest pair reaches furthest and is drawn at the back.

## Writing, signing
The pen tip is at the end of the ink on every frame, and the hand follows the letters.

## When the user sends character sheets
- Copy the outline of each head exactly as a vector path; trace hair, hats and bows as layers; draw eyes, lids, brows, mouth, moustache and glasses live. Check a line-up and an expression sheet against the sheets before the first scene.
- If the sheets and a "simple SVG" version differ, the sheets win.
- Number and letter heads are never mirrored. To turn, slide the features, the pupils and the feet.
- Characters behind a counter, desk or table: redraw that part of the background over them, and make sure shoulders show above it.
- A hand that passes an object: both hands reach the same point on the same frame, then the object changes owner.

## Hands that must touch something
- Give the hand the contact point in screen coordinates and let the arm reach it; stretch the arm rather than leave a gap. Never draw an iron, letter, box or mask near a hand and hope they meet.
- Objects held in front of the chest need visible fingers on both edges.
- A hug wraps from the hugger's own shoulders. Do not lay loose sleeves over the other person.
- When a head comes off for a joke, close the neck with a dark, empty-costume opening: no open outline, nothing that looks like a wound.
- Extra arms (a many-armed character) copy the pose, never the prop.

## Held props
- A prop held out to the side: elbow clearly outside the torso, whole arm behind it. Never draw a second "arm only" copy of a character on top; it puts the shoulder on the chest and can show three arms. Give the real arm a target and draw the desk or prop after the character.
- A grip hand always holds something. No prop: use an open palm.
- When a hand moves onto the chest it must already be in front before it reaches the torso edge.
- Check frames from the finished file, not only the preview stills, before sending.

## Whole-figure poses that bend (fastest good result)
When a sheet has a strong full-body pose, trace it as one drawing and bend it a little on every frame instead of cutting it into parts: head tilt about the neck, arm wave about the elbow, ears, antennas, tail. The live face is drawn in the same head transform. No joints can show.
- A bend has a soft edge. If a waving hand is close to an antenna or ear, exclude that area from the hand's bend, or it tears.
- After cutting a pose out of a sheet, run the cut check (does a cut line slice through paint?) and view every pose at full size. Clipped antenna tips, ears and fingertips are the usual faults.

## Reactions and elbows
- A change of expression gives one soft rise and settle. Never an up-down-up spring: in a close-up it reads as a shaking picture. The same goes for the settle at the start of a shot.
- A fist or grip straight below or beside the shoulder leaves the elbow free to flip sides. Use a pose that is clearly bent outward, then run the arm scan.
- A hand on a switch or lever slides there over about 0.25 s, before the switch flips.

## Cut-outs: check the heads big
- Painting out the sheet's eyes, brows or mouth can wipe out the head outline beside them. Redraw that outline as a line, and erase splashes, tears and brow stubs that stick out past it.
- The crop line must pass outside hair tips, fins and ears.
- Run `tools/heads.mjs` (every head large, calm and shocked face, on a pink ground) before any scene is built, and compare with the sheet. In small contact sheets these faults are invisible; in 4K they are obvious.
- Raised brows stay inside the head. A painted mouth or beard hole under the live mouth gives two mouths.

## Object characters (volcano, hair, curtain, school building)
- The owner does not want "image drag": a picture that only slides, tilts or stretches. Trace the body, paint the features out, and give it live eyes, lids, mouth, jointed arms and walking feet.
- After painting a face out, view the blink frame at full size. Specks of the old brows, mouth and nose show only when the lids are down; cover them from a small list of patches in the body colour.
- If a traced head looks ragged, redraw it as one clean vector shape.
- Give a pose over time as keyframes (`[[time, pose, blend]]`). Blend a hand on and off a target with a weight.
- Pouring something brown or white: draw a labelled jug and a visible source, or it can look crude when paused.

## As clean as the sheet
"Cutting the characters doesn't look nice and clean" was the verdict on traced heads with ragged rims.
- Trace only what is hard to draw (hair, hats, horns, lace). Draw the face outline, lids, eyes and mouth live as smooth curves over the trace.
- Put the sheet pose and the rig side by side in one picture and compare widths: shoulders, waist, legs, sleeve length, shoes, pockets, pattern size and colour. Do this before the scenes and again before the 4K render. Bodies drawn wider than the sheet look like a different person.
- Animals get separate moving parts (neck, jaw, each leg, tail, wings, beak), never one sliding picture. An eye partly behind a snout is clipped by the snout's outline.
- A bulging eye keeps its ball when it blinks: the lid colour fills the whole ball. Without that the far eye turns into a white blob.
- A paper or cup passed between two people: both hands hold it for a moment before one lets go.

## Lessons from the 15-minute bad-grade film
- A seated figure is never the standing figure with its feet lowered: it still reads as standing. Clip the body at the hips, lay the coat or skirt out on the seat, and draw two short hanging legs over the edge.
- Things that circle a giant (pens, papers) must dip below the chin when they pass in front. Otherwise one of them lands across the eyes in every still.
- A held sheet starts in the raised `hold` pose at the cut. Raising it from a resting arm drags the paper across the body.
- A switch from one pose name to another inside a shot needs a keyframe (`[[0,'rest'],[t,'mouth']]`); a plain `T < t ? a : b` makes the arm jump.
- Never mirror a character that wears letters or numbers (A+, F, a grade gown). Turn the eyes instead.
- Fading clouds: change their colour, not their opacity. Transparent overlapping circles show every circle.
- When the ground slides down, put sky behind it, or a black strip opens at the top.
- Glow goes behind the body with a small touch over the hands. A big glow on top washes the clothes out.
- A page with a secret: reveal it by moving the camera or lifting something off it, not by letting the words appear.

## Lessons from the 18-minute mafia film
- One pair of arms per person. A giant close-up arm next to the person it belongs to reads as a third arm. Use the character's own arm with a target, and draw the fist again on top of the prop. Giant hands only work when their owner is out of frame.
- A hand that touches the speaker's own face needs the whole sleeve drawn over the head, shoulder to fist. If only the fist is in front, it floats.
- A traced guest with a fixed pose cannot hand anything over. Let the thing flutter down, slide along the table or arrive on a tray.
- Turning pale or grey: recolour the head and keep its black outline (saturation, then overlay or multiply, masked to the head). A see-through white layer looks like fog.
- Check what a face name really draws before using it: `frozen` is a wide grin, so it is wrong for fear. Crowd faces follow the same rule.
- A mystery character: decide early how often the face may show. Use back views, a blank face in thought bubbles and distance until the reveal.
- People sitting on steps: knees together, coat or skirt laid over them.
