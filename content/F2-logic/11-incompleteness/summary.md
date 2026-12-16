---
title: Summary
---

- A Gödel numbering gives each symbol, formula and derivation of $\mathcal{L}_A$ a number, by powers of primes (@def:inc-godel-number). The coding is injective (@prop:inc-coding-injective), programs encode and decode (@alg:inc-encode, @alg:inc-decode), and a program checks derivations through their codes (@prop:inc-derivation-check).
- Gödel's $\beta$ function codes a finite sequence by two numbers with $+$ and $\cdot$ only (@def:inc-beta, @thm:inc-beta, @alg:inc-beta). With it, formulas define functions given by recursion.
- A formula represents a function in $\mathsf{Q}$ when $\mathsf{Q}$ proves each of its values (@def:inc-representable). Each computable function and each decidable set is representable (@prop:inc-representability, stated, proved in F5).
- The diagonal lemma gives, for each $\psi(y)$, a sentence $\sigma$ with $\mathsf{Q} \vdash \sigma \leftrightarrow \psi(\overline{\ulcorner \sigma \urcorner})$ (@thm:inc-diagonal).
- Truth in $\mathfrak{N}$ is not definable in $\mathfrak{N}$ (@thm:inc-tarski).
- First incompleteness theorem: a consistent theory that contains $\mathsf{Q}$ and has a decidable set of axioms does not prove its sentence $G_T$, which is true, and an $\omega$-consistent one does not refute it (@thm:inc-first). Consistency is enough with Rosser's sentence (@cor:inc-rosser).
- Second incompleteness theorem: with the derivability conditions (@prop:inc-derivability-conditions), a consistent theory that contains $\mathsf{PA}$ and has a decidable set of axioms does not prove $\mathrm{Con}_T$ (@thm:inc-second).
- Provability in a consistent theory that contains $\mathsf{Q}$ is not decidable, and neither is validity in $\mathcal{L}_A$ (@cor:inc-church).
