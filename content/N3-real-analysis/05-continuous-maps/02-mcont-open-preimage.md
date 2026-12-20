---
title: Open sets and continuity
---

For a map $f \colon X \to Y$ and a set $V \subseteq Y$, the preimage of $V$ is the set
$$ f^{-1}(V) = \{ x \in X : f(x) \in V \} . $$
The notation does not ask $f$ to have an inverse. Preimages respect the operations on sets: the preimage of a union is the union of the preimages, the same holds for intersections, and $f^{-1}(Y \setminus V) = X \setminus f^{-1}(V)$. Images keep unions but need not keep intersections or complements.

::: theorem thm:mcont-open-preimage (Continuity by open sets)
For a map $f \colon X \to Y$ between metric spaces, the following are equivalent.

1. The map $f$ is continuous.
2. For each open set $V$ of $Y$, the preimage $f^{-1}(V)$ is open in $X$.
3. For each closed set $F$ of $Y$, the preimage $f^{-1}(F)$ is closed in $X$.
:::

::: proof
*(1) implies (2).* Let $V$ be open in $Y$ and let $x \in f^{-1}(V)$. Since $f(x) \in V$ and $V$ is open, some ball $B(f(x), \varepsilon)$ lies in $V$. By continuity at $x$, some ball $B(x, \delta)$ has its image in $B(f(x), \varepsilon)$, so $B(x, \delta) \subseteq f^{-1}(V)$. So each point of $f^{-1}(V)$ has a ball about it inside $f^{-1}(V)$, and the set is open.

*(2) implies (1).* Let $x \in X$ and $\varepsilon > 0$. The ball $V = B(f(x), \varepsilon)$ is open, so $f^{-1}(V)$ is an open set that contains $x$. Some ball $B(x, \delta)$ lies inside it, and this says $f(B(x, \delta)) \subseteq B(f(x), \varepsilon)$.

*(2) is equivalent to (3).* A set is closed exactly when its complement is open, and $f^{-1}(Y \setminus V) = X \setminus f^{-1}(V)$.
:::

::: lean thm:mcont-open-preimage
:::

The theorem gives a quick way to see that a set is open or closed: write it as a preimage. For a continuous function $g \colon X \to \mathbb{R}$ and a number $c$, the set $\{ x : g(x) < c \}$ is the preimage of the open interval $(-\infty, c)$, so it is open. The sets $\{ x : g(x) \le c \}$ and $\{ x : g(x) = c \}$ are preimages of closed sets, so they are closed. In particular, the zero set of a continuous function is closed.

::: example ex:mcont-preimage-sets (Sets given by inequalities)
1. The unit circle $\{ (x, y) : x^2 + y^2 = 1 \}$ is closed in $\mathbb{R}^2$, and the set $\{ (x, y) : xy > 1 \}$ is open, since $x^2 + y^2$ and $xy$ are continuous.
2. The set of the $2 \times 2$ real matrices with determinant $0$ is closed in $\mathbb{R}^4$. The invertible matrices form an open set.
3. In $C[0, 1]$ with $d_\infty$, the set of the $f$ with $f(\tfrac12) > 0$ is open, by @ex:mcont-evaluation. In $C[0, 1]$ with $d_1$ the same set is not open: let $f(\tfrac12) > 0$ and $c = f(\tfrac12) + 1$, and let $g_n$ be the tent functions of @ex:mcont-evaluation about $t = \tfrac12$. Then $d_1(f - c g_n, f) \le c/n$, so each ball about $f$ contains some $f - c g_n$, and $(f - c g_n)(\tfrac12) = -1$.
:::

@fig:mcont-preimage shows a preimage under a map of the plane. The map is $f(z) = z^2$, in complex numbers, and the open set $V$ is a disc about $1$. Its preimage has two pieces, since $z$ and $-z$ have the same square. Both pieces are open.

::: figure fig:mcont-preimage {fig=n3-mcont-preimage width=0.95}
The map $f(z) = z^2$ of the plane, written with complex numbers. On the right, the open disc $V$ of radius $0.8$ about $1$. On the left, its preimage $f^{-1}(V)$, the set of the $z$ with $|z^2 - 1| < 0.8$. It consists of two open pieces, one about $1$ and one about $-1$.
:::

The images of open sets need not be open, and the images of closed sets need not be closed. The function $x \mapsto x^2$ maps the open interval $(-1, 1)$ onto $[0, 1)$, which is not open in $\mathbb{R}$. The function $x \mapsto e^x$ maps the closed set $\mathbb{R}$ onto $(0, \infty)$, which is not closed. So the theorem is about preimages only.

## Continuity depends only on the open sets

Conditions (2) and (3) of @thm:mcont-open-preimage do not mention the metrics, only the open sets and the closed sets. So two metrics with the same open sets give the same continuous maps.

::: corollary cor:mcont-equivalent-metrics (Equivalent metrics give the same continuous maps)
Let $d$ and $d'$ be equivalent metrics on $X$ (@def:mtop-equivalent-metrics), and let $e$ and $e'$ be equivalent metrics on $Y$. A map $f \colon X \to Y$ is continuous for $d$ and $e$ exactly when it is continuous for $d'$ and $e'$. Two metrics $d$ and $d'$ on $X$ are equivalent exactly when the identity map from $(X, d)$ to $(X, d')$ and its inverse are both continuous.
:::

::: proof
The first claim follows from (2) of @thm:mcont-open-preimage, since the open sets are the same. For the second, the identity map from $(X, d)$ to $(X, d')$ is continuous exactly when each $d'$-open set, its own preimage, is $d$-open. With the inverse map, the two metrics have the same open sets.
:::

For example, the metrics $d_1$, $d_2$ and $d_\infty$ on $\mathbb{R}^m$ give the same continuous maps. On $C[a, b]$, the metrics $d_1$ and $d_\infty$ are not equivalent. By @eq:ms-l1-uniform, the identity map from $(C[a, b], d_\infty)$ to $(C[a, b], d_1)$ is continuous. Its inverse is not continuous, since evaluation at a point is continuous for $d_\infty$ and not for $d_1$.

## Maps on subspaces

Let $A \subseteq X$ carry the subspace metric. The restriction of a continuous map $f \colon X \to Y$ to $A$ is continuous, since balls of $A$ are balls of $X$ cut down to $A$. In the language of open sets, the preimage of an open set $V$ under the restriction is $A \cap f^{-1}(V)$, which is open in $A$ by @prop:mtop-relatively-open.

A map $f \colon X \to Y$ is continuous on a set $A \subseteq X$ when its restriction to $A$ is continuous. This is weaker than continuity at each point of $A$. The function equal to $1$ on $\mathbb{Q}$ and to $0$ elsewhere is continuous on $\mathbb{Q}$, as a constant there, and it is continuous at no point of $\mathbb{R}$.

::: check chk:mcont-open-preimage
1. Show that the set of the points $(x, y, z)$ of $\mathbb{R}^3$ with $x + y + z = 1$ and $x, y, z \ge 0$ is closed.
2. Find a continuous function $f \colon \mathbb{R} \to \mathbb{R}$ and a closed bounded set $F$ with $f^{-1}(F)$ not bounded.
3. Is the set of the $f \in C[0, 1]$ with $\int_0^1 f > 0$ open for $d_1$? For $d_\infty$?
:::
