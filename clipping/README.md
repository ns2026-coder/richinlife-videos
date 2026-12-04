# Clipping page toolkit

For Norman's separate clipping page (paid campaigns on Content Rewards / Whop). Not Rich in Life.

## Make one clip
1. Join the campaign and download its approved footage (only use what the brief gives you).
2. Get word timings for the source video **once**: ElevenLabs speech-to-text (Claude runs `creative_transcribe_audio`) → save as `words.json` (list of `{text, type, start, end}`).
3. Pick the moment (20-60 s, the hook in the first 2 s), then:
```
python3 clipper.py source.mp4 12:30 13:05 out.mp4 --words words.json --hook "He turned £0 into a business" --mode crop --x 0.45
```
- `--mode crop` fills the screen around one speaker (`--x` = where they sit, 0 left to 1 right).
- `--mode blur` keeps the whole frame with a blurred background (two people on screen).
- Output: 1080x1920, captions 3 words at a time with the spoken word in yellow, loudness -14 LUFS.
4. Look at a frame strip before posting. Follow the campaign brief (tags, logos, banned footage).

Tested 4 Dec 2026 on a 16:9 test video (both modes).

## Brand files
`brand/<name>/profile_picture.png` (1080x1080) and `youtube_banner.png` (2560x1440, text inside the safe area) for three name options. Make another with `python3 brand.py "Name" XY brand/out`.
