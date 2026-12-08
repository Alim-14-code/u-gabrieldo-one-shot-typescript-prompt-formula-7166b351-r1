#!/usr/bin/env python3
"""SHIP-FIRST: a one-shot TypeScript prompt formula generator.

Assembles a reusable prompt formula from named sections, substitutes the
project placeholders, and writes the finished formula to /output/entry.txt.
Gate: the emitted text must be UTF-8, 1-1000 characters, not only
whitespace; the program asserts the length before writing.
Pure stdlib only.
"""

import os

# --- Project parameters (the developer fills these in) ----------------------
PARAMS = {
    "APP_NAME": "MyApp",
    "FEATURE": "the requested feature",
    "DOMAIN_RULES": "the project's domain rules",
    "DATA_MODEL": "the project's data model",
    "LEGACY_FILES": "the listed legacy files",
}

# --- Formula sections -------------------------------------------------------
HEADER = (
    "SHIP-FIRST FORMULA - paste to your coding agent, fill the slots, "
    "then let it work."
)

ROLE = (
    "ROLE: You are a TypeScript engineer shipping {{APP_NAME}} in one "
    "pass. Build {{FEATURE}} for {{DOMAIN_RULES}} on {{DATA_MODEL}}."
)

RULES = (
    "RULES (non-negotiable): strict mode on; no `any`, no `as` casts, no "
    "@ts-ignore, no raw `unknown`. Every failure is a typed "
    "Result<T, AppError>; no throws across modules, no silent catch{}. "
    "Every public function gets a test - no test, no merge."
)

CHECKLIST = (
    "SHIP CHECKLIST - print it with real output before 'shipped': "
    "1) tsc --noEmit clean 2) eslint . zero errors 3) npm test all green "
    "4) one happy-path + one failure-path run shown. Paste logs verbatim; "
    "a claim without its log is a lie."
)

VARIANTS = (
    "VARIANTS: GREENFIELD - scaffold fresh, simplest stack that passes. "
    "BROWNFIELD - touch only {{LEGACY_FILES}}, keep all tests green, add "
    "an adapter, don't rewrite."
)

DONE = (
    "DONE = checklist printed + logs pasted + zero red. Nothing is "
    "shipped until the proof is."
)

SECTIONS = [HEADER, ROLE, RULES, CHECKLIST, VARIANTS, DONE]


def substitute(text, params):
    """Replace {{KEY}} placeholders with the project parameters."""
    for key, value in params.items():
        text = text.replace("{{" + key + "}}", value)
    return text


def build_formula(params=None):
    """Assemble the formula from its sections with placeholders filled."""
    params = params if params is not None else PARAMS
    filled = [substitute(section, params) for section in SECTIONS]
    return "\n\n".join(filled)


def main():
    formula = build_formula()
    assert formula.strip(), "formula must not be blank"
    assert 1 <= len(formula) <= 1000, (
        "formula must be 1-1000 chars, got %d" % len(formula)
    )
    assert "{{" not in formula, "unfilled placeholder left in formula"

    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(formula)

    print(formula)
    print()
    print("chars: %d" % len(formula))
    print("wrote: %s" % out_path)


if __name__ == "__main__":
    main()
