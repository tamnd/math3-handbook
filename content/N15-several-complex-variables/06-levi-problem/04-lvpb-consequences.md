---
title: First consequences
---

Pseudoconvexity is easy to handle: Section 4.5 has a list of operations that preserve it. By @thm:lvpb-levi the list is now also true for domains of holomorphy. Some of its entries were known from Section 3.6. The two in this section were not, and they are hard to prove with holomorphic functions only.

## A property of the boundary

::: corollary cor:lvpb-local (Domains of holomorphy are a local matter) {lean="none: not in Mathlib"}
Let $\Omega \subsetneq \mathbb{C}^n$ be open. Suppose that each $p \in \partial\Omega$ has an open neighborhood $U$ such that $\Omega \cap U$ is a domain of holomorphy. Then $\Omega$ is a domain of holomorphy.
:::

::: proof
By @thm:plsh-holomorphy each set $\Omega \cap U$ is pseudoconvex. By part 2 of @cor:plsh-local $\Omega$ is pseudoconvex. Use @thm:lvpb-levi.
:::

The hypothesis gives for each $p$ a function on $\Omega \cap U$ that stops at $p$. The conclusion is about functions on all of $\Omega$. So here is the step from local to global functions that we missed in Section 6.1, and it holds at weak points too. The converse is also true: if $\Omega$ is a domain of holomorphy, then so is $\Omega \cap B$ for each ball $B$, by part 2 of @prop:dhol-operations.

## Increasing unions

::: corollary cor:lvpb-union (Behnke and Stein) {lean="none: not in Mathlib"}
Let $\Omega_1 \subseteq \Omega_2 \subseteq \cdots$ be domains of holomorphy in $\mathbb{C}^n$. Then $\bigcup_k \Omega_k$ is a domain of holomorphy.
:::

::: proof
The sets $\Omega_k$ are pseudoconvex by @thm:plsh-holomorphy. By part 3 of @prop:plsh-operations the union is pseudoconvex. Now use @thm:lvpb-levi.
:::

This is the **Behnke-Stein theorem on unions**. The limit step is one line in Section 4.5: the functions $-\log d_{\Omega_k}$ decrease to $-\log d_\Omega$, and a decreasing limit of plurisubharmonic functions is plurisubharmonic. Let us see why the definitions of Chapter 3 do not give such a line.

Let $\Omega = \bigcup_k \Omega_k$. We know functions on $\Omega_k$ that stop at the boundary of $\Omega_k$, but in general they do not extend to $\Omega_{k+1}$. So they are not functions on $\Omega$. We can also try the hulls. A compact $K \subset \Omega$ lies in $\Omega_k$ for $k \ge k_0$, and each hull $\hat K_{\Omega_k}$ is compact. A larger domain has fewer holomorphic functions after restriction, so
$$ \hat K_{\Omega_k} \subseteq \hat K_{\Omega_{k+1}} \subseteq \cdots . $$ {#eq:lvpb-growing}
The hulls grow with $k$. Nothing in Chapter 3 stops them from going to the boundary of $\Omega$ in the limit. The numbers $-\log d_{\Omega_k}(z)$ move in the good direction.

::: example ex:lvpb-union (A union with a closed formula)
For $k \ge 1$ let
$$ \Omega_k = \Bigl\{ (z, w) \in \mathbb{C}^2 : \lvert w \rvert^2 \bigl( \lvert z \rvert^2 + \tfrac1k \bigr) < 1 \Bigr\} , \qquad \Omega = \{ (z, w) \in \mathbb{C}^2 : \lvert zw \rvert < 1 \} . $$ {#eq:lvpb-union}
The sets increase, and their union is $\Omega$: if $\lvert zw \rvert < 1$, then the inequality for $\Omega_k$ holds for large $k$. Each $\Omega_k$ is the domain $\lvert w \rvert < e^{-v_k(z)}$ with $v_k = \frac12 \log(\lvert z \rvert^2 + \frac1k)$. It is a domain of holomorphy by @thm:lvpb-levi and @prop:plsh-hartogs-domain, or as the preimage of the ball $B_2$ under $(z, w) \mapsto (zw, w/\sqrt k)$.

The distance from $(0, 0.8)$ to the complement of $\Omega_k$ is $0.200$ for $k = 1$, about $0.769$ for $k = 4$ and $0.882$ for $k = 16$. For $\Omega$ it is about $0.917$. @fig:lvpb-union shows the domains in the plane of $\lvert z \rvert$ and $\lvert w \rvert$, and the function $-\log d_{\Omega_k}$ on a segment that starts at this point.
:::

::: figure fig:lvpb-union {fig=n15-lvpb-union width=0.95 panels=2}
Left: the domains of @eq:lvpb-union for $k = 1, 4, 16$ and their union, with the segment from $(0, 0.8)$ to $(1.1, 0.8)$. Right: $-\log d_{\Omega_k}$ at the points of the segment, for the same $k$ and for $\Omega$. The functions decrease to the lowest curve. The curve for $k = 1$ goes to $\infty$ at $\lvert z \rvert = 0.75$, where the segment leaves $\Omega_1$.
:::

The word *increasing* is necessary. The Hartogs figure $H$ of @eq:dhol-figure is the union of
$$ \{ \lvert z \rvert < a , \ \lvert w \rvert < 1 \} \qquad \text{and} \qquad \{ \lvert z \rvert < 1 , \ b < \lvert w \rvert < 1 \} . $$
Both are products of plane domains, so they are domains of holomorphy, but $H$ is not.

A useful case of the opposite direction: each domain of holomorphy $\Omega$ is the union of the sets $\{ p < m \}$, $m \in \mathbb{N}$, with $p$ from @thm:plsh-exhaustion. By part 5 of @prop:plsh-operations and @thm:lvpb-levi they are bounded domains of holomorphy, with compact closure in $\Omega$.

## Tubes and other tests

For tubes nothing new is needed. @thm:plsh-tube says that $T_\omega$ is a domain of holomorphy exactly if the connected open set $\omega$ is convex. For convex $\omega$ this used linear functions only. So in this class of domains the Levi problem was solved before this chapter. The same is true for complete Reinhardt domains by @thm:dhol-reinhardt. A Hartogs domain $\lvert w \rvert < e^{-v(z)}$ over an open set $G$ in the plane is different: there $v$ is any subharmonic function, and we needed the theorem.

There is one more test, from the solution of $\bar\partial u = f$ itself. If this equation has a smooth solution on $\Omega \subseteq \mathbb{C}^2$ for each smooth closed $f$, then $\Omega$ is a domain of holomorphy. This is @prop:lvpb-converse. We prove it in Section 6.6, because the proof extends a function from a complex line.

::: check chk:lvpb-consequences
1. Let $\Omega_1 \supseteq \Omega_2 \supseteq \cdots$ be domains of holomorphy. Is the interior of $\bigcap_k \Omega_k$ a domain of holomorphy? Do you need this chapter for the answer?
2. In @cor:lvpb-local replace "$\Omega \cap U$ is a domain of holomorphy" by "there is a function in $\mathcal{O}(\Omega \cap U)$ that is not bounded near $p$". Test the new statement with $\Omega = \Delta^2 \setminus \{ (0, 0) \}$ at the point $p = (0, 0)$.
3. Let $K$ be the circle $\{ (e^{i\theta}, 0) \}$. Find its hull in each $\Omega_k$ of @eq:lvpb-union. Does it depend on $k$?
:::
