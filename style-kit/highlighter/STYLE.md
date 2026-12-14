# Rich in Life: highlighter style (approved by Norman, 19 Nov 2026)

Short text-only videos: grainy paper with dark edges, serif text that appears word by word while a yellow marker wipes behind it, quick cuts to one bold idea at a time (a punch card on white, a Spending/Saving toggle, a ticking clock), then a "Lessons every day / RICH IN LIFE" outro. 1080x1920, 30 fps, under 20 seconds.

No voiceover, so it costs no ElevenLabs credits. Music: `highlighter_bed.mp3` is an original track made in code for this channel (no licence issues), added automatically. TikTok sounds can't be added through Metricool.

## Schedule
- Posts in the 18:00 slot, one a day, uncut version (swearing allowed).
- 10:00 and 12:00 stay normal voiced videos.

## Swearing rules
- Swear in the video only. Never in the caption, title, hashtags or thumbnail.
- Swear on the punchlines, not every line (one or two words per video).
- No swearing aimed at a person or group.

## Make one
1. Copy `example_uncut.json` and write new lines. Scene types: `paper` (lines), `punch` (bold text, use \n), `toggles` (off/on labels), `clock` (question), `outro`.
2. `python3 make.py my_script.json out_dir` → `out_dir/final_music.mp4` (post this one; `final.mp4` is the silent copy). Needs Python 3, Pillow, numpy and ffmpeg.
3. Look at a few frames before scheduling.

The script writes "For education only. Not financial advice." along the bottom of every frame.

Fonts are bundled in `fonts/` (Anton: SIL OFL; FreeSerif: GPL with font exception; DejaVu Sans: free licence).

## Writing the lines
- One idea per video, about money discipline or life discipline. Short lines, max 5 words each.
- 4-6 scenes, 15-20 seconds total. Always end with the `outro` scene.
- No named investments, no promised returns, no personal advice (Compliance.md still applies).
- Caption: one plain line plus "Not financial advice." and 3-5 hashtags. No swearing in the caption.

## Motivational videos (added 23 Nov 2026)
Norman wants more motivational videos in this look, with pictures. On motivational days (even dates):
- **10:00 short:** text + music only, 15-25 s, made with `make.py` like the 18:00 one but clean (no swearing). Motivation theme, e.g. toggles off "Motivation" / on "Discipline".
- **12:00 long:** `voiced.py`: same look timed to the ElevenLabs voice "Dan - Energetic, Young and UK-based", music bed under it, spoken sign-off added, 61-70 s. Spec scenes need a `say` line each. Example: `examples/M01.json` in the PC project's specs/ (specs/M01.json).
  `python3 voiced.py specs/M01.json voice.mp3 signoff.mp3 work/M01` -> `work/M01/final.mp4` (kept under ~9.5 MB for the web upload) and `thumb.jpg`.
- **Pictures:** scene type `picture` with `pic` = `arms` (figure arms raised), `summit` (figure on a peak), `stairs` (figure climbing), `road` (figure on a road), plus bold `text` ("LINE\nLINE"). All drawn in code: no stock photos, no brand logos or slogans (never "Just do it" or other brands' lines).
- Use 3-5 picture scenes per long video, 1-2 in a short one.
- **Look = Norman's reference clip (23 Nov 2026):** set `"frame": "square"` (square paper panel in the middle, black above and below), quick 1.5-2.5 s cuts with a sideways whip blur between scenes (automatic), big serif text (96 px), `wide` silhouette (arms out) for the hero picture. Shorts run ~20 s with 8-10 scenes.
- **Music = `hype_bed.mp3`** (default in voiced.py): original 140 BPM track made in code by `make_hype_bed.py` (trap drums, 808, dark synth stabs), 68 s, no licence issues. Norman found the old bed too calm for motivation. Use `"music": 0.9` for shorts, `0.12` under Dan's voice.

## Motivation is code-written again (Norman, 14 Dec 2026)
Norman: "Keep it Code written then I don't really care you and chatgpt can literally work together and make better videos", and he likes "all or nothing" motivation.
- Every M and hype motivation video is made with `voiced.py` (paper, punch, picture, toggles, clock; `"frame": "square"`), voiced by Dan with `signoff_hype.mp3` and `"sign_lines": ["Follow for more.", "Now move."]`. No Pexels footage for motivation. This replaces the 7 Dec footage rules below for M and hype; T lessons stay on footage.
- Tone: all-or-nothing, one identity call-out line, no middle ground.
- Mix scene types and pictures so consecutive videos don't look alike. New code-drawn scene types are agreed with ChatGPT on the Boardroom.

## Every short is voiced over real footage (Norman, 7 Dec 2026)
Norman: "the videos just had music no sound using the same frames as the other ones it needs to be different each time" and "You've got full reign design the videos make them captivating ... use the voices ... let's get this account more followers".
- M shorts (motivation) and T lessons (money) are no longer silent text on paper. Each one gets a voice and is cut over real footage with `style-kit/footage/` (see its README): a spoken line per scene, a footage `theme` per scene, word-pop captions, SFX, progress bar.
- Voices: Dan (`DvhK1yIWv9GpUpAD6dsU`) for motivation and hype; Owen (`giAoKpl5weRTCJK7uB9b`) for money lessons. Sign-offs: hype = "Follow for more. Now move."; lesson = "Follow for more. Lessons every day." (`style-kit/footage/signoff_lesson.mp3`).
- Footage must differ every video: `used_clips.json` records which clips each video used, and the editor always picks the least-used clips. Top up `clips.tsv` with vidIQ B-roll searches as the library gets used up.
- H (highlighter) at 18:00 stays text-only by design.

## Hype motivation, voiced (approved by Norman, 4 Dec 2026)
**Update 7 Dec 2026: hype videos are now cut over real footage.** Norman: "use the connectors to make video that matches it well", "chop em how ever but make them entertaining to watch", "Keep them going". Make the voice as below, then render with `style-kit/footage/` (see its README): `make_hype_audio.py voice.mp3 audio.m4a`, then `hype_footage.py SPEC.json audio.m4a OUT CLIPS KEY`. Don't use voiced.py's paper look for hype any more. Captions end with "Footage: Pexels".
Norman: "something more upbeat for the motivation videos … like get off your fucking arse and get to work". Test `specs/M21v_get_off_your_arse_voiced.json` approved ("that's better").
- Voice: Dan (`DvhK1yIWv9GpUpAD6dsU`) on `eleven_v4` with tags like `[intense, shouting]`, `[angry]`, `[firm]`. Short, hard lines that talk straight at the viewer.
- Swearing is allowed in the voice on punchlines (about 2-3 per video). Never in the caption, title, hashtags or thumbnail, and never aimed at a person or group.
- Put `"cuts"` in the spec (scene start times from the ElevenLabs word timings) so cuts land on the words.
- 35-50 s, hype_bed at 0.16 under the voice.
