# Rich in Life long-form (YouTube, 16:9)

Norman, 4 Dec 2026: one long-form video a day, 2-3 minutes (ElevenLabs credit budget: about 68,700 a month, roughly 2,300 a day, 1 credit per character on every model).
Voice: **Owen - Engaging British Narrator** (`giAoKpl5weRTCJK7uB9b`), model `eleven_v4`. Norman asked for a captivating voice, not deadpan, so each beat can carry an audio tag (`[excited]`, `[curious]`, `[dramatic pause]`).

## Make one
1. Write `longform/specs/LNN_slug.json` (see L01). Each beat: `say` (spoken, and also the on-screen caption; numbers written as words), `tag` (optional voice direction, not shown), `card` (what's on screen: title, big, number, list, versus, question).
2. Voice text: tags + says joined, e.g. `specs/L01_*.voice.txt`. Keep it to ≤ 2,300 characters (2-3 minutes).
3. Generate with ElevenLabs `creative_generate_speech` (voice above, `eleven_v4`, `generations_count` 1). Download the mp3 (needs `elevenlabsusercontent.com` reachable).
4. `python3 longform/longform.py longform/specs/LNN.json voice.mp3 work/LNN` → `work/LNN/final.mp4` (1920x1080, −14 LUFS) and `thumb.jpg`. A test without a voice: pass `-` instead of the mp3.
5. Look at frames, push to `videos/`, schedule in Metricool: YouTube only, `type: "video"` (not short), category EDUCATION, `isAiGeneratedContent` true.
