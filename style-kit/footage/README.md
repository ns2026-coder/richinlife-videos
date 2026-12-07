# Hype footage style (Dec 2026)

Norman (4 Dec): "use the connectors to make video that matches it well". On 7 Dec: "chop em how ever but make them entertaining to watch", "use vidiq to help".

`hype_footage.py` re-cuts an already-voiced hype video over free Pexels B-roll found with vidIQ's B-roll search. The original audio is kept, so it costs no ElevenLabs credits.

- Fast cuts: a new shot every ~1.25 s, alternating two clips per line; 0.45 s cuts on the sign-off
- Punch-in / pull-out zoom on every shot, auto exposure per clip, contrast + vignette grade
- White flash on the big lines (punch, toggles, sign-off), and a shake on punch lines
- Captions pop word by word (Anton, white with a black outline, last line on a yellow marker box); toggles show the old word struck through in red, then the new one
- SFX: whoosh on every cut, boom/hit on big lines, ticks on clock lines (made with ffmpeg, because vidIQ's SFX files are hosted where the sandbox can't reach)
- Yellow progress bar at the top
- vidIQ outlier research (7 Dec): breakout hype edits are "B-roll over voiceover", with high visual change matched to the speech, guiding text and SFX

Footage credits are in `videos/*_footage.credits.txt`. Clip list: `clips.tsv`.

Run: `python3 hype_footage.py SPEC.json OLD.mp4 OUT_DIR CLIPS_DIR M22v` (download the clips from clips.tsv into CLIPS_DIR first).

New hype video from a fresh voice: `python3 make_hype_audio.py voice.mp3 audio.m4a`, then `python3 hype_footage.py SPEC.json audio.m4a OUT CLIPS_DIR KEY`. Keys without a hand-picked shot list get shots picked automatically from the words on each line (`auto_shots`). Run with stdin from /dev/null when looping.
