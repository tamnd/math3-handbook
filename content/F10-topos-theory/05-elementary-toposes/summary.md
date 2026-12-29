---
title: Summary
---

- An elementary topos is a category with finite limits and a power object for each object (@def:etop-topos). Then $\Omega = P1$ is a subobject classifier (@prop:etop-p1), and each mono is an equalizer (@prop:etop-balanced). Sets below a strong limit cardinal, finite presheaves, finite $G$-sets and Grothendieck toposes are examples (@prop:etop-examples, @thm:etop-grothendieck).
- A topos is cartesian closed, with $B^A$ cut out of $P(A \times B)$ by the singleton map (@thm:etop-ccc).
- The power object functor $P \colon \mathcal{E}^{\mathrm{op}} \to \mathcal{E}$ is monadic (@thm:etop-pare), by Beck-Chevalley for monos and monadicity with reflexive pairs. So a topos has finite colimits (@cor:etop-finite-colimits).
- Each slice is a topos, and $f^*$ has adjoints $\Sigma_f \dashv f^* \dashv \Pi_f$ (@thm:etop-slice, @thm:etop-pullback-functor).
- Each map is an epi followed by a mono (@thm:etop-image), and each topos is a pretopos (@prop:etop-exactness).
- $\Omega$ is an internal Heyting algebra (@prop:etop-internal-heyting). A topos is Boolean exactly when $1 + 1 \cong \Omega$ by $[\top, \bot]$ (@thm:etop-boolean-forms).
- A natural numbers object gives recursion with parameters (@prop:etop-recursion). Grothendieck toposes have one, $\mathsf{FinSet}$ has none (@prop:etop-nno-grothendieck).
- ETCS asks for a nondegenerate topos in which $1$ generates, with natural numbers and choice (@def:etop-etcs). A well-pointed topos is Boolean (@prop:etop-well-pointed), and $f^*$ is logical (@prop:etop-logical-pullback).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\chi_A$ | the classifying map of a subobject $A$ | @sec:etop-axioms |
| $\{\}_B$ | the singleton map $B \to PB$ | @sec:etop-exponentials |
| $\exists_m$ | the direct image along a mono $m$, as a map of power objects | @sec:etop-colimits |
| $\Sigma_f$ | composition with $f$, left adjoint of $f^*$ | @sec:etop-slices |
| $\Pi_f$ | the right adjoint of $f^*$ | @sec:etop-slices |
| $\leq_N$ | the order on a natural numbers object | @sec:etop-numbers |
