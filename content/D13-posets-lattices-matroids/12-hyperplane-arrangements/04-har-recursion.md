---
title: Whitney's sum and the recursion
---

The Möbius function in @def:har-characteristic is hard to compute directly. This section writes $\chi(\mathcal{A}, t)$ as a sum over subsets of $\mathcal{A}$, and from this sum it gets a recursion that removes one hyperplane at a time.

## Whitney's sum

::: proposition prop:har-whitney (Whitney's sum) {lean="none: Mathlib has `IncidenceAlgebra.mu` and `Finset.powerset` but no arrangements; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Let $\mathcal{A}$ be an arrangement in $\mathbb{K}^n$. Then
$$ \chi(\mathcal{A}, t) = \sum_{\mathcal{B} \subseteq \mathcal{A}, \ \mathcal{B} \text{ central}} (-1)^{\lvert \mathcal{B} \rvert} \, t^{\dim \bigcap \mathcal{B}} = \sum_{\mathcal{B} \subseteq \mathcal{A}, \ \mathcal{B} \text{ central}} (-1)^{\lvert \mathcal{B} \rvert} \, t^{n - \operatorname{rank} \mathcal{B}} . $$ {#eq:har-whitney}
:::

::: proof
The two sums agree term by term by @eq:har-dim. For $x \in L(\mathcal{A})$ put
$$ f(x) = \sum_{\mathcal{B} \subseteq \mathcal{A}, \ \bigcap \mathcal{B} = x} (-1)^{\lvert \mathcal{B} \rvert} . $$
Each central $\mathcal{B}$ has $\bigcap \mathcal{B} \in L(\mathcal{A})$, so the first sum of @eq:har-whitney is $\sum_{x} f(x) \, t^{\dim x}$. We show $f(x) = \mu(x)$.

Fix $x \in L(\mathcal{A})$. A set $\mathcal{B}$ has $\bigcap \mathcal{B} \le x$, that is $x \subseteq \bigcap \mathcal{B}$, exactly when $\mathcal{B} \subseteq \mathcal{A}_x$. So
$$ \sum_{y \le x} f(y) = \sum_{\mathcal{B} \subseteq \mathcal{A}_x} (-1)^{\lvert \mathcal{B} \rvert} = (1 - 1)^{\lvert \mathcal{A}_x \rvert} . $$
This is $1$ if $\mathcal{A}_x = \emptyset$ and $0$ otherwise. No hyperplane contains $\mathbb{K}^n$, so $\mathcal{A}_{\hat{0}} = \emptyset$. If $x \neq \hat{0}$, then $x = \bigcap \mathcal{B}$ with $\mathcal{B} \neq \emptyset$, and $\mathcal{B} \subseteq \mathcal{A}_x$. Hence $f(\hat{0}) = 1$ and $f(x) = -\sum_{y < x} f(y)$ for $x > \hat{0}$. This is the recursion @eq:mob-recursion for $\mu(\hat{0}, x)$, so $f(x) = \mu(x)$ by induction on the size of $[\hat{0}, x]$.
:::

::: example ex:har-general-lines (Lines in general position)
Let $\mathcal{A}$ be $m$ lines in general position in $\mathbb{K}^2$. The central sets are the sets with at most two lines, and a set $\mathcal{B}$ with $\lvert \mathcal{B} \rvert \le 2$ has the rank $\lvert \mathcal{B} \rvert$. By @eq:har-whitney,
$$ \chi(\mathcal{A}, t) = t^2 - m t + \binom{m}{2} . $$
For $m = 3$ this is $t^2 - 3t + 3$, as in case 1 of @sec:har-opening.
:::

## Deletion and restriction

Let $\mathcal{A}$ be an arrangement in $\mathbb{K}^n$ with $n \ge 1$, and let $H \in \mathcal{A}$. The *deletion* is $\mathcal{A}' = \mathcal{A} \setminus \{H\}$, an arrangement in $\mathbb{K}^n$. To make the hyperplanes inside $H$ into an arrangement in $\mathbb{K}^{n-1}$, choose $p \in H$ and a basis $w_1, \dots, w_{n-1}$ of the null space $D$ of $a_H$, and put $\psi(y) = p + y_1 w_1 + \dots + y_{n-1} w_{n-1}$. By @thm:solution-structure, $\psi$ is a bijection from $\mathbb{K}^{n-1}$ onto $H$. Since $y \mapsto \sum y_i w_i$ is a linear bijection onto $D$, the map $\psi$ sends the affine subspaces of $\mathbb{K}^{n-1}$ onto the affine subspaces of $\mathbb{K}^n$ inside $H$ and keeps dimensions.

Let $K \in \mathcal{A}'$ with $K \cap H \neq \emptyset$. Then
$$ \psi^{-1}(K \cap H) = \{ y \in \mathbb{K}^{n-1} : c_K \cdot y = b_K - a_K \cdot p \}, \qquad c_K = (a_K \cdot w_1, \dots, a_K \cdot w_{n-1}) . $$
By @lem:har-same-hyperplane, $K \cap H$ has the dimension $n - 2$, so $c_K \neq 0$, and $\psi^{-1}(K \cap H)$ is a hyperplane of $\mathbb{K}^{n-1}$.

::: definition def:har-deletion-restriction (Deletion and restriction) {lean="none: Mathlib has `AffineSubspace` but no arrangements; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
The **deletion and restriction** of $\mathcal{A}$ at $H \in \mathcal{A}$ are the arrangement $\mathcal{A}' = \mathcal{A} \setminus \{H\}$ in $\mathbb{K}^n$ and the arrangement in $\mathbb{K}^{n-1}$
$$ \mathcal{A}'' = \{ \psi^{-1}(K \cap H) : K \in \mathcal{A}', \ K \cap H \neq \emptyset \} . $$
The triple $(\mathcal{A}, \mathcal{A}', \mathcal{A}'')$ is the *triple* of $\mathcal{A}$ at $H$.
:::

The restriction $\mathcal{A}''$ is a set. Hyperplanes $K$ parallel to $H$ give nothing, and different hyperplanes $K$ can give the same element of $\mathcal{A}''$. Another choice of $p$ and of the basis changes $\psi$ by an affine bijection of $\mathbb{K}^{n-1}$. This replaces $L(\mathcal{A}'')$ by an isomorphic poset with the same dimensions, so $\chi(\mathcal{A}'', t)$ does not change. For a central arrangement, $L(\mathcal{A}')$ and $L(\mathcal{A}'')$ are isomorphic to the lattices of flats of the deletion and of the contraction of $H$ in the matroid of the normal vectors, which Chapter 10 defines.

::: theorem thm:har-recursion (Deletion and restriction) {lean="none: Mathlib has `Finset.sum_powerset_insert` but no arrangements; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Let $\mathcal{A}$ be an arrangement in $\mathbb{K}^n$ with $n \ge 1$, and let $H \in \mathcal{A}$. Then
$$ \chi(\mathcal{A}, t) = \chi(\mathcal{A}', t) - \chi(\mathcal{A}'', t) . $$ {#eq:har-recursion}
:::

::: proof
Split the sum @eq:har-whitney for $\mathcal{A}$ by whether $H \in \mathcal{B}$. The central sets $\mathcal{B}$ with $H \notin \mathcal{B}$ are the central subsets of $\mathcal{A}'$, and they give $\chi(\mathcal{A}', t)$.

Now let $\mathcal{B} = \{H\} \cup \mathcal{B}_0$ with $\mathcal{B}_0 \subseteq \mathcal{A}'$. Then $\bigcap \mathcal{B} = \bigcap_{K \in \mathcal{B}_0} (K \cap H)$, with the value $H$ for $\mathcal{B}_0 = \emptyset$. Let $\mathcal{A}'_H$ be the set of the $K \in \mathcal{A}'$ with $K \cap H \neq \emptyset$, and let $\pi(K) = \psi^{-1}(K \cap H)$ for $K \in \mathcal{A}'_H$. Then $\mathcal{B}$ is central exactly when $\mathcal{B}_0 \subseteq \mathcal{A}'_H$ and $\pi(\mathcal{B}_0) = \{ \pi(K) : K \in \mathcal{B}_0 \}$ is central in $\mathcal{A}''$. In that case $\psi^{-1}(\bigcap \mathcal{B}) = \bigcap \pi(\mathcal{B}_0)$, and both have the same dimension. So these sets $\mathcal{B}$ give
$$ \sum_{\mathcal{C} \subseteq \mathcal{A}'', \ \mathcal{C} \text{ central}} \Bigl( \sum_{\mathcal{B}_0 \subseteq \mathcal{A}'_H, \ \pi(\mathcal{B}_0) = \mathcal{C}} (-1)^{1 + \lvert \mathcal{B}_0 \rvert} \Bigr) \, t^{\dim \bigcap \mathcal{C}} . $$
Fix $\mathcal{C}$. A set $\mathcal{B}_0$ with $\pi(\mathcal{B}_0) = \mathcal{C}$ is a union of nonempty sets $S_c \subseteq \pi^{-1}(c)$, one for each $c \in \mathcal{C}$, and each such union occurs once. A nonempty set $T$ has $\sum_{\emptyset \neq S \subseteq T} (-1)^{\lvert S \rvert} = (1 - 1)^{\lvert T \rvert} - 1 = -1$. So the inner sum is
$$ -\prod_{c \in \mathcal{C}} \Bigl( \sum_{\emptyset \neq S \subseteq \pi^{-1}(c)} (-1)^{\lvert S \rvert} \Bigr) = -(-1)^{\lvert \mathcal{C} \rvert} . $$
By @eq:har-whitney for $\mathcal{A}''$ in $\mathbb{K}^{n-1}$, the sets $\mathcal{B}$ that contain $H$ give $-\chi(\mathcal{A}'', t)$.
:::

The smallest test is $\mathcal{A} = \{H\}$. Then $\mathcal{A}'$ and $\mathcal{A}''$ are empty, and @eq:har-recursion gives $\chi(\mathcal{A}, t) = t^n - t^{n-1}$. This agrees with $L(\mathcal{A}) = \{\mathbb{K}^n, H\}$ and $\mu(H) = -1$.

In case 1 of @sec:har-opening, take $H = c$ as in @fig:har-triple. Then $\chi(\mathcal{A}', t) = (t - 1)^2$ by @eq:har-whitney, and $\chi(\mathcal{A}'', t) = t - 2$, so $\chi(\mathcal{A}, t) = t^2 - 3t + 3$. In case 2 the lines $a$ and $b$ meet $c$ in the same point, so $\mathcal{A}''$ has one point, and $\chi = (t - 1)^2 - (t - 1) = t^2 - 3t + 2$. In case 3 take $H = a$. The parallel line $b$ gives nothing, $\mathcal{A}''$ is the point $a \cap c$, and again $\chi = (t - 1)^2 - (t - 1)$.

::: figure fig:har-triple {fig=d13-har-triple width=0.95}
The triple at the line $c$ for three lines $a$, $b$, $c$ of $\mathbb{R}^2$ in general position. Left: $\mathcal{A}$. Middle: the deletion $\mathcal{A}' = \{a, b\}$. Right: the restriction $\mathcal{A}''$, the two points $a \cap c$ and $b \cap c$ on the line $c$.
:::

## The cone

An arrangement in $\mathbb{K}^n$ is a slice of a central arrangement in $\mathbb{K}^{n+1}$. Write the points of $\mathbb{K}^{n+1}$ as $(x, x_{n+1})$ with $x \in \mathbb{K}^n$.

::: definition def:har-cone (Cone) {lean="none: Mathlib has `Submodule.span` but no arrangements; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
Let $\mathcal{A}$ be an arrangement in $\mathbb{K}^n$. Its *cone* $c\mathcal{A}$ is the arrangement in $\mathbb{K}^{n+1}$ of the hyperplanes $cH = \{ a_H \cdot x - b_H x_{n+1} = 0 \}$ for $H \in \mathcal{A}$, together with $H_0 = \{ x_{n+1} = 0 \}$.
:::

By @lem:har-same-hyperplane, $cH$ determines $(a_H, b_H)$ up to a factor, so $H \mapsto cH$ is injective. Also $cH \neq H_0$, since $a_H \neq 0$. So $c\mathcal{A}$ has $\lvert \mathcal{A} \rvert + 1$ hyperplanes. It is central, since $0$ lies on each of them, and $H = \{ x : (x, 1) \in cH \}$.

::: proposition prop:har-cone (The factor of the cone) {lean="none: Mathlib has `Polynomial` but no arrangements; planned for Math3/D13/Ch12Arrangements.lean, which is not written yet"}
For each arrangement $\mathcal{A}$ in $\mathbb{K}^n$,
$$ \chi(c\mathcal{A}, t) = (t - 1) \, \chi(\mathcal{A}, t) . $$ {#eq:har-cone}
:::

::: proof
Each subset of $c\mathcal{A}$ is central. For $\mathcal{B} \subseteq \mathcal{A}$ let $c\mathcal{B} = \{ cH : H \in \mathcal{B} \}$. The subsets of $c\mathcal{A}$ are the sets $c\mathcal{B}$ and $c\mathcal{B} \cup \{H_0\}$, so by @eq:har-whitney
$$ \chi(c\mathcal{A}, t) = \sum_{\mathcal{B} \subseteq \mathcal{A}} (-1)^{\lvert \mathcal{B} \rvert} \bigl( t^{d_1(\mathcal{B})} - t^{d_2(\mathcal{B})} \bigr) , $$
with $d_1(\mathcal{B}) = \dim \bigcap c\mathcal{B}$ and $d_2(\mathcal{B}) = \dim (\bigcap c\mathcal{B} \cap H_0)$. The set $\bigcap c\mathcal{B}$ is the null space of $[A_{\mathcal{B}} \mid -b_{\mathcal{B}}]$, and $\bigcap c\mathcal{B} \cap H_0$ is the set of the points $(x, 0)$ with $A_{\mathcal{B}} x = 0$. By @thm:rank-nullity,
$$ d_1(\mathcal{B}) = n + 1 - \operatorname{rank} [A_{\mathcal{B}} \mid b_{\mathcal{B}}] , \qquad d_2(\mathcal{B}) = n - \operatorname{rank} A_{\mathcal{B}} . $$
The column space of $[A_{\mathcal{B}} \mid b_{\mathcal{B}}]$ is the column space of $A_{\mathcal{B}}$ plus the span of $b_{\mathcal{B}}$. So by @thm:row-rank-column-rank its rank is $\operatorname{rank} A_{\mathcal{B}}$ or $\operatorname{rank} A_{\mathcal{B}} + 1$. By @cor:consistency the first case holds exactly when $\mathcal{B}$ is central.

If $\mathcal{B}$ is central, put $d = \dim \bigcap \mathcal{B} = n - \operatorname{rank} A_{\mathcal{B}}$. Then $d_1 = d + 1$ and $d_2 = d$, and the term is $(-1)^{\lvert \mathcal{B} \rvert} (t - 1) \, t^{d}$. If $\mathcal{B}$ is not central, then $d_1 = d_2$, and the term is $0$. So the sum is $(t - 1)$ times the sum @eq:har-whitney for $\mathcal{A}$.
:::

@fig:har-cone shows the cone over the two points $-1$ and $1$ of $\mathbb{R}$. The points give $\chi = t - 2$, and the cone has three lines through $0$, with $\chi = t^2 - 3t + 2 = (t - 1)(t - 2)$.

::: figure fig:har-cone {fig=d13-har-cone width=0.6}
The cone over the arrangement of the points $-1$ and $1$ of $\mathbb{R}$. The two points sit on the dashed line $x_2 = 1$. The cone has the lines $x_1 + x_2 = 0$ and $x_1 - x_2 = 0$ through these points and $0$, and the line $H_0 = \{ x_2 = 0 \}$.
:::

::: check chk:har-recursion

1. Compute $\chi$ for case 4 of @sec:har-opening with @eq:har-whitney.
2. Apply @eq:har-recursion to the lines $x_1 = 0$ and $x_2 = 0$ in $\mathbb{K}^2$, with $H = \{ x_1 = 0 \}$.
3. Find the cone over the empty arrangement in $\mathbb{K}^0$, and check @eq:har-cone for it.
:::
