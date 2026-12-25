---
title: Uses of partitions of unity
---

A partition of unity turns local constructions into global ones. This section gives four uses that the rest of the book needs: bump functions for closed sets, extensions of smooth functions, exhaustion functions, and closed sets as zero sets. At the end we look at which objects can be glued and which cannot.

## Bump functions for closed sets

::: proposition prop:pou-cutoff (Bump functions exist)
Let $M$ be a smooth manifold, $A \subseteq M$ closed and $U \supseteq A$ open. Then there is a bump function for $A$ supported in $U$. In particular, if $A$ and $B$ are disjoint closed sets, there is a smooth $\psi \colon M \to [0, 1]$ with $\psi = 1$ on $A$ and $\psi = 0$ on $B$.
:::

::: proof
The open sets $U$ and $M \setminus A$ cover $M$. Take a smooth partition of unity $(\psi_U, \psi_0)$ subordinate to this cover by @thm:pou-partition-exists, and let $\psi = \psi_U$. Then $\operatorname{supp} \psi \subseteq U$. On $A$ we have $\psi_0 = 0$, since $\operatorname{supp} \psi_0 \subseteq M \setminus A$, so $\psi = 1 - \psi_0 = 1$. For the second statement take $U = M \setminus B$.
:::

::: lean prop:pou-cutoff
:::

This is the smooth form of Urysohn's lemma of G1. In Mathlib it is `exists_contMDiffMap_zero_one_of_isClosed` (@exr:pou-lean).

## Extending smooth functions

A function on a closed set $A \subseteq M$ is smooth on $A$ when each point $p \in A$ has an open neighbourhood $W_p$ in $M$ and a smooth function on $W_p$ that agrees with $f$ on $A \cap W_p$. For a closed submanifold this is the same as smoothness of $f$ as a map of manifolds, by the slice charts of Chapter 3.

::: proposition prop:pou-extension (Extension of smooth functions) {lean="none: this library has smooth partitions of unity, but not this result"}
Let $A \subseteq M$ be closed, let $f \colon A \to \mathbb{R}^k$ be smooth on $A$, and let $U \supseteq A$ be open. Then there is a smooth $F \colon M \to \mathbb{R}^k$ with $F = f$ on $A$ and $\operatorname{supp} F \subseteq U$.
:::

::: proof
For each $p \in A$ choose $W_p$ and a smooth $\tilde{f}_p$ on $W_p$ that agrees with $f$ on $A \cap W_p$. We may replace $W_p$ by $W_p \cap U$. The sets $W_p$, $p \in A$, and $M \setminus A$ form an open cover of $M$. Take a smooth partition of unity $(\psi_p)_{p \in A}$, $\psi_0$ subordinate to it, and let
$$ F = \sum_{p \in A} \psi_p \tilde{f}_p , $$
where each term is $0$ outside $W_p$. Each term is smooth on $M$ by the gluing rule for supports, and the sum is locally finite, so $F$ is smooth. For $x \in A$, $\psi_0(x) = 0$ and $\tilde{f}_p(x) = f(x)$ whenever $\psi_p(x) \ne 0$, so $F(x) = \sum_p \psi_p(x) f(x) = f(x)$. The support of $F$ lies in the union of the supports of the $\psi_p$, which is closed by local finiteness and lies in $U$.
:::

The set $A$ must be closed. On $A = (0, \infty) \subseteq \mathbb{R}$, which is not closed, the smooth function $f(x) = 1/x$ has no continuous extension to $\mathbb{R}$.

## Exhaustion functions

::: definition def:pou-exhaustion (Exhaustion function)
A continuous function $f \colon M \to \mathbb{R}$ is an **exhaustion function** when each of its sublevel sets $f^{-1}\big( (-\infty, c] \big)$, $c \in \mathbb{R}$, is compact.
:::

::: lean def:pou-exhaustion
:::

On a compact manifold every continuous function is an exhaustion function. On $\mathbb{R}^n$, $f(\mathbf{x}) = \lVert \mathbf{x} \rVert^2$ is one, with the closed balls as sublevel sets. On the open interval $(0, 1)$, $f(x) = 1/x + 1/(1 - x)$ is one: it tends to $\infty$ at both ends. An exhaustion function is large far out in $M$. It measures how far a point is from a fixed compact set, with no distance on $M$.

An exhaustion function is a proper map in the sense of G1 (@def:tcpt-proper). A compact set $K \subseteq \mathbb{R}$ lies in some $(-\infty, c]$, so $f^{-1}(K)$ is a closed subset of the compact set $f^{-1}\big( (-\infty, c] \big)$, and it is compact. The converse needs a lower bound: a proper function that is bounded below is an exhaustion function. The function $x \mapsto x$ on $\mathbb{R}$ is proper but not an exhaustion function, since $(-\infty, 0]$ is not compact. The function $x \mapsto e^x$ is not proper, since the preimage of $[0, 1]$ is $(-\infty, 0]$.

::: proposition prop:pou-exhaustion (Exhaustion functions exist) {lean="none: this library has smooth partitions of unity, but not this result"}
Each smooth manifold $M$ has a smooth exhaustion function $f \colon M \to [1, \infty)$.
:::

::: proof
As in the proof of @lem:pou-compact-exhaustion, there are countably many open sets $V_1, V_2, \dots$ with compact closures that cover $M$. Take a smooth partition of unity $(\psi_j)$ subordinate to $(V_j)$, and let
$$ f = \sum_{j \ge 1} j \, \psi_j . $$
The sum is locally finite, so $f$ is smooth, and $f \ge \sum_j \psi_j = 1$. Let $c \in \mathbb{R}$, and take an integer $N \ge c$. If $p \notin \bar{V}_1 \cup \dots \cup \bar{V}_N$, then $\psi_j(p) = 0$ for $j \le N$, so $f(p) = \sum_{j > N} j \psi_j(p) \ge (N + 1) \sum_{j > N} \psi_j(p) = N + 1 > c$. So the sublevel set $f^{-1}\big( (-\infty, c] \big)$ lies in the compact set $\bar{V}_1 \cup \dots \cup \bar{V}_N$. It is closed, since $f$ is continuous, so it is compact.
:::

The sublevel sets $f^{-1}\big( (-\infty, j] \big)$ of a smooth exhaustion function form a compact exhaustion, and Sard's theorem of @sec:pou-sard will make their boundaries smooth for almost all levels. @sec:pou-whitney uses an exhaustion function to embed a manifold that is not compact as a closed subset of $\mathbb{R}^N$.

## Closed sets as zero sets

On $\mathbb{R}$ a closed set can be ragged, like the Cantor set. Still, each closed set is the zero set of a smooth function.

::: proposition prop:pou-zero-set (Closed sets are zero sets)
Let $A$ be a closed subset of a smooth manifold $M$. Then there is a smooth function $f \colon M \to [0, 1]$ with $f^{-1}(0) = A$.
:::

::: proof
First let $M = \mathbb{R}^n$, and $W = \mathbb{R}^n \setminus A$. The open set $W$ is a union of countably many open balls $B_j = B_{r_j}(\mathbf{a}_j)$, for instance the balls with rational centres and radii that lie in $W$. Let $b_j(\mathbf{x}) = g\big( r_j^2 - \lVert \mathbf{x} - \mathbf{a}_j \rVert^2 \big)$, with the flat function $g$ of @eq:pou-flat. It is smooth, positive on $B_j$ and $0$ outside $B_j$. Let $c_j$ be the largest absolute value of a partial derivative of $b_j$ of order at most $j$; it is finite, since these derivatives are continuous and vanish outside the compact ball $\bar{B}_j$. Let
$$ f = \sum_{j \ge 1} \frac{b_j}{2^j (1 + c_j)} . $$
For each multi-index $\alpha$, the series of the partial derivatives $\partial^\alpha$ of the terms is dominated by $\sum 2^{-j}$ from $j = \lvert \alpha \rvert$ on, so it converges uniformly. By @thm:uniform-limit-derivative, applied in one variable at a time, $f$ is smooth and its derivatives are the sums of the derivatives of the terms. The function $f$ is positive exactly on the union of the $B_j$, which is $W$. Also $f \le \sum 2^{-j} \le 1$.

Now let $M$ be a manifold. Take an open cover of $M$ by domains of charts $(U_i, \varphi_i)$ and a smooth partition of unity $(\psi_i)$ subordinate to it. The set $\varphi_i(U_i \setminus A)$ is open in $\mathbb{R}^n$, so the first step gives a smooth $f_i \colon \mathbb{R}^n \to [0, 1]$ that is positive exactly on it. Let $f = \sum_i \psi_i \, (f_i \circ \varphi_i)$, each term set to $0$ outside $U_i$. It is smooth with values in $[0, 1]$. If $p \in A$, each term vanishes at $p$. If $p \notin A$, some $\psi_i(p) > 0$, so $p \in U_i \setminus A$ and $f_i(\varphi_i(p)) > 0$. So $f(p) > 0$.
:::

::: lean prop:pou-zero-set
:::

So on a manifold the closed sets are exactly the zero sets of smooth functions. The zero sets of analytic functions are much more special: on $\mathbb{R}$ they are discrete or all of $\mathbb{R}$.

## Gluing

A partition of unity glues local objects whenever the objects can be added with weights in $[0, 1]$, and the property we want survives such sums. Chapter 7 uses this to build a Riemannian metric, an inner product on each tangent space that varies smoothly with the point. In a chart $(U_\alpha, \varphi_\alpha)$ we have the inner product of $\mathbb{R}^n$, carried to $T_pM$ by $d(\varphi_\alpha)_p$. Call it $\langle \cdot, \cdot \rangle_\alpha$. Then
$$ \langle v, w \rangle_p = \sum_\alpha \psi_\alpha(p) \, \langle v, w \rangle_{\alpha, p} $$
is again an inner product on $T_pM$: it is symmetric and bilinear, and $\langle v, v \rangle_p > 0$ for $v \ne 0$, since each term is at least $0$ and some term with $\psi_\alpha(p) > 0$ is positive. Convex combinations of inner products are inner products.

Not every property survives. A vector field with no zero exists in each chart of $S^2$, as a constant field. A sum of nonzero vectors with positive weights can be $0$, so gluing such fields can create zeros. G3 proved that every vector field on $S^2$ has a zero, so this failure cannot be repaired. Being nonzero is not a convex condition, and partitions of unity only glue convex conditions.

::: check chk:pou-uses
1. Find a bump function on $\mathbb{R}$ for $[-1, 1]$ supported in $(-2, 2)$, with the step $h$.
2. Is $f(x, y) = x^2 + y^4$ an exhaustion function on $\mathbb{R}^2$? Is $f(x, y) = x^2$?
3. Show that a smooth exhaustion function on a manifold that is not compact is not bounded above.
:::
