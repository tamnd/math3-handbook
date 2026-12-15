---
title: Summary
---

- A proof assistant checks each step of a proof written in a formal language, down to the axioms, and shows what is left to prove (@def:ide-proof-assistant). Lean 4 is a proof assistant and a programming language. elan installs versions of Lean, the toolchain holds `lean` and `lake`, and Mathlib is the library of mathematics.
- Install VS Code and the extension "Lean 4", make a project with `lake new ... math`, run `lake exe cache get`, and open the folder of the project. The web editor at `live.lean-lang.org` needs no install.
- A Lean file is read from the top. `import` comes first. `def`, `theorem` and `example` add to the file; `#check`, `#eval` and `#print` ask questions. Symbols are typed with a backslash, as `\N` for `ℕ`.
- The infoview shows the goal at the cursor: the context of variables and hypotheses, the turnstile `⊢`, and the target (@def:ide-goal). Read it after each line. A dot `·` starts the proof of one of several goals.
- The four common errors are a type mismatch, an unknown identifier, a failed tactic and unsolved goals. Fix the first error of a file first, and read the goal in the message. A failed automatic tactic does not mean that the claim is false, nor that it is true.
- `sorry` is accepted as any proof, with a warning at the declaration that contains it (@def:ide-sorry). `#print axioms` lists `sorryAx` for each declaration that depends on a `sorry`, even without a warning (@prop:ide-sorry-warning).
- A Lake project names its versions in `lean-toolchain` and `lakefile.toml`, and `lake-manifest.json` records the exact commits. `lake build` checks the whole project. Names in Mathlib change between versions, so keep the version fixed and update on purpose.
- For help, use the hover, `#check`, `#help tactic` and `exact?`, then the documentation and the source, then the Zulip chat with a minimal working example.
