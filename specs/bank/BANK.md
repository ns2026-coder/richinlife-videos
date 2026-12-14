# Script bank for 14-20 Dec 2026 (35 ready specs)

Written by Claude on 4 Dec (Norman: "Go for it"). The nightly **queue top-up** uses these first, then writes new ones when the bank runs out. Each spec has a `post` block with the title, caption and tags to use in Metricool (captions and titles are clean; any swearing is in the video only).

Suggested use per day: 10:00 = M short, 12:00 = voiced hype (M2xv), 18:00 = H (dated), 15:00 and 21:00 (YouTube only) = T lessons.
When a spec is used, move it to `specs/` and its video to `videos/` as usual, so it isn't used twice.

**14 Dec 2026 (Norman):** motivation videos stay code-written: our own drawn visuals (voiced.py: paper, punch, picture, toggles, clock), no Pexels stock footage. Voice them with Dan, then render with `voiced.py spec voice.mp3 - out`.

How to render (run ONE at a time; parallel renders clash):
- H: `python3 style-kit/highlighter/make.py specs/bank/H2026-12-14.json /tmp/H14` → `final_music.mp4`
- M short / T lesson: `python3 style-kit/highlighter/voiced.py specs/bank/T13_christmas_3_pots.json - - /tmp/T13` → `final.mp4`
- **Since 7 Dec every M short and T lesson is voiced over footage too** (Norman: no more silent, same-looking videos). For a bank spec without one, write `<name>.voice.txt`: one spoken line per scene, blank line between, audio tags like [confident]/[warm] for lessons and [firm]/[intense] for motivation, numbers in words, and add `"theme"` per scene plus `"signoff": "lesson"` on T specs. Voice: Owen `giAoKpl5weRTCJK7uB9b` for T, Dan for M (eleven_v4, once). Cuts: `python3 style-kit/footage/cuts_from_pauses.py specs/bank/<name>.json voice.mp3` (or word timings). Audio: `make_hype_audio.py voice.mp3 audio.m4a lesson|hype`. Render: `hype_footage.py spec audio.m4a out CLIPS_DIR <name>`.
- Voiced hype (footage style since 7 Dec): generate Dan from `<name>.voice.txt` (eleven_v4, once), run `cuts_from_words.py`, then `python3 style-kit/footage/make_hype_audio.py voice.mp3 audio.m4a` and `python3 style-kit/footage/hype_footage.py spec audio.m4a out CLIPS_DIR M27v` (download the clips in style-kit/footage/clips.tsv first). Output `out/final.mp4` → `videos/<name>_footage.mp4`.

Test renders on 4 Dec: T16, H2026-12-19 and M36 all rendered fine and frames were checked.

| Spec | Type | Title |
|---|---|---|
| `H2026-12-14` | H highlighter (make.py) | January remembers #shorts |
| `H2026-12-15` | H highlighter (make.py) | Buy now, pay later still means paying #shorts |
| `H2026-12-16` | H highlighter (make.py) | Gifts don't need to impress #shorts |
| `H2026-12-17` | H highlighter (make.py) | Where does your money go? #shorts |
| `H2026-12-18` | H highlighter (make.py) | Set a limit for the Christmas party #shorts |
| `H2026-12-19` | H highlighter (make.py) | Your phone still works #shorts |
| `H2026-12-20` | H highlighter (make.py) | A sale is still spending #shorts |
| `M27v_nobody_owes_you` | voiced hype (Dan, credits) | Nobody owes you anything #shorts |
| `M28v_scroll_less` | voiced hype (Dan, credits) | Put the phone down #shorts |
| `M29v_december_excuse` | voiced hype (Dan, credits) | Don't wait for January #shorts |
| `M30v_comfort_zone` | voiced hype (Dan, credits) | Nothing grows in your comfort zone #shorts |
| `M31v_two_jobs` | voiced hype (Dan, credits) | Hard work needs a plan #shorts |
| `M32v_prove_them_wrong` | voiced hype (Dan, credits) | Let your results talk #shorts |
| `M33v_one_year` | voiced hype (Dan, credits) | Give me one year #shorts |
| `M34_nobody_is_coming` | M short (voiced.py short) | Nobody is coming to save you #shorts |
| `M35_tired_isnt_a_reason` | M short (voiced.py short) | Tired isn't a reason to stop #shorts |
| `M36_small_wins_stack` | M short (voiced.py short) | Small things every day add up #shorts |
| `M37_your_circle` | M short (voiced.py short) | Your circle sets your level #shorts |
| `M38_finish_the_year` | M short (voiced.py short) | Finish the year strong #shorts |
| `M39_quiet_work` | M short (voiced.py short) | Quiet work, loud results #shorts |
| `M40_promise_to_yourself` | M short (voiced.py short) | Keep the promises you make to yourself #shorts |
| `T13_christmas_3_pots` | T money lesson (voiced.py short) | Christmas budget in 3 pots #shorts |
| `T14_whats_aer` | T money lesson (voiced.py short) | What AER means on savings #shorts |
| `T15_self_assessment` | T money lesson (voiced.py short) | Self Assessment deadline: 31 January #shorts |
| `T16_latte_maths` | T money lesson (voiced.py short) | The real cost of a daily £3.50 #shorts |
| `T17_one_month_ahead` | T money lesson (voiced.py short) | Get one month ahead #shorts |
| `T18_minimum_payment_trap` | T money lesson (voiced.py short) | The minimum payment trap #shorts |
| `T19_sinking_fund_car` | T money lesson (voiced.py short) | Stop car bills catching you out #shorts |
| `T20_cashback_isnt_saving` | T money lesson (voiced.py short) | Cashback isn't saving #shorts |
| `T21_pay_yourself_first` | T money lesson (voiced.py short) | Pay yourself first #shorts |
| `T22_emergency_fund_target` | T money lesson (voiced.py short) | How big should your emergency fund be? #shorts |
| `T23_round_ups` | T money lesson (voiced.py short) | Round-ups: saving without noticing #shorts |
| `T24_gift_list_rule` | T money lesson (voiced.py short) | Write the gift list before you shop #shorts |
| `T25_payday_plan` | T money lesson (voiced.py short) | A 10-minute payday plan #shorts |
| `T26_free_fun` | T money lesson (voiced.py short) | Free things to do in December #shorts |


**7 Dec 2026:** 8 more specs added (M44-M47, T27-T30). Used on 7 Dec to fill 14-21 Dec: T15-T17, T19, T20, T22-T30, M35, M37-M39, M44-M47, H2026-12-18, H2026-12-19, M27v, M33v.
| `M48v_no_english` | voiced, CODE VISUALS ONLY (Dan voice + voiced.py, no stock footage; Norman 14 Dec) | Nobody handed you this #shorts |
| `M49v_eldest` | voiced, CODE VISUALS ONLY (Dan voice + voiced.py, no stock footage; Norman 14 Dec) | Do it anyway, they're watching #shorts |
