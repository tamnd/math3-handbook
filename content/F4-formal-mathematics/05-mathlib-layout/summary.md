---
title: Summary
---

- Mathlib is the single library of mathematics of Lean 4. At the pin it has 8712 files, 2.4 million lines and about 273 000 theorems. It began in 2017 for Lean 3, was ported to Lean 4 by July 2023, and grows by pull requests that CI checks, maintainers approve and a bot merges.
- The files sit in 33 top folders by subject. `Data` holds the basic types, `Basic` the objects that all areas use, and `Tactic` the programs. The name of a module is the path of its file.
- The import graph has an edge from each file to each file that it imports, and no cycle (@def:mlib-import-graph). The depth of a file is the length of the longest path from it (@prop:mlib-depth), computed by a search that visits each file once (@alg:mlib-count). At the pin the mean depth is 77.7.
- A narrow import starts faster than `import Mathlib` but must reach the names you use. A change to a low file makes thousands of files compile again.
- A namespace is a prefix of names (@def:mlib-namespace). `open` in its forms shortens names, and a `section` limits `open` and `variable`. Dot notation `e.f` stands for `C.f e`, where `C` is the head of the type of `e` (@def:mlib-dot-notation), so `h.le` is `le_of_lt h` (@prop:mlib-dot-notation).
- The naming conventions make a name from a statement (@def:mlib-naming-convention): the conclusion first, then `_of_` and the hypotheses. Theorems are in `snake_case`, types and propositions in `UpperCamelCase`, data in `lowerCamelCase`.
- The linters check docstrings, line length, unused arguments and the simp normal form. An old name stays for a time as a deprecated alias. Each fact is stated once, in its most general form, in the lowest file where it makes sense.
