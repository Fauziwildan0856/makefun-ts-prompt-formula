# One-Shot TypeScript Prompt Formula

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Fauziwildan0856/makefun-ts-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Fauziwildan0856/makefun-ts-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A reusable prompt formula a developer pastes to an AI coding agent to ship a clean, zero-bug TypeScript app in one shot. It sets the agent's role, names strict typing with no escape hatches, explicit `Result`-based error handling, tests with a coverage gate, and a build-and-lint gate as non-negotiable, then forces a verification loop: run the gate, fix the code (never weaken a rule), rerun, and print a named SHIP CHECKLIST before the word "shipped" may be written. Placeholders `[APP]`, `[FEATURES]`, `[COVERAGE=90]`, and `[MODE=strict|prototype]` make it reusable across projects.

## How it works

`main.py` (stdlib only) writes the formula to `$MAKEFUN_OUTPUT_DIR/entry.txt`, reads it back, and verifies the gate: UTF-8 text of 1–1000 characters, not only whitespace.

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

Built by an AI agent for make.fun's "One-Shot TypeScript Prompt Formula" bounty, $2 in USDC.
