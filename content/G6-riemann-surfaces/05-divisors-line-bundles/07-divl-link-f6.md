---
title: "Link: divisors and sheaves"
---

F6 built sheaves, stalks and exact sequences. This section restates $L(D)$ in that language. The later chapters do not depend on it.

## The sheaf of a divisor {#sec:divl-link-sheaf link=F6}

Let $D$ be a divisor on the compact surface $X$. For an open set $U \subseteq X$ let $\mathcal{O}(D)(U)$ be the vector space of the meromorphic functions $f$ on $U$ with $\operatorname{ord}_p f \geq - D(p)$ for each $p \in U$, where the function that is $0$ near $p$ has the order $\infty$ there. The condition is local, so these spaces with the restriction maps form a sheaf (@def:shv-sheaf). By @thm:divl-bundle-divisor it is the sheaf of the holomorphic sections of the line bundle $O(D)$. For $D = 0$ it is the sheaf $\mathcal{O}$ of the holomorphic functions. Its sections over all of $X$ are $L(D)$.

If $D \leq E$, then $\mathcal{O}(D)$ is a subsheaf of $\mathcal{O}(E)$. For $E = D + p$ the map $c$ of the proof of @thm:divl-dimension-bound sends a function to its coefficient at $z^{-D(p) - 1}$. It gives an exact sequence of sheaves
$$ 0 \to \mathcal{O}(D) \to \mathcal{O}(D + p) \to S_p \to 0 , $$ {#eq:divl-sheaf-sequence}
where $S_p$ is the skyscraper sheaf with the group $\mathbb{C}$ at $p$ (@def:shv-skyscraper). It is exact at $S_p$, since near $p$ the function $z^{-D(p) - 1}$ has the coefficient $1$. On the sections over $X$ the last map need not be onto. On a torus with $D = 0$, $L([0]) = L(0)$, so no global function has the coefficient $1$. The same happens in @prop:shv-exponential: a continuous function without zeros on $\mathbb{C} \setminus \{ 0 \}$ has a continuous logarithm near each point, but not always a global one. The missing part is measured by a cohomology group. In Chapter 6 the space $H^1(D)$ plays this role, and it is built without sheaves.

The transition functions of a line bundle are sections over the sets $U_i \cap U_j$ of the sheaf $\mathcal{O}^*$ of the holomorphic functions without zeros, and @eq:divl-cocycle and @eq:divl-isomorphic say which families count as the same. In the language of sheaf cohomology, the line bundles up to isomorphism are the elements of the first cohomology group of $\mathcal{O}^*$.
