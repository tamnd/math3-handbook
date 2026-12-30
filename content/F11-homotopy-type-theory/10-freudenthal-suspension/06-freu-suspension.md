---
title: Homotopy groups of a suspension
---

A connected map gives bijections on homotopy groups up to its level, by @prop:hfib-connected-map. We apply this to $\sigma$. First we check that the groups of $\Omega \Sigma X$ are the groups of $\Sigma X$, moved up by one.

For a pointed type $Y$ and $k \ge 0$ we have $\Omega^k(\Omega Y) \equiv \Omega^{k+1}(Y)$ by @def:pths-loops. So $\pi_k(\Omega Y) \equiv \pi_{k+1}(Y)$ as pointed sets. For $k \ge 1$ the product on $\pi_{k+1}(Y)$ comes from $\lambda_k(Y)$, and the product on $\pi_k(\Omega Y)$ comes from $\lambda_{k-1}(\Omega Y)$, by part 2 of @prop:scir-groups. These paths are the same by a judgement, since $\lambda_k(Y) :\equiv \lambda_{k-1}(\Omega Y)$ in @lem:scir-loop-shift. So the two groups are the same group.

::: corollary cor:freu-suspension-groups (Homotopy groups of a suspension) {lean="none: Lean has no higher inductive types and no homotopy groups of types, so this statement has no counterpart there"}
Let $(X, x_0)$ be a pointed type in $\mathcal{U}_i$ that is $n$-connected, with $n \ge 0$. For $k \ge 0$ let
$$ \pi_k(\sigma) : \pi_k(X) \to \pi_k(\Omega \Sigma X) \equiv \pi_{k+1}(\Sigma X) $$
be the map of the pointed map $(\sigma, \sigma_0)$.

1. For $0 \le k \le 2n$ the map $\pi_k(\sigma)$ is a bijection, and for $1 \le k \le 2n$ it is an isomorphism of groups.
2. The homomorphism $\pi_{2n+1}(\sigma)$ is surjective.

The proof uses the univalence axioms for $\mathcal{U}_i$ and $\mathcal{U}_{i+1}$, and function extensionality.
:::

::: proof
By @thm:freu-freudenthal the pointed map $(\sigma, \sigma_0)$ is $2n$-connected. Apply @prop:hfib-connected-map with $2n \ge -1$ in place of its $n$. It gives part 1, and the surjection of part 2. The map $\pi_{2n+1}(\sigma)$ is a homomorphism by part 5 of @prop:scir-groups, and the groups are those of $\Sigma X$ by the remark before the corollary. The axioms are those of @thm:freu-freudenthal and of @prop:hfib-connected-map.
:::

Check the case $n = 0$. Then part 1 says only that $\pi_0(\sigma) : \lVert X \rVert_0 \to \pi_1(\Sigma X)$ is a bijection. Both sides are contractible: the first because $X$ is $0$-connected, the second because $\Sigma X$ is $1$-connected by part 1 of @cor:trnc-spheres and part 2 of @prop:scir-vanishing. Part 2 says that $\pi_1(X) \to \pi_2(\Sigma X)$ is surjective, as in @ex:freu-circle.

For $n = 1$ the corollary gives isomorphisms $\pi_1(X) \cong \pi_2(\Sigma X)$ and $\pi_2(X) \cong \pi_3(\Sigma X)$, and a surjection $\pi_3(X) \to \pi_4(\Sigma X)$. The first one is between trivial groups. For $X := S^2$ the surjection is $\pi_3(S^2) \to \pi_4(S^3)$, and @exr:freu-pi4-cyclic uses it.

::: check chk:freu-suspension

1. Why is $\pi_2(\Omega Y)$ the same group as $\pi_3(Y)$, and not only an isomorphic one?
2. For a $2$-connected $X$, list the $k$ for which $\pi_k(X) \to \pi_{k+1}(\Sigma X)$ is an isomorphism of groups.
3. What does the corollary say for $k = 0$ and $n = 3$?
:::
