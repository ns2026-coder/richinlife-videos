# Vastora TikTok video playbook

How the weekly Vastora video run works. Store: hellovastora.com (Shopify "Vastora", GBP). TikTok is posted through Metricool (brand id 8432316, timezone Europe/London).

## Format switch (9 Dec 2026): photo carousels first
Metricool data for 1–8 Dec: every photo carousel post got about 200–230 views, but 7 of the 8 voiced video posts got **0 views** (the remaining video got 202). The likeliest cause is that TikTok marks re-cut supplier ad footage as unoriginal and doesn't show it. Norman said "fix it, don't wait on me", so until a video post gets views again:
- **Every weekly slot is a photo carousel**, not a video. Build each one from 4–5 frames of our own edited `_voice.mp4` videos (blurred, with our captions and the link): `ffmpeg -ss T -i file -frames:v 1 -vf scale=1080:1920 -q:v 3`. Use different frames from different moments, end on the "Order now at hellovastora.com" card, and check a contact sheet first (no near-duplicate frames, nothing odd in shot). Save them in `vastora/carousels/<product><n>_<slide>.jpg`, push them, and use the raw.githubusercontent URLs as `media`.
- Photo posts: `autoAddMusic true` (allowed on photo posts, so no voiceover is needed and no ElevenLabs credits are spent). Images must be at most 1080 px wide (the 2 Dec Tap Extender post failed with larger ones).
- **One test video a week at most**, in a new style (a new hook, not a re-cut of the same Beckett clip order). If it gets more than 0 views within 48 hours, note it in RUN_LOG and widen video posts again.
- **Each run, read last week's views first** (Metricool TKPO01, TKPO06 duration, TKPO07 views; duration 0 = a photo post) and write them in RUN_LOG.
- Christmas wording: delivery is from overseas suppliers. From 14 Dec, don't promise it'll be a gift in time for Christmas ("stocking filler", "Secret Santa, sorted"). Use gift ideas that don't depend on the date, unless the product page confirms UK delivery in time.

## Hard rules (from Norman)
- **Every video has a voiceover. None go out silent.** TikTok won't add automatic music to video posts through Metricool.
- **Every video shows `hellovastora.com`**: small along the bottom the whole way through, then an "Order now at / hellovastora.com" end card on the last clip.
- Only post videos for products that are **ACTIVE in Shopify**. Check first, because a video for a draft product sends people to a dead page.
- Never post the Beckett clips as they are. Re-cut them, blur out other creators' burned-in captions, add our own captions and remove the original audio.
- Don't make videos for the Wine Pump (TikTok doesn't allow ads that promote alcohol) or the Laser Slingshot.
- Keep claims honest: the charger is 1500mAh, a top-up and not a full charge. The football reflects light and doesn't glow.

## Assets
- `clips/<product>/adN.mp4`: original Beckett ad clips (576x1024 or 540x960)
- `tools/build.py`: the ffmpeg builder (scale to 1080x1920, blur bands, Poppins Bold captions, link on every video, end card). `seg(file, start, end, [blur bands as (top, bottom) height fractions], [caption lines], caption_y, end=False)`
- Finished videos: `vastora_<product>_<n>.mp4`. Voiced versions end in `_voice.mp4`. Only the `_voice` versions get scheduled.

## Burned-in caption positions to blur (fractions of the frame height)
| Clip | Text band(s) | Notes |
|---|---|---|
| gamecase ad1 | 0.12–0.34 | |
| gamecase ad2 | 0.14–0.31 | |
| gamecase ad3 | 0.45–0.63 | |
| gamecase ad4 | 0.10–0.24 and 0.58–0.72 | |
| gamecase ad5 | 0.10–0.29 and 0.60–0.74 | |
| gamecase ad6, ad7 | none | clean |
| charger ad1 | 0.66–0.88 | |
| charger ad2 | 0.28–0.47 (first 4s only) | later frames have text over the phone screen |
| charger ad3 | none | clean |
| football ad1 | none | clean night footage |
| football ad2 | 0.08–0.36 | |
| football ad3 | 0.15–0.36 | |
| football ad4 | 0.08–0.46 | |
| dispenser ad1 | top text plus a comment sticker around 0.55–0.70 | use sparingly |
| dispenser ad2 | 0.03–0.40 | |
| dispenser ad3 | US soda brands on screen | avoid |
| dispenser ad4 | none | clean, 38s |
| octopus ad1 | 0.15–0.33 and 0.80–0.95 | the original caption swears, so blur it fully |
| octopus ad2 | none | clean |
| octopus ad3 | 0.60–0.80, plus cartoon stickers at the end | avoid |
| balloons ad1 | 0.08–0.36 and 0.48–0.62 | |
| balloons ad2 | 0.15–0.32 | |
| balloons ad3 | 0.08–0.45 | |
| balloons ad4 | 0.08–0.42 | |

## Voiceover
- ElevenLabs voice **Cedric M** (`RC8oAA5RAiRVQbaOrbkz`), model `eleven_v4`, 1 take (generations_count 1). Flow "Vastora TikTok voiceovers - Game Case" (`KyxI9WDUf4obVvmNWWzL`), or a new flow per week.
- Script: about 30–40 words, a hook first, ending "Order now at hello vastora dot com." UK English.
- Get the take's `full_res_url` with creative_get_generations and download it with curl. Then mux: delay the voice by 0.3s, loudnorm I=-14, and freeze the last frame (`tpad`) if the voice runs longer than the video.

## Posting
- Push the videos to `ns2026-coder/richinlife-videos` under `vastora/`, then create the Metricool posts with the media URL `https://raw.githubusercontent.com/ns2026-coder/richinlife-videos/main/vastora/<file>`.
- tiktokData: `privacyOption PUBLIC_TO_EVERYONE`, `commercialContentOwnBrand true`, `autoAddMusic false` (video posts reject true).
- Slots: 12:30 and 19:00, at most 2 posts a day. Check getScheduledPosts first so nothing doubles up.
- **Rotation (Norman's rule):** each day's posts must be different products. Never put the same product on two days in a row or twice in one day, counting photo AND video posts. Alternate products (A, B, A, B...). If there aren't enough products, leave the slot empty rather than repeat one.
- Captions: a short hook, then "Order at hellovastora.com 🔗", then 4–5 hashtags including #ukshop.
