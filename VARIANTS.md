# Candidate lines — One Line, No Mercy: Roast Your Codebase

All lengths are character counts (Python `len`, UTF-8 text, em dash = 1).
Gate: 1–180 characters, one line, one sentence, one specific flaw.

## Final (chosen)

- **V6 — 120 chars (reversal):**
  `My codebase didn't pay off its technical debt — it refinanced it into a single 3,000-line file called final_final_v2.py.`
  Chosen: reversal ("didn't pay off — refinanced") reframes one specific
  flaw — technical debt consolidated into a single giant file — as a
  financial decision; the exact number (3,000-line) plus the callback
  filename `final_final_v2.py` closes the line. Two beats, no filler,
  no second sentence.

## Runner-up

- **V4 — 110 chars:**
  `Our 3,000-line utils file has 47 TODOs and one comment — 'do not touch' — written by someone who left in 2022.`
  Strongest challenger: exact numbers (47 TODOs, one comment) and a
  sharp closing detail (the author left in 2022). Loses pairwise to V6:
  it names two details of the mess (TODOs *and* the comment) where V6
  names exactly one flaw; its turn is an ending detail, while V6's
  reversal reframes the whole setup; and its double em-dash
  parenthetical reads busier than V6's single clean turn.

## Alternates

- **V1 — 123 chars:**
  `My codebase has a TODO from 2023, a 3,000-line file called utils, and a test suite that only passes when nobody watches it.`
  Three flaws in one line — a list, not a roast with a turn. The
  "nobody watches it" tail is cute but the line never twists.
- **V2 — 124 chars (reversal):**
  `My codebase didn't replace the intern — it replaced the documentation, the tests, and anyone brave enough to touch utils.py.`
  Good reversal shape, but it lists three victims after the dash, so the
  punchline dilutes instead of landing on one image.
- **V3 — 119 chars:**
  `The README says 'just run npm install', but the lockfile is from 2021 and the only thing it installs anymore is regret.`
  Concrete setup (lockfile from 2021) and a decent closer ("regret"),
  but "regret" is an abstraction, not a consequence — the joke ends on
  a feeling rather than an image.
- **V5 — 115 chars:**
  `My side project has more console.logs than users, and the logs are the only ones still showing up every single day.`
  A real, funny observation (logs outnumber users), but one image with
  no turn — the second clause restates the first instead of reframing it.
- **V7 — 106 chars:**
  `Every deploy starts with a prayer, a rollback plan, and a Slack message that just says 'here we go again'.`
  Relatable and clean, but it roasts the deploy ritual, not the
  codebase itself — and "here we go again" is a shrug, not a punchline.
- **V8 — 124 chars:**
  `The config was copied from Stack Overflow in 2021, nobody knows what half of it does, and deleting one line takes down prod.`
  Specific and true, but three clauses of escalating dread with no
  twist — it reads as a complaint, not a joke.
- **V9 — 118 chars:**
  `My tests pass on my machine, fail in CI, and the fix is always the same: push again and hope the pipeline forgives me.`
  "Works on my machine" is the most familiar codebase joke there is —
  the reader sees the punchline coming from the first clause.
- **V10 — 109 chars:**
  `The repo has twelve branches named 'fix', none of them fixed anything, and main is just the least broken one.`
  Good double meaning on "fix" and a solid closer ("least broken one"),
  but the branch joke is about git hygiene, not the codebase's mess —
  weaker on criterion 1 than V6's single giant file.

## Rejected patterns

- Lists of three flaws (V1, V2, V8): no single turn, the judge's
  criterion 3 wants one named flaw.
- One-image lines with no turn (V5): rejected — the last few words
  must reframe the setup.
- Universal / familiar premises ("works on my machine", V9): the reader
  finishes the joke before the line does.
- Vague insults ("this codebase is trash"): rejected — no specific
  flaw, no joke, scores nothing.
