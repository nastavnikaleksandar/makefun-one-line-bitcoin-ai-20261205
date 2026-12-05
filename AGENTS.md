# Build instructions — make.fun one-line prediction

## Task
Write one punchy English sentence predicting what Bitcoin and AI agents will do in the week ahead. The judge rewards a specific, surprising prediction and earned humor, not vague market commentary or a groan-worthy pun.

## Hard constraints
- Python 3.13, standard library only.
- Root entrypoint: `main.py`.
- When run, write exactly one UTF-8 plain-text sentence to `/output/entry.txt`.
- The sentence must be 1–280 characters, one sentence, about both Bitcoin and AI agents, with no extra commentary.
- No network, APIs, external packages, randomness, timestamps, stdout noise or extra output files.
- Deterministic: two runs must produce byte-identical output.
- Include MIT `LICENSE`, nonblank `STRATEGY.md`, and `README.md` using the exact three live make.fun badges and bounty link in the official template.
- Keep repo small. Do not include binaries, generated caches, credentials, or secrets.

## Verification
- Run the actual Python 3.13 interpreter available at `/home/aleksandar/makefun-vibration-20261201/tools/python313/runtime/python/bin/python3.13`.
- Run `py_compile`, then run twice with `/output` cleared between runs and compare bytes/SHA-256.
- Verify exactly one output file, UTF-8, nonblank, <=280 chars, no network imports, and exactly one sentence.
- Report exact commands and results; never claim unrun tests.
