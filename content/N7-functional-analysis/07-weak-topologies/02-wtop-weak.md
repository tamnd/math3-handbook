---
title: The weak topology
---

The norm topology of a normed space $X$ makes each $f \in X^*$ continuous. Many smaller topologies do the same, and the smallest of them is the weak topology. In it, a sequence converges when each functional converges along it.

::: definition def:wtop-weak (Weak topology)
Let $X$ be a normed space. The **weak topology** of $X$ is the initial topology (@def:tmap-initial) of the family of all $f \in X^*$. It is the smallest topology on $X$ for which each $f \in X^*$ is continuous. A set is **weakly open**, **weakly closed** or **weakly compact** if it is open, closed or compact in the weak topology. A sequence $(x_n)$ is **weakly convergent** to $x \in X$, written $x_n \rightharpoonup x$, if it converges to $x$ in the weak topology.
:::

::: lean def:wtop-weak
:::

The sets $f^{-1}(V)$ with $f \in X^*$ and $V$ open in $\mathbb{R}$ form a subbasis, so the finite intersections of these sets form a basis. A weak neighbourhood of a point $x_0$ thus contains a set
$$ U(x_0; f_1, \dots, f_n; \varepsilon) = \{ x \in X : |f_i(x) - f_i(x_0)| < \varepsilon \text{ for } i = 1, \dots, n \} $$ {#eq:wtop-basic}
with $f_1, \dots, f_n \in X^*$ and $\varepsilon > 0$. Each such set is weakly open, and they form a basis of the weak neighbourhoods of $x_0$. It follows that a sequence, or more generally a net (@def:fil-net), converges weakly to $x$ exactly when $f(x_\alpha) \to f(x)$ for each $f \in X^*$. In particular $x_n \rightharpoonup x$ means $f(x_n) \to f(x)$ for each $f \in X^*$.

Each $f \in X^*$ is continuous for the norm, so each weakly open set is open in norm. Thus the weak topology is coarser than the norm topology, and convergence in norm gives weak convergence. The weak topology is Hausdorff. If $x \ne y$, @cor:hahn-separates-points gives an $f \in X^*$ with $f(x) \ne f(y)$. With $\varepsilon = \frac12 |f(x) - f(y)|$, the sets $U(x; f; \varepsilon)$ and $U(y; f; \varepsilon)$ are disjoint. So a weak limit is unique.

In $\ell^2$ the unit vectors satisfy $e_n \rightharpoonup 0$ by @prop:wtop-orthonormal, and they do not converge in norm. In @ex:wtop-sin, $\sin(n x) \rightharpoonup 0$ in $L^2[0, 2\pi]$. The sums $s_n$ of @eq:wtop-sums-c0 have $f(s_n)$ convergent for each $f$, but they have no weak limit in $c_0$.

::: proposition prop:wtop-bounded (Weakly convergent sequences are bounded)
Let $X$ be a normed space, and let $x_n \rightharpoonup x$ in $X$.

1. The sequence $(x_n)$ is bounded.
2. If $f_n, f \in X^*$ and $\lVert f_n - f \rVert \to 0$, then $f_n(x_n) \to f(x)$.
:::

::: proof
The set $\{ x_n \}$ is weakly bounded, since each convergent sequence of numbers $f(x_n)$ is bounded. So it is bounded by @prop:omap-weakly-bounded. Let $M = \sup_n \lVert x_n \rVert$. Then
$$ |f_n(x_n) - f(x)| \le |f_n(x_n) - f(x_n)| + |f(x_n) - f(x)| \le M \lVert f_n - f \rVert + |f(x_n) - f(x)| , $$
and both terms tend to $0$.
:::

::: lean prop:wtop-bounded
:::

Part 2 needs the convergence in norm of $(f_n)$. In $\ell^2$, $e_n \rightharpoonup 0$, and the functionals $f_n(x) = \langle e_n, x \rangle$ tend to $0$ at each point by @prop:wtop-orthonormal. But $f_n(e_n) = 1$ for each $n$.

## Finite and infinite dimension

::: proposition prop:wtop-finite-dim (Finite dimension)
If $X$ is a finite-dimensional normed space, then the weak topology of $X$ is its norm topology.
:::

::: proof
Let $u_1, \dots, u_m$ be a basis of $X$, and let $f_i$ be the coordinate functionals, with $x = \sum_i f_i(x) u_i$. They are linear, so they are bounded by @cor:nsp-finite-dim, and $f_i \in X^*$. Let $C = \sum_i \lVert u_i \rVert$. Then $\lVert x - x_0 \rVert \le C \max_i |f_i(x) - f_i(x_0)|$. So the norm ball of radius $\varepsilon$ around $x_0$ contains the set $U(x_0; f_1, \dots, f_m; \varepsilon/C)$ of @eq:wtop-basic. Each norm open set is thus weakly open. The converse holds in every normed space.
:::

::: lean prop:wtop-finite-dim
:::

In infinite dimension the two topologies differ, and the weak neighbourhoods are large. Let $U = U(0; f_1, \dots, f_n; \varepsilon)$. The map $Q x = (f_1(x), \dots, f_n(x))$ from $X$ to $\mathbb{R}^n$ is linear. If $\dim X > n$, its kernel $N$ is not $\{0\}$, and $N \subseteq U$. So $U$ contains a line through $0$, and it is not bounded. @fig:wtop-neighbourhood draws $U$ for two functionals on $\mathbb{R}^3$.

::: figure fig:wtop-neighbourhood {fig=n7-wtop-neighbourhood width=0.55}
The set $|f_1(x)| < \varepsilon$, $|f_2(x)| < \varepsilon$ in $\mathbb{R}^3$, for two independent functionals $f_1$ and $f_2$. It is an infinite prism around the line $f_1 = f_2 = 0$. In an infinite-dimensional space each basic weak neighbourhood of $0$ contains such a line.
:::

::: proposition prop:wtop-sphere-dense (The sphere is weakly dense in the ball)
Let $X$ be an infinite-dimensional normed space, and let $S = \{ x \in X : \lVert x \rVert = 1 \}$. The weak closure of $S$ is $\overline{B}_X$. In particular, the open unit ball $B_X$ is not weakly open.
:::

::: lean prop:wtop-sphere-dense
:::

@exr:wtop-sphere-l2 asks for the proof, with the lines in the basic neighbourhoods. In $\ell^2$ the exercise also finds sequences in $S$ that tend weakly to the points of the ball.

So the weak topology of an infinite-dimensional space is strictly coarser than the norm topology. For sequences the difference can disappear. Schur proved that in $\ell^1$ a weakly convergent sequence converges in norm [@albiackalton2016, Chapter 2]. So in $\ell^1$ the two topologies have the same convergent sequences, although they are different topologies. Sequences do not describe the weak topology, and the proofs of this chapter use nets.

::: check chk:wtop-weak
1. Let $x_n \rightharpoonup x$ and $y_n \rightharpoonup y$ in $X$, and let $t \in \mathbb{R}$. Show that $x_n + t y_n \rightharpoonup x + t y$.
2. Let $X = \ell^2$, $f_1(x) = x_1$ and $f_2(x) = x_2$. Give a nonzero vector of $U(0; f_1, f_2; \varepsilon)$ of norm $100$.
3. In $\ell^2$, does $\sqrt{n} \, e_n$ converge weakly?
:::
