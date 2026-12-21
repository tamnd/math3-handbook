---
title: "Time: the bridge to P, NP and the theorem of Cook and Levin"
---

The first thirteen chapters asked whether a problem can be solved by a program. This chapter asks how many steps the program takes. Chapter 1 set speed aside, and @prop:halt-time-bound showed that the time of a halting run has no computable bound. Here we count steps, and the theory of computability turns into the theory of complexity.

::: figure fig:pnp-opening {fig=f5-pnp-opening width=1.0}
The bridge of this chapter. Each notion of computability on the left has a counterpart with a polynomial bound on the right. Decidable sets become the class P, c.e. sets become NP, the halting set $K$ becomes SAT, and many-one reductions become reductions in polynomial time.
:::

The answer depends on the machine, but only up to a polynomial, and this makes polynomial time a class that does not depend on the model. Decidable problems can still be far out of reach, and Presburger arithmetic is an example. The tableau of Church's theorem, cut to a polynomial size, proves the theorem of Cook and Levin. The diagonal method of Chapter 6 cannot, by itself, separate P from NP. The Go package is `examples/F5/time`.

## Goals

After this chapter you can:

- define the time of a Turing machine and of a register program, with unit cost and with logarithmic cost;
- prove that several tapes and register programs cost at most a polynomial in time;
- show that the bounded halting problem is decidable in polynomial time with a unary bound, and not with a binary one;
- describe NP as the polynomially bounded $\Sigma_1$ sets;
- write the run of a machine for $T$ steps as a CNF formula, and prove the theorem of Cook and Levin from it;
- explain why proofs that relativize to oracles cannot settle P against NP.

## Prerequisites

Turing machines with one tape, one-way tapes and several tapes (@def:turm-machine, @thm:turm-one-way, @def:turm-multitape, @thm:turm-multitape). The halting problem and its diagonal argument (@thm:halt-halting). Church's theorem by a tableau (@prop:rice-tableau-sentence) and many-one reductions (@def:rice-many-one). Oracle machines (@def:ahier-oracle). From F2: satisfiability and DPLL (@def:bool-sat, @alg:bool-dpll) and Presburger arithmetic (@thm:pa-presburger-complete). D12, Chapters 11 and 12, treat P and NP as algorithms; this chapter recalls what it needs.
