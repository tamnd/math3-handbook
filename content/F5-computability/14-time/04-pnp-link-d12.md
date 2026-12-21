---
title: "Link: P and NP in D12"
---

## The classes of D12 {#sec:pnp-link-classes link=D12}

This section links to D12, Chapters 11 and 12. P is [[complexity-class-p|the class P]] of D12 (@def:npc-class-p). A verifier of @def:pnp-np is a [[np-verifier|verifier]] of D12 (@def:npc-verifier) with the input $x \# y$, so NP is [[complexity-class-np|the class NP]] (@def:npc-class-np). $\le_p$ is the [[polynomial-time-reduction|reduction in polynomial time]] of @def:npc-reduction, and [[np-complete|NP-complete]] has the meaning of @def:npc-complete.

In the table of @fig:pnp-opening, P corresponds to the decidable sets, NP to the c.e. sets by @prop:pnp-np-sigma-one, and [[complexity-class-conp|coNP]] to the co-c.e. sets. The [[cook-levin-theorem|theorem of Cook and Levin]] (@thm:ckl-cook-levin) corresponds to the completeness of $K$ (@exr:rice-k-complete), and Karp's reductions from SAT [@karp1972] to the reductions of Chapter 7. But the diagonal proves that $K$ is not decidable, while [[p-versus-np|P versus NP]] is open.

The bound of Fischer and Rabin holds for machines that guess as well [@fischer1974], so Presburger arithmetic is not in NP (@fig:pnp-classes).

::: figure fig:pnp-classes {fig=f5-pnp-classes width=1.0}
P inside NP inside the decidable sets inside the c.e. sets. The palindromes and $\mathrm{BH}$ are in P. SAT is NP-complete. Presburger arithmetic is decidable and not in NP. $K$ is c.e. and not decidable, and its complement is not c.e.
:::
