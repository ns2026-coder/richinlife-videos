"""Scene cuts from an ElevenLabs speech result: python3 cuts_from_words.py spec.json words.json
words.json = the "words" list (text/start/end) from creative_get_flow_run_status. Writes "cuts" into the spec."""
import json, re, sys
spec_p, words_p = sys.argv[1:3]
spec = json.load(open(spec_p)); words = [w for w in json.load(open(words_p)) if not w["text"].startswith("[") and not w["text"].endswith("]")]
norm = lambda t: re.sub(r"[^a-z0-9']", "", t.lower())
i, cuts = 0, []
for sc in spec["scenes"]:
    first = [norm(x) for x in sc["say"].split()[:2]]
    while i < len(words) and norm(words[i]["text"]) != first[0]:
        i += 1
    if i >= len(words):
        sys.exit(f"could not find scene start: {sc['say'][:30]}")
    cuts.append(0.0 if not cuts else round(max(words[i]["start"] - 0.12, cuts[-1] + 0.8), 2))
    i += len(sc["say"].split())
spec["cuts"] = cuts
json.dump(spec, open(spec_p, "w"), indent=1, ensure_ascii=False)
print(cuts)
