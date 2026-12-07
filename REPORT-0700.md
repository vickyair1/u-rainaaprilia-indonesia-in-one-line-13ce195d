# REPORT-0700 — u-rainaaprilia-indonesia-in-one-line-13ce195d (7 Dec 07:00 run)

Builder scope: local build + verification only. No GitHub mirror, no bundle,
no submit — parent does those.

## Bounty facts (kit RULES.txt + competition API, read 7 Dec ~07:13 WIB)
- Title "Indonesia in One Line", sponsor rainaaprilia, prize $2, deadline
  2026-12-07T16:00:00Z = 23:00 WIB 7 Dec 2026. Opened 2026-12-05T16:00:00Z.
- Gate: program writes `/output/entry.txt`, UTF-8 text of 1–280 characters,
  not only white space. Invalid = never judged, no prize.
- Paid places: **1st only, $2** (winner-take-all; prizeBands 1–1).
- Rounds: blind rounds on (3 rounds; next round 2026-12-07T00:00:00Z, final
  at the deadline). Final heat: top-500 dev-board cut (unrated passers also
  go on), 3 Swiss rounds + playoff among the top 3. Ranking: Bradley–Terry
  Judge win rate; exact ties go to playoff wins, then smaller text (fewer
  bytes), then earlier receipt — so a tight line is paid twice.
- Submissions at read time: 3,029. Board blind: no live rank/score visible.

## Judge criteria (deciding, in order — published travel-copy brief)
1. Plainly promotes Indonesia through beaches, mountains, food, culture or
   people; a line not on Indonesia loses to any line on Indonesia. (gate)
2. Shows ONE concrete thing a reader can see, taste, hear or stand in,
   rather than a stack of adjectives and slogans. (decider)
3. Leaves the reader wanting to book a ticket now: close, possible, worth
   the flight. (decider)
4. Says the most in few words; no filler that could be cut without loss.
5. Sounds like someone who has been there; fresh, not travel-advert copy.
Vividness = a picture the reader can see, taste or hear, not adjectives.
Length for its own sake does not count.

## Field study (3,029 subs; titles sampled from competition JSON)
Saturated angles in public titles: bare "Indonesia in One Line" (dozens),
Bromo dawn/sunrise (many), rendang-in-Padang / one spoon of rendang,
bare "17,000 islands" claims, klepon Yogyakarta, babi guling Ubud,
pink beach / black-sand Lombok, "come hungry", and adjective stacks
(turquoise waves + volcanic peaks + gamelan + strangers-like-family).
Strongest sampled rivals use one concrete scene plus a closeness detail
(e.g. a Komodo dragon ten steps ahead with a boat price/time; black-sand
sunrise with salt and grilled fish). Champion keeps that winning shape —
one scene + closeness — but owns a mechanism no sampled title uses: the
warung stool, the unasked sambal refill, the cook who knows your name.

## Tournament
48 candidates in `tournament.py`, scored 0–5 on crit 1–5, ranked pairwise
in brief order (crit 1 gate; crit 2+3 weighted as deciders; then crit 5,
crit 4, fewer bytes). All ≤280 chars, single line.

Strong anchor (best generic tourism line, not shipped), crit (5,2,4,3,1),
178 chars: "Indonesia is 17,000 islands of turquoise beaches, volcanic
sunrises, fiery rendang and the warmest smiles on Earth — paradise is
closer than you think, so book your flight today."

Top 5:
1. crit (5,5,5,5,5) 158 chars — CHAMPION (below)
2. crit (5,5,4,5,5) 130 chars — best seat is a plastic stool, bill under $2
3. crit (5,5,4,4,5) 116 chars — noodles on a stool, schoolkids wave from becak
4. crit (5,5,4,4,5) 118 chars — $1 banana fritters, volcano smokes politely
5. crit (5,5,4,4,5) 134 chars — $5 room, rooster alarm, grandmother, more rice

## Champion vs anchor
Champion wins at the first deciding criterion and keeps winning:
crit 2, 5>2 — one stand-in moment (stool, sizzling satay, refilled sambal)
against the anchor's four-item adjective stack, exactly what crit 2
penalises. Crit 3, 5>4 — "$2" plus "book the flight, lunch is waiting"
makes Indonesia feel priced, close and already expecting the reader; the
anchor only asserts closeness. Crit 5, 5>1 — plastic stool, sambal
refilled before you ask, cook knows your name: details only a visitor
carries home, against "warmest smiles / paradise" advert stock. Crit 4,
5>3 — 158 chars with no cuttable filler, and fewer bytes also wins exact
ties. The mechanism (hospitality shown as a refill and a remembered name,
never claimed as "friendly people") is fresh against the sampled field.

## Champion line
`Pull up a plastic stool in Indonesia: $2 satay sizzling, sambal refilled before you ask, the cook already knows your name — book the flight, lunch is waiting.`
Char count: 158 (160 bytes UTF-8; single line; no leading/trailing
whitespace). Gate 1–280 OK.

## Build + verification
- `main.py` (stdlib, deterministic) validates the gate, writes the champion
  to `/output/entry.txt`, prints it. Ran twice: exit 0 both, stdout
  identical, `/output/entry.txt` sha256
  `b2a10cd988ea15b560512c79cd49dcdbef3dcfb9925db5fb26af83c8521b2095` both runs.
- Files: main.py, README.md (3 make.fun badges — competition, rank, reward —
  linked, + bounty link), LICENSE (MIT), .makefun/owner.json, tournament.py,
  REPORT-0700.md, .gitignore (kit/ excluded). Official kit kept under kit/
  for parent bundle/check use (kit.tar.gz 8,782,056 bytes, extracted).
- Local entry commit: `7d1b250437dab4f54cabb6748dcb3b2f307d27ce`
  (this report is committed on top; final HEAD in builder's closing message).

## Gate verdict: PASS
Credible top-10 contender with rank-1 aim: champion beats the strong
anchor clearly on both deciders (crit 2 one-concrete-scene, crit 3
book-now closeness) and on freshness (crit 5), with a warung-hospitality
mechanism the saturated Bromo/rendang/17,000-islands/adjective-stack field
does not own. Honest caveats for parent: 3,029-entry blind field and only
1st place pays, so PASS means a genuine top-10-contending shot at the one
paid seat, not a lock. Parent mirrors, bundles, checks, submits — builder
did not submit. Suggested submit title: "Indonesia in One Line: lunch is
waiting". Deadline 23:00 WIB 7 Dec 2026; submit well before it (blind
final at the deadline; earlier receipt wins exact ties after bytes).
