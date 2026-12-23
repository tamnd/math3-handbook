---
title: Exercises
---

::: exercise exr:hypg-cycle {level=1}
The Cayley graph of $\mathbb{Z}/6$ for the generator $1$ is a circle of length $6$. Show that it is $\delta$-hyperbolic for $\delta = \frac32$ and for no smaller $\delta$.
:::

::: exercise exr:hypg-three-words {level=1}
Let $g = ab^2a^{-1}$, $h = aba$ and $k = ba$ in $F(a, b)$. Compute $(g \mid h)_1$, $(h \mid k)_1$, $(g \mid k)_1$ and $(1 \mid h)_g$ from the reduced words, and check the first and the last with the definition.
:::

::: exercise exr:hypg-two-words {level=1}
Use Dehn's algorithm in $\langle a, b, c, d \mid [a, b][c, d] \rangle$ to decide which of these two words of length $10$ is $1$:
$$ d\,b^{-1}c\,d\,c^{-1}d^{-1}a\,b\,a^{-1}d^{-1} , \qquad a\,b\,a^{-1}b^{-1}c\,d\,c^{-1}d\,c^{-1}d^{-1} . $$
:::

::: exercise exr:hypg-four-groups {level=1}
Which of the groups $\mathbb{Z}$, $\mathbb{Z} \times \mathbb{Z}/2$, $\mathbb{Z}^2$ and $F_2 \times \mathbb{Z}$ are hyperbolic?
:::

::: exercise exr:hypg-tree-morse {level=2}
Let $\gamma \colon [a, b] \to T$ be a quasi-geodesic with the constants $(L, C)$ in a tree $T$, and let $p \in [\gamma(a), \gamma(b)]$. Show that for each $\epsilon > 0$ some $\gamma(t)$ is within $\frac12(C + \epsilon)$ of $p$. So this bound does not depend on $L$. Show by an example that $\frac12 C$ cannot be replaced by a smaller number.
:::

::: exercise exr:hypg-finite-index {level=2}
Let $G$ be a finitely generated group. Show that a subgroup of finite index is hyperbolic exactly if $G$ is. Show the same for a quotient $G/N$ by a finite normal subgroup $N$.
:::

::: exercise exr:hypg-bs {level=2}
Let $m, n \geq 1$. Show that $BS(m, n) = \langle a, t \mid ta^mt^{-1} = a^n \rangle$ is not isomorphic to a subgroup of a hyperbolic group. Let $a$ act on $\mathbb{R}$ by $u \mapsto u + 1$ and $t$ by $u \mapsto \frac nm u$, and look at $m \neq n$ and $m = n$.
:::

::: exercise exr:hypg-index {level=2}
Show that $a = \begin{pmatrix} 1 & 3 \\ 0 & 1 \end{pmatrix}$ and $b = \begin{pmatrix} 1 & 0 \\ 3 & 1 \end{pmatrix}$ are a basis of a free group $F$. Is the index of $F$ in $SL(2, \mathbb{Z})$ finite? Look at the vectors $(n, n + 1)$, which lie outside both $|x| > 1.4 |y|$ and $|y| > 1.4 |x|$ for $n \geq 3$.
:::

::: exercise exr:hypg-fixed-points {level=3}
Let $g$ be an element of infinite order of a hyperbolic group $G$. Show that $g$ fixes exactly two points of $\partial G$. For a third fixed point with the ray $r$ from $1$, use @lem:hypg-broken for the points $r(s)$, $1$, $g^N$, $g^Nr(s)$.
:::

::: exercise exr:hypg-free-product {level=3}
Let $A$ and $B$ be finite groups that are not trivial and not both of order $2$. Show that $A * B$ is hyperbolic and that $\partial(A * B)$ is a Cantor set.
:::

::: exercise exr:hypg-conjugacy {level=3}
Let $G$ be $\delta$-hyperbolic, and let $u, v \in G$ be conjugate. Put $c = 4\delta + 3\max(|u|, |v|)$. Show that $u = x^{-1}vx$ for some $x$ that is shorter than the number of elements of $B(c)$. Deduce that there is an algorithm that decides for any two words if they are conjugate in $G$.
:::

::: exercise exr:hypg-cone-types {level=4 source=cannon1984}
Let $G$ be $\delta$-hyperbolic for $S$. The cone type of $g \in G$ is the set of all $h \in G$ with $|gh| = |g| + |h|$.

1. Let $k \geq 2\delta + 3$ be an integer. Show that the cone type of $g$ is determined by the set of all $h \in B(k)$ with $|gh| < |g|$. So $G$ has only finitely many cone types.
2. Let $s_n$ be the number of elements of length $n$. Show that $\sum_n s_nt^n$ is a rational function. Choose one geodesic word for each element, the first one in the order of a dictionary, and let a machine with finitely many states read these words.
:::

::: exercise exr:hypg-octagon-constant {level=2 compute=true}
Compute the constant of @alg:hypg-four-points for the balls $B(1)$ and $B(2)$ of the octagon group with the eight side pairings as generators. Find four points that give it. Then do $B(3)$, which has $457$ points. What do these numbers say about the whole group?
:::

::: exercise exr:hypg-lean-sinh {level=2 lean=true}
Prove in Lean that $\sinh(\log(1 + \sqrt2)) = 1$, the equation behind the constant of @prop:hypg-plane.
:::

## Talk about it

1. Explain without formulas why a walker in a hyperbolic plane who takes a wrong direction at the start ends far away from the goal. Compare it with a town on a grid.
2. Take a large triangle in a tree, in a grid and in a tiling by octagons, on paper or on a screen. Who finds the point of a side that is farthest from the two other sides? How does its distance grow with the triangle?
