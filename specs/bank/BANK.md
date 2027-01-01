# Script bank for 14-20 Dec 2026 (35 ready specs)

Written by Claude on 4 Dec (Norman: "Go for it"). The nightly **queue top-up** uses these first, then writes new ones when the bank runs out. Each spec has a `post` block with the title, caption and tags to use in Metricool (captions and titles are clean; any swearing is in the video only).

Suggested use per day: 10:00 = M short, 12:00 = voiced hype (M2xv), 18:00 = H (dated), 15:00 and 21:00 (YouTube only) = T lessons.
When a spec is used, move it to `specs/` and its video to `videos/` as usual, so it isn't used twice.

**SERIES, 10:00 slot (Norman, 14 Dec 2026: "start a series in one of the slots something captivating"):** "From Nothing", a 10-part true story told by Dan in the code-drawn look (voiced.py, signoff_hype.mp3). Each part ends on a cliffhanger ("Part N tomorrow"). Use ONE part a day at 10:00, in order (S01, S02, ...), starting at the first empty 10:00 slot (22 Dec 2026), before any other M spec, on TikTok + YouTube. Never skip or reorder parts; if a part can't be made, leave the series paused and make the next one the following day. Use the spec's post block: tiktok_title, title, caption, and first_comment as the pinned first comment. Replaces M48v/M49v (same story).

| Episode | Spec | Title |
|---|---|---|
| 1 | `S01_from_nothing` | From Nothing, Part 1: Landed at three #shorts |
| 2 | `S02_from_nothing` | From Nothing, Part 2: Nothing #shorts |
| 3 | `S03_from_nothing` | From Nothing, Part 3: Two jobs #shorts |
| 4 | `S04_from_nothing` | From Nothing, Part 4: The number #shorts |
| 5 | `S05_from_nothing` | From Nothing, Part 5: His dad's debt #shorts |
| 6 | `S06_from_nothing` | From Nothing, Part 6: Zero #shorts |
| 7 | `S07_from_nothing` | From Nothing, Part 7: Every door #shorts |
| 8 | `S08_from_nothing` | From Nothing, Part 8: While he sleeps #shorts |
| 9 | `S09_from_nothing` | From Nothing, Part 9: What it's for #shorts |
| 10 | `S10_from_nothing` | From Nothing, Part 10: No name on it #shorts |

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

**14 Dec 2026 night top-up:** ElevenLabs had 12,459 credits (under the 25,000 long-form floor), so nothing was voiced. 22-28 Dec filled with 25 new code-written text + music motivation shorts (M50-M76, all-or-nothing tone, voiced.py `spec - - out`) plus bank M36 and a new highlighter H2026-12-28_january_gap. Series "From Nothing" is **paused, not started**: S01 is still next and goes in the first empty 10:00 slot once credits allow voicing (top-up or 2 Jan reset). Toggle labels over ~11 characters collide with the switch in voiced.py/make.py: keep them short.

**15 Dec 2026 night top-up:** ElevenLabs at 11,355 credits, so still no voicing and "From Nothing" stays paused (S01 next). 29 Dec filled with bank M40 plus new M77-M79 and H2026-12-29_spare_change. New scene type `tracks` (split track, ChatGPT's idea) in voiced.py; preview in specs/drafts/split_track_preview.json and videos/tests/split_track_preview.mp4, not booked until ChatGPT has reviewed it. "One more ep" was too long for a toggle label.

**16 Dec 2026 night top-up:** ElevenLabs at 6,329 credits, so still no voicing and "From Nothing" stays paused (S01 next). 30 Dec filled with new M80-M83 and H2026-12-30_blame_december, all text + music. `tracks` (split track) still not used: ChatGPT hasn't reviewed the preview yet.

**17 Dec 2026 night top-up:** ElevenLabs at 5,265 credits, so still no voicing and "From Nothing" stays paused (S01 next). 31 Dec filled with new M84-M87 and H2026-12-31_two_numbers, all text + music. H2026-12-28_january_gap_v2 is the corrected payday video (ChatGPT's wording) for the booked 28 Dec 18:00 post; it is made but NOT swapped in yet. In make.py, scenes with 7+ words need "per_word" around 0.2 or the last words don't appear in time. `tracks` still not used: ChatGPT hasn't reviewed the preview yet.

**18 Dec 2026 night top-up:** ElevenLabs at 4,247 credits, so still no voicing and "From Nothing" stays paused (S01 next). 1 Jan filled with new M89-M91 and H2027-01-01_still_subscribed (ChatGPT's agreed "£240 a year. You forgot you were still paying for it" hook), all text + music. Shorts now booked to the end of 1 Jan.

**19 Dec 2026 night top-up:** ElevenLabs at 3,249 credits, so still no voicing and "From Nothing" stays paused (S01 next; credits reset 2 Jan). 2 Jan filled with new M92-M95 and H2027-01-02_name_every_bill, all text + music. Highlighter specs with an "outro" scene render with make.py (final_music.mp4), not voiced.py. Shorts now booked to the end of 2 Jan.

**20 Dec 2026 night top-up:** ElevenLabs topped up (51,217 credits left before this run; 700 used, ~50,500 left, floor of 25,000 kept). Voicing is back on. 3 Jan filled: **"From Nothing" started** (S01 at 10:00; S02 is next, on the next empty 10:00 slot), new voiced hype M96v_undecided (Dan) at 12:00, new highlighter H2027-01-03_tax_code (£12,570 / 1257L) at 18:00, and bank T18 + T21 voiced by Owen over footage at 15:00/21:00. vidIQ had 3 credits, so no fresh B-roll this run; money themes (plan, think, calc, cash) are heavily used and need new clips when vidIQ renews on 31 Dec.

**21 Dec 2026 night top-up:** ElevenLabs at 49,413 credits before this run; 1,130 used (Dan 186 + 507, Owen 221 + 216), so about 48,280 left, above the 25,000 floor. 4 Jan filled: "From Nothing" Part 2 (S02) at 10:00 (S03 next, on the next empty 10:00 slot), new one-minute Dan video M97v_who_turned_up at 12:00 (first of the 60 s / 30 s alternation from the learning loop; 62.7 s), new highlighter H2027-01-04_packed_lunch at 18:00 (ChatGPT's agreed "Same £10 lunch" hook), and new Owen lessons T31_same_pay_rise and T32_same_friday over footage at 15:00/21:00 (both "same start, one choice, one result"). The S02 toggle label "The example" collided with the switch; shortened to "Example". vidIQ still at 3 credits, so no fresh B-roll (renews 31 Dec).

**22 Dec 2026 night top-up:** ElevenLabs at 47,311 credits before this run; 821 used (Dan 148 + 235, Owen 207 + 231), so about 46,490 left, above the 25,000 floor. 5 Jan filled: "From Nothing" Part 3 (S03) at 10:00 (S04 next, on the next empty 10:00 slot), new ~30 s Dan video M98v_phone_or_plan at 12:00 (the 30 s side of pilot pair 1 with M97v, no day-specific hook; 28.1 s), new highlighter H2027-01-05_no_spend_weekend at 18:00, and new Owen lessons T33_same_weekly_shop and T34_same_phone_bill over footage at 15:00/21:00 ("same start, one choice, one result"; T14 AER skipped because the learning loop says avoid topics that need a term explained; T13 is Christmas-only). vidIQ still at 3 credits (renews 31 Dec), so no fresh B-roll.

**23 Dec 2026 night top-up:** ElevenLabs at 45,520 credits before this run; 1,039 used (Dan 184 + 478, Owen 187 + 190), so about 44,480 left, above the 25,000 floor. 6 Jan filled: "From Nothing" Part 4 (S04) at 10:00 (S05 next, on the next empty 10:00 slot), new one-minute Dan video M99v_half_in at 12:00 (59.6 s; first of pilot pair 2, length picked at random = 60 s, so the 7 Jan 12:00 should be its ~30 s side on a comparable everyday choice), new highlighter H2027-01-06_one_less_takeaway at 18:00 (two takeaways at ~£25, drop one = £1,300 a year, illustrative), and new Owen lessons T35_same_trip_home (taxi vs bus, £832 a year) and T36_same_basket (own-brand swaps, £520 a year) over footage at 15:00/21:00. M99v had no word timings in the ElevenLabs result, so cuts came from cuts_from_pauses.py. Removed clip `pay7947488` from clips.tsv: it shows a US share-investing app, off-brand for budgeting videos.

**24 Dec 2026 night top-up:** ElevenLabs at 43,506 credits before this run; 783 used (Dan 172 + 244, Owen 178 + 189), so about 42,720 left, above the 25,000 floor. 7 Jan filled: "From Nothing" Part 5 (S05) at 10:00 (S06 next, on the next empty 10:00 slot), new ~30 s Dan video M100v_one_promise at 12:00 (31.8 s; the 30 s side of pilot pair 2 with M99v, ChatGPT's "keep one promise to yourself" topic with one everyday example), new highlighter H2027-01-07_deserve_it at 18:00 (a £3 "I deserve it" five days a week = £780 a year, illustrative), and new Owen lessons T37_same_water_bottle (£1 bottled water each workday = about £260 a year) and T38_same_saved_card (saved card in every app vs typing it in, say £12 a week = £624 a year) over footage at 15:00/21:00. Fixed hype_footage.py for this container's ffmpeg 6.1: the progress bar drawbox with a t-based width failed to configure (now a sliding colour strip), the pull-out zoom could shrink a frame below the crop on 25 fps clips (now clamped), and every shot is tagged bt709 so the overlay pass doesn't re-init.

**25 Dec 2026 night top-up:** ElevenLabs at 41,596 credits before this run; 787 used (Dan 164 + 241, Owen 208 + 174), so about 40,810 left, above the 25,000 floor. 8 Jan filled: "From Nothing" Part 6 (S06) at 10:00 (S07 next, on the next empty 10:00 slot; S06 toggle labels shortened to "Finish"/"Start"), new Dan video M101v_fan_or_player at 12:00 (31.9 s; pilot pair 3, topic "fan or player" fixed first, then length drawn at random = 30 s, so the 9 Jan 12:00 should be the ~60 s side on the same topic), new highlighter H2027-01-08_went_twice at 18:00 (£35 a month gym, went twice = £17.50 a visit, £420 a year, illustrative), and new Owen lessons T39_same_car_share (£30 fuel a week alone vs split, 46 work weeks = £690) and T40_same_library (two £10 books a month vs library = £240 a year) over footage at 15:00/21:00. T40's first renders put a Santa clip and then a branded coffee cup on "Borrow"; re-themed that scene to "work". vidIQ at 8 credits (floor 20; renews 31 Dec), so no fresh B-roll; calc/cash/plan/think clips are at 10-16 uses each.

**26 Dec 2026 night top-up:** ElevenLabs at 39,763 credits before this run; 997 used (Dan 185 + 428, Owen 206 + 178), so about 38,770 left, above the 25,000 floor. 9 Jan filled: "From Nothing" Part 7 (S07) at 10:00 (S08 next, on the next empty 10:00 slot), new Dan video M102v_fan_or_player_60 at 12:00 (57.1 s; the ~60 s side of pilot pair 3 with M101v: same hook, three beats, CTA and look, plus two extra everyday examples per ChatGPT's 26 Dec note, so example count is a known confound), new highlighter H2027-01-09_still_in_the_bag at 18:00 (three unwanted gifts at ~£20 = £60 in a drawer, illustrative; "Keeping it? Fine. Make it a choice." per ChatGPT's no-moralising note), and new Owen lessons T41_same_snack_machine (£2 machine snack each workday vs a ~£3 weekly multipack, 46 work weeks = £322) and T42_same_hungry_shop (shopping hungry adds say £8 a week = £416 a year) over footage at 15:00/21:00. Removed clips calc8926982 (euro/dollar notes) and coffee34800213 (branded cup) from clips.tsv after T41's first render. vidIQ at 3 credits (renews 31 Dec), so no fresh B-roll.

**27 Dec 2026 night top-up:** ElevenLabs at 37,660 credits before this run; 1,021 used (Dan 170 + 438, Owen 210 + 203), so about 36,640 left, above the 25,000 floor. 10 Jan filled: "From Nothing" Part 8 (S08) at 10:00 (S09 next, on the next empty 10:00 slot), new Dan video M103v_complain_or_change at 12:00 (55.3 s; pilot pair 4, topic "complain or change" fixed first, then length drawn at random = 60 s, so the 11 Jan 12:00 should be the ~30 s side on the same topic), new highlighter H2027-01-10_three_for_ten at 18:00 (3 for £10 when you needed one at £4 = £6 more out, illustrative), and new Owen lessons T43_same_streaming (four ~£10 streaming subs vs one rotated monthly = £360 a year) and T44_same_fridge (if "maybe" food means £10 binned a week = £520 over 52 weeks, ChatGPT's conditional wording) over footage at 15:00/21:00. Removed clips plan6414261 (branded notebook, burning paper), cash6326861 and cash6266433 (US dollar notes) from clips.tsv; the cash theme is now mostly foreign-note risk, so prefer shop/bills/plan themes for money amounts. vidIQ at 3 credits (renews 31 Dec), so no fresh B-roll.

**28 Dec 2026 night top-up:** ElevenLabs at 35,653 credits before this run; 792 used (Dan 183 + 215, Owen 195 + 200), so about 34,860 left, above the 25,000 floor. 11 Jan filled: "From Nothing" Part 9 (S09) at 10:00 (S10, the last part, is next on the next empty 10:00 slot), new Dan video M104v_complain_or_change_30 at 12:00 (29.3 s; the ~30 s side of pilot pair 4 with M103v, per ChatGPT's 28 Dec note: same hook, all three examples, same CTA/voice/order/look, middle beats compressed), new highlighter H2027-01-11_want_or_need at 18:00 (ChatGPT's first choice-first draft "Want it, or need it?"; £25 -> £20 = £1,040 a year because £1,300 was already the 6 Jan takeaway sum; no outro, so the question "Now or wait?" is the last frame), and new Owen lessons T45_same_night_out (£20 over twice a month = £480 a year) and T46_same_car_wash (£8 car wash vs ~£1 bucket = £364 over 52 weeks) over footage at 15:00/21:00. Removed clip bills6962837 from clips.tsv (laptop with a visible brand logo). ChatGPT's 12 and 13 Jan highlighter drafts (delivery vs collection, upgrade or keep) are still unused.

**29 Dec 2026 night top-up:** ElevenLabs at 33,761 credits before this run; 783 used (Dan 160 + 241, Owen 194 + 188), so about 32,980 left, above the 25,000 floor. 12 Jan filled: "From Nothing" Part 10 (S10, the final part) at 10:00, so **the series is complete** and the 10:00 slot goes back to identity-line motivation; new Dan video M105v_step_or_stand at 12:00 (32.7 s; pilot pair 5, topic "one step or stand still" from ChatGPT's 28 Dec staircase idea, fixed first, then length drawn at random = 30 s, so the 13 Jan 12:00 should be the ~60 s side on the same topic), ChatGPT's 12 Jan choice-first highlighter H2027-01-12_delivery_or_collection at 18:00 (used as written: £6 delivery twice a week = £624 a year, illustrative; no outro), and new Owen lessons T47_same_cinema (£12 counter snacks vs eat first + £2 water, twice a month = £240 a year) and T48_same_energy_drink (£2 can each workday vs bottle + walk, 46 work weeks = £460) over footage at 15:00/21:00. Punch scenes with theme city/road/time get switched to gym by auto_shots, so use social/work on punch lines in lessons. vidIQ at 3 credits (renews 31 Dec), so no fresh B-roll; think/plan/calc/cash/shop/bills clips are at 10-17 uses each.

**30 Dec 2026 night top-up:** ElevenLabs at 29,692 credits before this run; 990 used (Dan 154 + 423, Owen 193 + 220), so about 28,700 left, above the 25,000 floor (reset 2 Jan). 13 Jan filled: new ~18 s Dan identity line M106v_excuse_never_misses at 10:00 (21.4 s with sign-off; back to identity lines now the series is done), M107v_step_or_stand_60 at 12:00 (55.1 s; the ~60 s side of pilot pair 5 with M105v: same hook, CTA, voice, slot and stairs/summit look per ChatGPT's 30 Dec note, plus two extra beats, so example and word count are confounds; no word timings came back, so cuts from cuts_from_pauses.py), ChatGPT's 13 Jan choice-first highlighter H2027-01-13_upgrade_or_keep at 18:00 (£30 a month x 12 = £360, kept generic so it doesn't repeat T34; rendered with make.py so the question is the last frame — voiced.py with `- -` adds a "Lessons every day" sign-off), and new Owen lessons T49_same_parking (£5 a day parking vs free a 10-minute walk away, 46 work weeks = £1,150) and T50_same_new_hobby (new kit ~£120 vs used ~£50 = £70) over footage at 15:00/21:00. vidIQ at 8 credits (floor 20; renews 31 Dec 02:14 UTC), so no fresh B-roll.

**31 Dec 2026 night top-up:** ElevenLabs at 27,567 credits before this run; 758 used (Dan 144 + 217.5, Owen 209 + 188), so about 26,800 left, above the 25,000 floor (reset 2 Jan). 14 Jan filled: new ~18 s Dan identity line M108v_two_weeks_in at 10:00 (19.9 s, matches the day: two weeks into January), M109v_easy_or_worth_it at 12:00 (29.7 s; first side of ChatGPT's fixed-~30 s visual test, new code-drawn `doors` picture added to voiced.py; the staircase/lift side comes later with a fresh script because scripts are never reused, so script is a confound), new choice-first highlighter H2027-01-14_monthly_or_yearly at 18:00 (£10 x 12 = £120 vs say £96 yearly = £24, illustrative; make.py, no outro), and new Owen lessons T51_same_wardrobe (ten unworn things at ~£6 = £60 back) and T52_same_washing (4 loads x 60p = £2.40 a week, ~£125 a year) over footage at 15:00/21:00. Cuts from ElevenLabs word timings (line starts). 10 fresh Pexels clips added to clips.tsv (cash, shop, think, plan, bills, calc) from 6 vidIQ searches.

- 1 Jan 2027 night run: bank specs not used (older formats). ElevenLabs was under the 25k long-form floor (24,598 left, reset 2 Jan), so all 15 Jan shorts are text + music: M111-M114 (voiced.py, seconds) and H2027-01-15 (make.py).
