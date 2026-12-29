---
title: The spheres
---

Now take $X := S^n$. By @def:hits-spheres, $S^1$ is pointed at $\mathrm{base}$, and $S^{n+1} \equiv \Sigma S^n$ is pointed at $\mathrm{N}$ for $n \ge 1$. So for $n \ge 1$ the map $\sigma$ of $S^n$ goes to $\Omega(S^{n+1}, \mathrm{N})$ with no equivalence between. All spheres lie in $\mathcal{U}_0$.

::: theorem thm:freu-spheres (Suspension of spheres) {lean="none: Lean has no higher inductive types, and the search of 2026-12-29 found no homotopy group of a sphere above degree 1 in Mathlib"}
Let $n \ge 1$.

1. For $1 \le k \le 2n - 2$ the map $\pi_k(\sigma) : \pi_k(S^n) \to \pi_{k+1}(S^{n+1})$ is an isomorphism of groups. For $k = 2n - 1$ it is a surjective homomorphism.
2. There is an isomorphism of groups $\pi_n(S^n) \cong \mathbb{Z}$.

The proof uses the univalence axioms for $\mathcal{U}_0$ and $\mathcal{U}_1$, and function extensionality.
:::

::: proof
Part 1. By part 2 of @cor:trnc-spheres, $S^n$ is $(n - 1)$-connected, and $n - 1 \ge 0$. Apply @cor:freu-suspension-groups with $n - 1$ in place of $n$. It gives isomorphisms for $1 \le k \le 2(n - 1) = 2n - 2$ and a surjection for $k = 2n - 1$, with $\Sigma S^n \equiv S^{n+1}$.

Part 2, by induction on $n$. For $n = 1$ it is part 2 of @cor:scir-circle-groups. For $n = 2$ it is part 1 of @cor:hfib-sphere-groups. Let $n \ge 2$ with $\pi_n(S^n) \cong \mathbb{Z}$. Since $n \ge 2$ we have $1 \le n \le 2n - 2$, so part 1 with $k := n$ gives $\pi_n(S^n) \cong \pi_{n+1}(S^{n+1})$, and so $\pi_{n+1}(S^{n+1}) \cong \mathbb{Z}$.
:::

The step from $n = 1$ to $n = 2$ is the one place where part 1 does not suffice. There $2n - 2 = 0$, and part 1 gives only a surjection $\pi_1(S^1) \to \pi_2(S^2)$. The Hopf fibration of Chapter 9 fills this gap. From $n = 2$ on, each step is the theorem of Freudenthal with $k = n$, as in @fig:freu-diagonal.

::: figure fig:freu-diagonal {fig=f11-freu-diagonal width=0.7}
The steps along the diagonal from $\pi_1(S^1)$ to $\pi_n(S^n)$. The first step is a surjection by the theorem and an isomorphism by Chapter 9. Each later step is an isomorphism by part 1 of @thm:freu-spheres with $k = n$.
:::

::: example ex:freu-ranges (The ranges for small spheres)
For $2 \le n \le 6$, part 1 of @thm:freu-spheres gives the following ranges.

| $n$ | $S^n$ is connected to level | $\sigma$ is connected to level | isomorphisms for | surjection for |
| --- | --- | --- | --- | --- |
| $2$ | $1$ | $2$ | $1 \le k \le 2$ | $k = 3$ |
| $3$ | $2$ | $4$ | $1 \le k \le 4$ | $k = 5$ |
| $4$ | $3$ | $6$ | $1 \le k \le 6$ | $k = 7$ |
| $5$ | $4$ | $8$ | $1 \le k \le 8$ | $k = 9$ |
| $6$ | $5$ | $10$ | $1 \le k \le 10$ | $k = 11$ |

In @fig:freu-table the row $n = 2$ ends the range at $k = 2$. At $k = 3$ the theorem gives the surjection $\pi_3(S^2) \to \pi_4(S^3)$, and the cited table shows $\mathbb{Z}$ and $\mathbb{Z}/2$ there. So in this case the surjection is not an isomorphism. @exr:freu-not-injective proves this for types, with $\pi_4(S^3) \cong \mathbb{Z}/2$ as a given fact.
:::

::: example ex:freu-pi3 (Two routes to the third group of the 3-sphere)
First route: part 1 of @thm:freu-spheres with $n = k = 2$ gives $\pi_2(S^2) \cong \pi_3(S^3)$, and $\pi_2(S^2) \cong \mathbb{Z}$ by @cor:hfib-sphere-groups. This is the induction step in the proof of part 2. Second route: go along the diagonal from $\pi_1(S^1)$. The map $\pi_1(\sigma) : \pi_1(S^1) \to \pi_2(S^2)$ is an isomorphism by @ex:freu-circle, which also uses Chapter 9, and $\pi_2(\sigma) : \pi_2(S^2) \to \pi_3(S^3)$ is one by part 1. The second route gives more: the composite sends the class $\lvert \mathrm{loop} \rvert_0$, which generates $\pi_1(S^1)$, to a generator of $\pi_3(S^3)$.
:::

::: corollary cor:freu-dimension (Spheres of different dimension) {lean="none: Lean has no higher inductive types, and univalence is false in Lean, so spheres as types have no counterpart there"}

1. There is an isomorphism of groups $\pi_3(S^2) \cong \mathbb{Z}$.
2. For $n \ge 0$ the sphere $S^n$ is not $n$-connected.
3. If $S^m \simeq S^n$, then $m = n$.

The proof uses the univalence axioms for $\mathcal{U}_0$ and $\mathcal{U}_1$, and function extensionality.
:::

::: proof
Part 1. Part 2 of @cor:hfib-sphere-groups gives $\pi_3(S^2) \cong \pi_3(S^3)$, and part 2 of @thm:freu-spheres gives $\pi_3(S^3) \cong \mathbb{Z}$.

Part 2. For $n = 0$, $\lVert \mathbf{2} \rVert_0 \simeq \mathbf{2}$ by @cor:trnc-of-ntype, and $\mathbf{2}$ is not contractible since $0_{\mathbf{2}} \ne 1_{\mathbf{2}}$. For $n \ge 1$, if $S^n$ were $n$-connected, then $\pi_n(S^n)$ would be trivial by part 2 of @prop:scir-vanishing. But it is isomorphic to $\mathbb{Z}$, which has two different elements.

Part 3. Let $e : S^m \simeq S^n$. Equality of natural numbers is decidable, so it suffices to derive a contradiction from $m \ne n$. With $e^{-1}$ in place of $e$ if needed, we may assume $m < n$, so $n \ge 1$. Then $S^n$ is $0$-connected by part 2 of @cor:trnc-spheres and @lem:trnc-connected-lower. If $m = 0$, then $\lVert e \rVert_0$ is an equivalence from $\lVert \mathbf{2} \rVert_0 \simeq \mathbf{2}$ to a contractible type, by part 3 of @lem:trnc-functor, which is false. Let $m \ge 1$. The equivalence $e$ need not send the base point $s_m$ of $S^m$ to the base point $s_n$ of $S^n$. But $\lvert e(s_m) \rvert_0 = \lvert s_n \rvert_0$ in the contractible type $\lVert S^n \rVert_0$, so merely there is $w : e(s_m) = s_n$, by @thm:trnc-paths. The goal, the empty type $\mathbf{0}$, is a proposition, so we may use such a $w$. Then $(e, w)$ is a pointed map that is an equivalence, and $\pi_m(e, w) : \pi_m(S^m) \to \pi_m(S^n)$ is a bijection by @prop:hfib-connected-map, since an equivalence is $m$-connected. The source is isomorphic to $\mathbb{Z}$ by @thm:freu-spheres. The target is trivial by part 2 of @prop:scir-vanishing, since $S^n$ is $(n - 1)$-connected and $m \le n - 1$. This is false.
:::

So the spheres are different types, one for each dimension, and the dimension of a sphere is an invariant of the type up to equivalence. Part 2 completes the remark after @cor:trnc-spheres: for $n \ge 2$ it needed a homotopy group.

::: check chk:freu-spheres

1. Why does part 2 of @thm:freu-spheres need $n \ge 2$ in the induction step?
2. Up to which $k$ is $\pi_k(S^4) \to \pi_{k+1}(S^5)$ an isomorphism?
3. In part 3 of @cor:freu-dimension, why may we assume that $e$ keeps the base point?
:::
