---
title: "Gödel's incompleteness theorems"
---

F2 proved the incompleteness theorems with the diagonal lemma, a sentence that speaks about itself. This chapter proves them again from the halting problem. The halting set $K$ is c.e. and not decidable. A c.e. set is defined by a $\Sigma_1$ formula, and $\mathsf{Q}$ proves each true $\Sigma_1$ sentence. So a consistent theory with c.e. axioms that decided every sentence would decide $K$. @fig:ginc-opening sets the two routes side by side.

::: figure fig:ginc-opening {fig=f5-ginc-opening width=1.0}
Two routes to incompleteness. F2 goes through the $\beta$ function, representability and the diagonal lemma to a sentence that says "I am not provable". This chapter goes through the $\Sigma_1$ definition of c.e. sets and $\Sigma_1$-completeness to the inseparable sets of Chapter 8. Both end at Rosser's form of the first theorem.
:::

The same tools prove the representability theorem stated in F2, and they show that arithmetic and the integers have undecidable theories. With a theorem of Julia Robinson, which we state without proof, the same is true for the rationals. The tools also give Löb's theorem on provability and Tennenbaum's theorem that no nonstandard model of $\mathsf{PA}$ can be computed.

The Go package `examples/F5/arith` turns a register program into the $\Sigma_1$ formula of its graph, builds and checks a witness from a run, searches for witnesses of small $\Sigma_1$ sentences and runs Rosser's race.

## Goals

After this chapter you can:

- define $\Sigma_1$ formulas and prove that $\mathsf{Q}$ proves every true $\Sigma_1$ sentence;
- write the run of a register program as a $\Sigma_1$ formula, and prove that the c.e. sets are the $\Sigma_1$ sets;
- prove that every computable function is representable in $\mathsf{Q}$;
- derive the first incompleteness theorem in Rosser's form from recursively inseparable sets, and show that the truths of arithmetic are not c.e.;
- show that $\mathsf{Q}$ is essentially undecidable, and carry undecidability to other theories by interpretations;
- derive Löb's theorem and the second theorem from the derivability conditions;
- prove that no nonstandard model of $\mathsf{PA}$ has a computable addition.

## Prerequisites

From F2 you need bounded formulas (@def:pa-delta-zero, @prop:pa-delta-zero-absolute), $\mathsf{Q}$ and $\mathsf{PA}$ (@def:pa-robinson, @prop:pa-numerals), overspill (@thm:pa-overspill), Gödel's $\beta$ function (@def:inc-beta, @thm:inc-beta), representation in $\mathsf{Q}$ (@def:inc-representable), the diagonal lemma (@thm:inc-diagonal), the provability predicate (@def:inc-provability-predicate) and interpretations (@def:dfn-interpretation). From Chapter 6 you need $K$ (@def:halt-halting-set) and the universal program (@alg:halt-universal). From Chapter 8 you need c.e. sets (@def:cenum-ce), the complement theorem (@thm:cenum-complement), theories (@thm:cenum-theories, @prop:cenum-complete-decidable) and inseparable sets (@thm:cenum-inseparable).
