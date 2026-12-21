---
title: "Link: P and NP in D12"
---

## The classes of D12 {#sec:pnp-link-classes link=D12}

This section links the chapter to D12, Chapters 11 and 12, and the rest of the volume does not depend on it. D12 defines [[complexity-class-p|the class P]] with one-tape machines (@def:npc-class-p), as in @def:pnp-time-class. A [[np-verifier|verifier]] for $A$ is a machine $V$ with two inputs that runs in polynomial time, with a polynomial $p$, such that $x \in A$ exactly when $V(x, y) = 1$ for some $y$ with $|y| \le p(|x|)$ (@def:npc-verifier). [[complexity-class-np|The class NP]] is the class of the sets with a verifier (@def:npc-class-np). A [[polynomial-time-reduction|reduction in polynomial time]] is a many-one reduction computed in polynomial time (@def:npc-reduction), and [[np-complete|NP-complete]] sets are defined from it (@def:npc-complete).

A set is c.e. exactly when it is the set of $x$ for which some $y$ satisfies a decidable relation (form 4 of @thm:cenum-equivalent-forms). NP is the same with polynomial bounds on $y$ and on the time.

::: proposition prop:pnp-np-sigma-one (NP is bounded $\Sigma_1$)
For $A \subseteq \{ 0, 1 \}^*$ these are equivalent.

1. $A \in \mathrm{NP}$.
2. There are a one-tape machine $M$ and a polynomial $p$ such that $x \in A$ exactly when $M$ halts on $x \# y$ within $p(|x|)$ steps for some $y$ with $|y| = p(|x|)$.
:::

::: proof
(1 ⇒ 2) Let $V$ and $p_0$ be a verifier for $A$. Code a certificate $y$ as $y' = y\,1\,0^{k}$ of a fixed length $p(|x|) > p_0(|x|)$; $y$ is $y'$ without its last $1$ and the $0$s after it. $M$ on $x \# y'$ decodes $y$, runs $V$, halts if $V$ answers $1$, and runs forever if it answers $0$. This takes time polynomial in $|x|$, also on one tape by @thm:pnp-multitape, so a large enough polynomial $p$ bounds both $|y'|$ and the steps of $M$.

(2 ⇒ 1) $V(x, y)$ answers $0$ if $|y| \ne p(|x|)$. Otherwise it runs $M$ on $x \# y$ with a counter for $p(|x|)$ steps, and answers $1$ if $M$ has halted.
:::

So the table of @fig:pnp-opening continues. P corresponds to the decidable sets, NP to the c.e. sets, and [[complexity-class-conp|coNP]] to the co-c.e. sets. The [[cook-levin-theorem|theorem of Cook and Levin]] (@thm:ckl-cook-levin) corresponds to the completeness of $K$ (@exr:rice-k-complete), and Karp's reductions from SAT [@karp1972] to the reductions of Chapter 7. The analogy stops at one point: the diagonal proves that $K$ is not decidable, but [[p-versus-np|P versus NP]] is open.

Trying all $2^{p(n)}$ words $y$ decides a set in NP in time $2^{q(n)}$ for a polynomial $q$. The bound of Fischer and Rabin holds for machines that guess as well [@fischer1974], so Presburger arithmetic is not in NP. @fig:pnp-classes leaves out $\mathrm{BH}_2$, which is not in P, but whether it is in NP is open.

::: figure fig:pnp-classes {fig=f5-pnp-classes width=1.0}
P inside NP inside the decidable sets inside the c.e. sets, with sample sets. The palindromes and $\mathrm{BH}$ are in P. SAT is NP-complete. Presburger arithmetic is decidable and not in NP. $K$ is c.e. and not decidable, and its complement is not c.e.
:::
