---
title: "Link: P and NP in D12"
---

## The classes of D12 {#sec:pnp-link-classes link=D12}

This section links the chapter to D12, Chapters 11 and 12, and the rest of the volume does not depend on it. D12 defines [[complexity-class-p|the class P]] with one-tape machines (@def:npc-class-p), as in @def:pnp-time-class. A [[np-verifier|verifier]] for $A$ is a machine $V$ with two inputs that runs in polynomial time, together with a polynomial $p$, such that $x \in A$ exactly when $V(x, y) = 1$ for some $y$ with $|y| \le p(|x|)$ (@def:npc-verifier). [[complexity-class-np|The class NP]] is the class of the sets with a verifier (@def:npc-class-np). A [[polynomial-time-reduction|reduction in polynomial time]] is a many-one reduction (@def:rice-many-one) computed in polynomial time (@def:npc-reduction), and a set in NP to which every set in NP reduces is [[np-complete|NP-complete]] (@def:npc-complete).

A set is c.e. exactly when it is the set of $x$ for which some $y$ satisfies a decidable relation (form 4 of @thm:cenum-equivalent-forms). NP is the same with polynomial bounds on $y$ and on the time.

::: proposition prop:pnp-np-sigma-one (NP is bounded $\Sigma_1$)
For $A \subseteq \{ 0, 1 \}^*$ these are equivalent.

1. $A \in \mathrm{NP}$.
2. There are a one-tape Turing machine $M$ and a polynomial $p$ such that for every $x$: $x \in A$ exactly when $M$ halts on $x \# y$ within $p(|x|)$ steps for some $y$ with $|y| = p(|x|)$.
:::

::: proof
(1 ⇒ 2) Let $V$ and $p_0$ be a verifier for $A$. Code a certificate $y$ with $|y| \le p_0(|x|)$ as $y' = y\,1\,0^{k}$, of a fixed length $p(|x|) > p_0(|x|)$ chosen below. $y$ is $y'$ without its last $1$ and the $0$s after it. $M$ on $x \# y'$ decodes $y$, runs $V$ on $x$ and $y$, halts if $V$ answers $1$, and runs forever if it answers $0$. Decoding and running $V$ take time polynomial in $|x| + |y'|$, and by @thm:pnp-multitape a single tape keeps it polynomial. So a polynomial $p \ge p_0 + 1$ bounds both the length of $y'$ and the steps of $M$ when it halts. Then $M$ halts on $x \# y'$ within $p(|x|)$ steps exactly when $V(x, y) = 1$.

(2 ⇒ 1) $V$ on $x$ and $y$ answers $0$ if $|y| \ne p(|x|)$. Otherwise it writes $1^{p(|x|)}$ as a counter, runs $M$ on $x \# y$ for at most that many steps, and answers $1$ if $M$ has halted. This takes time polynomial in $|x|$, and certificates have length $p(|x|)$.
:::

In the same way, $x \in K$ when $P_x$ halts on $x$ within $t$ steps for some $t$, and $\mathrm{BH}$ is the decidable relation inside it. The table of @fig:pnp-opening continues. P corresponds to the decidable sets, NP to the c.e. sets, and [[complexity-class-conp|coNP]] to the sets with a c.e. complement. The [[cook-levin-theorem|theorem of Cook and Levin]] (@thm:ckl-cook-levin) corresponds to the completeness of $K$ among the c.e. sets (@exr:rice-k-complete). Karp reduced SAT to twenty-one combinatorial problems in 1972 [@karp1972], as Chapter 7 reduced $K$ to other problems. The analogy stops at one point. The diagonal argument proves that $K$ is not decidable, but whether P equals NP is the open problem [[p-versus-np|P versus NP]], and @sec:pnp-relativize shows why the diagonal does not settle it.

Every set in NP is decidable in time $2^{q(n)}$ for a polynomial $q$: try all $2^{p(n)}$ words $y$ of part 2, each for $p(n)$ steps. Fischer and Rabin's bound holds for machines that guess as well [@fischer1974], so Presburger arithmetic is decidable and not in NP. @fig:pnp-classes places the examples of the chapter. $\mathrm{BH}_2$ is left out: it is decidable and not in P, but whether it is in NP is open.

::: figure fig:pnp-classes {fig=f5-pnp-classes width=1.0}
The classes of this chapter as nested regions, P inside NP inside the decidable sets inside the c.e. sets, with sample sets. The palindromes and $\mathrm{BH}$ are in P. SAT is in NP and NP-complete. Presburger arithmetic is decidable and not in NP. $K$ is c.e. and not decidable, and its complement is not c.e.
:::
