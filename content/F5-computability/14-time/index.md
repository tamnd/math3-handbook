---
title: "Time: the bridge to P, NP and the theorem of Cook and Levin"
---

The first thirteen chapters asked whether a problem can be solved by a program. This chapter asks how many steps the program takes, and the theory of computability turns into the theory of complexity (@fig:pnp-opening).

::: figure fig:pnp-opening {fig=f5-pnp-opening width=1.0}
The bridge of this chapter. Each notion of computability has a polynomially bounded counterpart: decidable sets and P, c.e. sets and NP, the halting set $K$ and SAT, many-one reductions and reductions in polynomial time.
:::

The answer depends on the machine only up to a polynomial. Decidable problems can still be far out of reach. The tableau of Church's theorem, cut to a polynomial size, proves the theorem of Cook and Levin. The diagonal method cannot, by itself, separate P from NP. The Go package is `examples/F5/time`.

## Goals

After this chapter you can:

- define time, and prove that several tapes and register programs change it by at most a polynomial;
- show that bounded halting is in P with a unary bound and not with a binary one;
- describe NP as the polynomially bounded $\Sigma_1$ sets;
- write a run of $T$ steps as a CNF formula, and prove the theorem of Cook and Levin from it;
- explain why proofs that relativize cannot settle P against NP.

## Prerequisites

Turing machines with one-way and several tapes (@def:turm-machine, @thm:turm-one-way, @thm:turm-multitape), the halting problem (@thm:halt-halting), Church's tableau (@prop:rice-tableau-sentence) and oracle machines (@def:ahier-oracle). From F2: satisfiability and DPLL (@def:bool-sat, @alg:bool-dpll), and Presburger arithmetic (@thm:pa-presburger-complete).
