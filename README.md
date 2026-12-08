[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Alim-14-code/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351-r1/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/Alim-14-code/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351-r1/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

# SHIP-FIRST — One-Shot TypeScript Prompt Formula

A small pure-stdlib Python program that assembles the SHIP-FIRST prompt
formula — the text a developer pastes to an AI coding agent to ship a
clean, zero-bug TypeScript app in one pass — and writes it to
`/output/entry.txt`.

The formula names the agent's role, sets non-negotiable engineering
constraints (strict TypeScript, no escape hatches, typed `Result` error
handling, a test for every public function), and requires a printed SHIP
CHECKLIST with real `tsc`, eslint and test output before anything may be
called "shipped" — a claim without its log is a lie. It adapts across
projects through `{{...}}` placeholders and two short variants:
GREENFIELD and BROWNFIELD.

## Run

```sh
python3 main.py
```

It prints the formula, its character count (asserted to be 1–1000), and
writes `/output/entry.txt`.
