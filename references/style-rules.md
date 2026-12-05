# Style rules (from the owner's feedback, 2026-11-23)

Three reference reels define the look: "cowboy captions" (stacked multi-font, multi-colour words behind the
head, single words on the chest, face-cropped cuts), a realtor edit (one big word behind the head with a small
label, counting numbers) and a car-detailer ad (stacks riding on the chest, glowing key words). The engine
copies them; these rules are the corrections made on the way.

## Type

- **Stacks, not sentences.** 2-4 words per stack (5 if it holds a key word); break at punctuation or a pause
  over 0.45 s; never strand "to"/"the" at the end of a stack. Words pop in at their own spoken moment and the
  stack leaves together.
- **Ordinary stacks ride at the waist**, not the chest (chest height read as "too high up"), about three
  quarters of the way from shoulders to hips.
- **A different colour scheme for every video** in a batch (cool blues, greens, coral and pink, the warm
  yellow set, ...). Reusing one palette made the reels feel the same.
- **Three roles in a stack:** little function words (white, 52-64 px, neighbours share a line), ordinary words
  (white, heavy sans), and one accent word. In a chest stack the accent is the longest content word.
- **Key words** (the plan's `keys`) make a *head* stack: the key word is fitted up to ~230-270 px, alternating
  a heavy sans (Halenoir Black) and a bold italic serif (Apple Garamond Bold Italic), cycling the reel's
  palette (yellow, white, orange, hot pink in the reference palette), with a soft glow in its own colour.
- **Behind the head, never unreadable.** Head stacks are composited under a person matte. The stack is lifted
  in steps until the person covers under 30 % of it; if no position works it is drawn in front. The whole
  stack is clamped on screen.
- **Gradient fills, never flat colour** (owner, 2026-12-04, after a reference reel: flat type "looks flat").
  A coloured word is the full colour at its left and right ends and almost white through the middle, like a
  sheen; white words are white with a faint cool grey along the bottom. Glows have two layers, a tight rim and a
  wide bloom, in the word's own colour. A first attempt with a diagonal pale-to-dark gradient was rejected as
  not matching. `"gradient": false` in `work/project.json` restores solid fills.
- **Type on clothing of the same colour:** give that colour a lighter bloom with the reel key
  `glow={colour: glow colour}` (royal words on a royal polo bloom in light royal). Light blue / cyan accents were
  rejected for one client in favour of royal: ask before reusing a pale accent.
- **A stack that cannot fit behind the head** in a tight close-up rides at the waist, never over the face.
- **Type never snaps** (owner, 2026-12-04: captions "snapping to places ... tracked to the body and snapping
  around"). One person is followed per shot; a stack rides on the speaker only if they are in view when it
  appears, otherwise it sits in the fixed centre spot for its whole life; a stack moves at once only on a
  picture cut and otherwise glides, at most 30 px a frame. A word behind the head comes forward if the speaker
  moves in front of it. Run `jumps.py` after rendering: it must report 0 jumps.
- **Lower-case** throughout; keep only `?` and `!` on key words. Numbers count up from zero over ~0.5 s
  ("$8,000", "3,500").
- **Nothing else on screen.** The owner removed: rounded/glass boxes, checklists, counters in cards, name
  plates, and "free quote" lines. Allowed extras: a plain website line at the very end, a star row, a row of
  icons, a tilted stamp word, a cut-out sticker for a meme beat, a small corner note.
- Fonts used: Halenoir Black / Bold, Apple Garamond Bold Italic. Never Arial.

- **Brand name spoken = logo shown.** When the owner's company name is said, its logo pops in at the caption
  position instead of the words (`"brand"` in `work/project.json`: phrase, logo path, width). No caption words
  under the logo; it stays clear of the end-card website line.
- **Names:** check spellings with the owner (the Canopy presenter is "Nicola", not "Nicolo").

## Picture

- **Face crops on jump cuts.** Shots of the same clip step through: full frame, close (head ~205 px wide),
  full, medium (~165 px). The crop follows the face with easing; each cut starts tracking afresh so nothing
  glides in. Two people in frame: crop no tighter than 1.1x.
- **B-roll** enters and leaves with a 0.2 s whip-zoom and a whoosh. Every cutaway must show what is being said
  at that moment. When there is no real footage of something described, a generated "recreated view" can be
  used at the owner's request, marked with a small corner note.
- **A line with no usable picture** (sound-only take) can run over a montage: explicit `shots` with `"b"` as the
  fifth value give untracked footage with a slow push-in, a whip on each cut and centred captions.
- **3D design renders** or other outside clips can be cutaways (give an absolute path); crop off any caption
  strip that shows a client's address.
- **Colour:** ask before touching it. The owner's latest instruction was no colour editing at all
  (`"grade": false` in `work/project.json` leaves the footage exactly as shot). When grading is wanted:
  barely-there S-curve. A clip is pulled down only when its mean brightness is clearly high, with a
  gamma no lower than 0.88 and a soft highlight roll-off. "Too intense" was the feedback on anything stronger.

## Sound

- Lav voice, cleaned and levelled to about -15 LUFS. Add the camera's own sound (`cam_mix`) when people without
  a lav speak.
- Cut "um"/"uh", pauses over 0.24 s, and silence at the edges of every range. Comedy skits keep longer pauses
  (`pause=0.6`).
- Music bed about 25 dB under the voice (`MUSIC_LEVEL = 0.011`); the first pass at -15 dB was "way too loud".
- Every recording in a reel is levelled to the same speech loudness before joining, so a question picked up by
  the camera sits next to a lav answer; trim one with the reel key `mic_gain={mic: factor}`.
- **Check who wears which lav for every recording.** Transmitters get swapped during a shoot day, and `sync.py`
  picks the highest correlation, not the closest mic: a speaker cut from the other person's lav sounds far away.
- Sound effects from the owner's pack only, spread across the pack, at most three uses of a file per reel:
  a soft tick as each head stack lands, a whoosh on B-roll, a hit on stamps and stickers.

## Publishing notes

- Upload the untouched masters ("max quality"); web copies for a site gallery can be ~2.5 Mbit/s.
- Set a cover frame per reel (a key-word moment with the face visible).
- Two a day reads well: one in the morning, one in the evening.
