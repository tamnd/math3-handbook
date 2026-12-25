---
title: Spheres
---

The excision theorem gives the homology of all spheres at once, by the suspension. With it, the results of Chapter 2 about the disc and the plane extend to all dimensions. There is no retraction of $D^n$ onto its boundary, each map of $D^n$ to itself has a fixed point, and $\mathbb{R}^m$ is not $\mathbb{R}^n$ for $m \ne n$.

## The suspension

Recall the cone $C X = (X \times I) / (X \times \{ 1 \})$ and the suspension $S X$ of Chapter 1 (@prop:htpy-cone-contractible, @prop:htpy-suspension-sphere). We view $X$ as the base $X \times \{ 0 \}$ of the cone.

::: proposition prop:exc-suspension (The suspension shifts homology) {lean="none: Mathlib has no suspension of a space"}
For each nonempty space $X$ and each $k$, $\tilde{H}_{k+1}(S X) \cong \tilde{H}_k(X)$.
:::

::: proof
The pair $(C X, X)$ is a good pair. Let $V$ be the image of $X \times [0, \frac{1}{2}]$, and deformation retract it onto $X$ by $((x, s), t) \mapsto (x, (1 - t) s)$. Collapsing $X \times \{ 1 \}$ and then $X \times \{ 0 \}$ in $X \times I$ is the same as collapsing both at once, since a composite of quotient maps is a quotient map. So $C X / X$ is homeomorphic to $S X$, with $[0, 1]$ in place of $[-1, 1]$. By @prop:exc-good-pair-quotient, $H_{k+1}(C X, X) \cong \tilde{H}_{k+1}(S X)$. The cone is contractible, so $\tilde{H}_n(C X) = 0$ for all $n$ (@cor:shom-contractible). The reduced sequence of the pair (@prop:exc-pair-sequence) then reads
$$ 0 \to H_{k+1}(C X, X) \xrightarrow{\partial} \tilde{H}_k(X) \to 0 , $$
so $\partial$ is an isomorphism.
:::

::: theorem thm:exc-spheres (The homology of spheres) {lean="none: the proof needs excision, which Mathlib does not have"}
For $n \ge 0$, $\tilde{H}_k(S^n) \cong \mathbb{Z}$ for $k = n$, and $\tilde{H}_k(S^n) = 0$ for $k \ne n$.
:::

::: proof
Induction on $n$. The sphere $S^0$ is two points, so $H_0(S^0) \cong \mathbb{Z}^2$ and the other groups are $0$ (@thm:shom-h0, @thm:shom-point). The reduced group $\tilde{H}_0(S^0)$ is the kernel of the augmentation $\mathbb{Z}^2 \to \mathbb{Z}$, which is $\mathbb{Z}$. For $n \ge 1$, $S^n \cong S(S^{n-1})$ by @prop:htpy-suspension-sphere, so $\tilde{H}_k(S^n) \cong \tilde{H}_{k-1}(S^{n-1})$ by @prop:exc-suspension.
:::

In unreduced terms, $H_0(S^n) \cong H_n(S^n) \cong \mathbb{Z}$ for $n \ge 1$, and the other groups are $0$. So $S^m$ and $S^n$ do not have the same homotopy type for $m \ne n$ (@thm:shom-homotopy-invariance). The sphere $S^n$ is the quotient $\Delta^n / \partial \Delta^n$. Let $\Delta^n \to S^n$ collapse $\partial \Delta^n$ to a point $s_0$ and be one to one on the rest. It is a relative cycle of $(S^n, s_0)$, and by @lem:exc-simplex-pair and @prop:exc-good-pair-quotient its class generates $H_n(S^n, s_0)$. For $n \ge 1$ this group is $H_n(S^n)$. Chapter 8 uses this generator to define the degree of a map $S^n \to S^n$.

## The fixed point theorem

::: corollary cor:exc-brouwer (Brouwer's fixed point theorem) {lean="none: the proof needs the homology of spheres, which this library has not stated yet"}
Let $n \ge 1$.

1. There is no retraction $r \colon D^n \to S^{n-1}$.
2. Each map $f \colon D^n \to D^n$ has a fixed point.
:::

::: proof
1. Let $i \colon S^{n-1} \to D^n$ be the inclusion, and suppose that $r i = \mathrm{id}$. Then the identity of $\tilde{H}_{n-1}(S^{n-1})$ is $r_* i_*$, which factors through $\tilde{H}_{n-1}(D^n) = 0$. But $\tilde{H}_{n-1}(S^{n-1}) \cong \mathbb{Z}$ by @thm:exc-spheres, so this is not possible.
2. Suppose $f(x) \ne x$ for all $x$. Let $r(x)$ be the point where the ray from $f(x)$ through $x$ leaves the disc. The formula for $r$ in the proof of @thm:fgrp-brouwer does not depend on the dimension. It shows that $r \colon D^n \to S^{n-1}$ is continuous and that $r(x) = x$ for $x \in S^{n-1}$. This contradicts part 1.
:::

For $n = 1$ part 2 is the intermediate value theorem, and for $n = 2$ it is @thm:fgrp-brouwer. The theorem holds for each space homeomorphic to $D^n$, such as a cube or a compact convex set with interior points.

## Invariance of dimension

N3, Chapter 6, shows that $\mathbb{R}$ and $\mathbb{R}^2$ are not homeomorphic, since $\mathbb{R}$ minus a point is not connected. It leaves $\mathbb{R}^2$ and $\mathbb{R}^3$ to algebraic topology. Homology finishes the argument: it sees the sphere $S^{n-1}$ that surrounds a point of $\mathbb{R}^n$.

::: corollary cor:exc-invariance-dimension (Invariance of dimension) {lean="none: the proof needs the homology of spheres, which this library has not stated yet"}
Let $U \subseteq \mathbb{R}^m$ and $V \subseteq \mathbb{R}^n$ be nonempty open sets. If $U$ and $V$ are homeomorphic, then $m = n$. In particular $\mathbb{R}^m$ and $\mathbb{R}^n$ are not homeomorphic for $m \ne n$.
:::

::: proof
If $m = 0$, then $U$ is a point, and a point is open in $\mathbb{R}^n$ only for $n = 0$. So let $m, n \ge 1$, and let $x \in U$. Excision of the closed set $\mathbb{R}^m \setminus U$, which lies in the open set $\mathbb{R}^m \setminus \{ x \}$, gives $H_k(U, U \setminus x) \cong H_k(\mathbb{R}^m, \mathbb{R}^m \setminus x)$. The space $\mathbb{R}^m$ is contractible, and $\mathbb{R}^m \setminus x$ has the homotopy type of $S^{m-1}$ (@prop:htpy-punctured-space). So the pair sequence in reduced homology gives
$$ H_k(U, U \setminus x) \cong \tilde{H}_{k-1}(S^{m-1}) , $$ {#eq:exc-local-euclidean}
which is $\mathbb{Z}$ for $k = m$ and $0$ otherwise, by @thm:exc-spheres. A homeomorphism $h \colon U \to V$ is a homeomorphism of pairs $(U, U \setminus x) \to (V, V \setminus h(x))$, so it induces isomorphisms on all $H_k$. The group is $\mathbb{Z}$ in degree $m$ for $U$ and in degree $n$ for $V$, so $m = n$.
:::

The group in @eq:exc-local-euclidean is a local invariant: it depends only on a neighbourhood of $x$. Section 7.6 names it and uses it for manifolds.

::: check chk:exc-spheres
1. Compute $H_k(S^1 \times \mathbb{R}^5)$ for all $k$.
2. Let $X$ be contractible. Compute $\tilde{H}_k(S X)$ for all $k$.
3. Does each map of the open disc $\{ x \in \mathbb{R}^2 : |x| < 1 \}$ to itself have a fixed point?
:::
