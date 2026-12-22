---
title: The first isomorphism theorem
---

A linear map that is zero on $W$ cannot tell apart two vectors of one coset of $W$. So it gives a map on $V/W$. This section makes that precise and uses it to show that every image is a quotient.

## Maps out of a quotient

::: theorem thm:quo-universal (Maps out of a quotient)
Let $W$ be a subspace of $V$, and let $T \colon V \to U$ be a linear map with $W \subseteq \ker T$. Then there is exactly one linear map $\bar{T} \colon V/W \to U$ with $\bar{T} \circ q = T$, that is, $\bar{T}(v + W) = T(v)$ for each $v$ in $V$.
:::

::: proof
Set $\bar{T}(v + W) = T(v)$. This does not depend on the representative: if $v + W = v' + W$, then $v - v'$ lies in $W$, so $T(v) - T(v') = T(v - v') = 0$. This is the argument of @prop:well-defined-quotient-map. The map $\bar{T}$ is linear, since $\bar{T}((u + W) + (v + W)) = \bar{T}((u + v) + W) = T(u + v) = T(u) + T(v)$, and in the same way for multiples. It is the only such map, because $\bar{T} \circ q = T$ fixes its value on every coset $q(v)$, and $q$ is onto.
:::

::: lean thm:quo-universal
:::

We say that $T$ [factors through]{.idx} $V/W$: the map $T$ is the quotient map $q$ followed by $\bar{T}$. The condition $W \subseteq \ker T$ cannot be dropped. If $T(w) \neq 0$ for some $w$ in $W$, then $0 + W = w + W$ would need the two values $T(0) = 0$ and $T(w)$.

Every linear map out of $V/W$ arises in this way. If $S \colon V/W \to U$ is linear, then $T = S \circ q$ is linear and zero on $W$, and $\bar{T} = S$. So the linear maps $V/W \to U$ match the linear maps $V \to U$ that vanish on $W$.

## The first isomorphism theorem

::: theorem thm:quo-first-isomorphism (First isomorphism theorem)
Let $T \colon V \to U$ be linear. Then $\bar{T}(v + \ker T) = T(v)$ is an isomorphism
$$ V / \ker T \cong \operatorname{im} T . $$ {#eq:quo-first-iso}
:::

::: proof
Apply @thm:quo-universal with $W = \ker T$, and view $\bar{T}$ as a map onto $\operatorname{im} T$. It is onto, since each $T(v)$ is $\bar{T}(v + \ker T)$. It is one-to-one: if $\bar{T}(v + \ker T) = 0$, then $T(v) = 0$, so $v$ lies in $\ker T$ and $v + \ker T$ is the zero coset.
:::

::: lean thm:quo-first-isomorphism
:::

The cosets of $\ker T$ are the fibres of $T$: $v + \ker T$ is the set of all $x$ with $T(x) = T(v)$, by @thm:solution-structure. So the theorem says that collapsing each fibre to a point gives a copy of the image. @fig:quo-first-isomorphism shows this for $T(x, y) = x + y$ from $\mathbb{R}^2$ to $\mathbb{R}$.

::: figure fig:quo-first-isomorphism {fig=a2-quo-first-isomorphism width=0.95}
The map $T(x, y) = x + y$. Left: its fibres are the lines $x + y = c$, the cosets of $\ker T$. Right: each fibre goes to the one point $c$ of $\mathbb{R}$. The map $\bar{T}$ sends each line to its point, and it is an isomorphism $\mathbb{R}^2/\ker T \cong \mathbb{R}$.
:::

When $V$ is finite-dimensional, @thm:quo-dimension and @eq:quo-first-iso give $\dim V - \dim \ker T = \dim \operatorname{im} T$. This is the rank-nullity theorem of A1 (@thm:rank-nullity-maps), with a new proof. The new proof says why the theorem holds: the image is the space $V$ with the kernel collapsed, and collapsing a subspace removes exactly its dimension.

::: example ex:quo-polynomials-at-point (Polynomials modulo those that vanish at a point)
Let $V = \mathbb{R}[x]$, and let $T \colon V \to \mathbb{R}$ send $p$ to $p(2)$. The map $T$ is linear and onto, and its kernel $W$ is the set of polynomials with $p(2) = 0$. By @thm:quo-first-isomorphism, $V/W \cong \mathbb{R}$. Two polynomials lie in one coset exactly when they take the same value at 2. Here $V$ and $W$ are both infinite-dimensional, so @thm:quo-dimension cannot be used to find $\dim V/W$, but the isomorphism gives it: $\dim V/W = 1$.
:::

::: example ex:quo-matrices-trace (Matrices modulo trace zero)
The trace $\operatorname{tr} \colon M_n(F) \to F$ is linear and onto. Its kernel is the space $W$ of the matrices with trace 0. So $M_n(F)/W \cong F$, and two matrices lie in one coset exactly when they have the same trace. By @thm:quo-dimension, $\dim W = n^2 - 1$.
:::

::: pitfall pit:quo-not-a-subspace-of-v (The quotient is not a subspace)
The space $V/W$ is not a subspace of $V$. Its elements are subsets of $V$, not vectors of $V$. A complement $C$ of $W$ in $V$ is isomorphic to $V/W$ through $c \mapsto c + W$, but there are many complements, and $W$ does not pick one of them. The quotient needs no choice; this is why later chapters use it.
:::

::: check chk:quo-first-isomorphism
1. Let $T \colon \mathbb{R}^3 \to \mathbb{R}^2$ be $T(x, y, z) = (x + y, y + z)$. Describe the cosets of $\ker T$, and give the isomorphism of @thm:quo-first-isomorphism.
2. Does $T(x, y) = x$ on $\mathbb{R}^2$ factor through $\mathbb{R}^2 / W$ when $W$ is the $x$-axis? When $W$ is the $y$-axis?
:::
