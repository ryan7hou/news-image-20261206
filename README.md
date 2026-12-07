# World News in One Image — 6 December 2026

Entry for the make.fun bounty "Sum up 6 December's world news in
one image" ($100, 50 places, top prize $20; deadline 2026-12-08
08:00 CST). Same series and same verified method as the 4 Dec and
5 Dec entries.

## How it works

- `render.py` draws a 1024×1024 newspaper front page entirely in
  code (Pillow, local Noto fonts, no network) from the verified
  6 Dec news list in the file. Run it twice: output is byte-identical.
- `entry.png` is the finished front page, shipped in the repo.
- `main.py` is pure standard library: it only copies `entry.png`
  to the output location. The grading image has no Pillow, so the
  entry must not depend on it at run time.

## Contents (6 Dec 2026, verified)

- Lead: militants kill eight hostages at Barrick's Reko Diq mine,
  Pakistan; 1,000+ staff evacuated.
- US says friendly fire likely downed the F-16 near Hormuz.
- Houthi drone hits Riyadh's Faisaliah Tower.
- Israel says it killed the Hamas military chief in Gaza.
- Zaporizhzhia nuclear plant reconnected to the grid (IAEA).
- Verstappen wins the Abu Dhabi F1 finale; Antonelli 2026 champion.
- OpenAI and Anthropic accelerate post-quantum encryption migration.
- Also: Australia bushfire warning (40°C+), Papua toll 62,
  Australia under-16 social media ban hits 1.5m accounts.

Sources: Reuters, AP, BBC.

## To submit (only after Zhou says 做)

1. Create a public GitHub repo (browser — the Muse GitHub App
   returns 403 on repo creation, same as 4/5 Dec).
2. Push `main.py`, `README.md`, `LICENSE`, `entry.png`.
3. Submit on make.fun; the checker must pass, then grading.
   Result date to be confirmed at submission time.
