---
title: Jets
---

A critical point of a function is a condition on its derivative. To put derivatives into general position, we collect them in a manifold and make a map into this manifold transverse.

## A picture in dimension 1

Let $f \colon \mathbb{R} \to \mathbb{R}$ be smooth. Its 1-jet is the curve $x \mapsto (x, f(x), f'(x))$ in the space $\mathbb{R}^3$ with the coordinates $x$, $y$, $p$. The function has a critical point where this curve meets the plane $p = 0$. The velocity is $(1, f'(x), f''(x))$. So the curve is transverse to the plane at a critical point exactly if $f''(x) \neq 0$. For $f(x) = x^3$ the curve $(x, x^3, 3x^2)$ touches the plane. For $x^3 - \varepsilon x$ it crosses the plane twice if $\varepsilon > 0$, and never if $\varepsilon < 0$.

Not every curve $(x, y(x), p(x))$ is a 1-jet: it must satisfy $p = y'$. If we push the curve of $x^3$ with @thm:trnv-homotopy, it becomes transverse, but it need not be the 1-jet of a function any more. We must push the function and not the curve.

## The manifold of jets

::: definition def:trnv-jet (Jets) {lean="none: a definition of this chapter; Mathlib has no manifold of jets"}
Let $f$ and $g$ be smooth maps to $N$ on neighbourhoods of $x \in M$. They have the same $r$-jet at $x$ if $f(x) = g(x)$ and, in charts at $x$ and $f(x)$, all partial derivatives of $f$ and $g$ up to the order $r$ agree at $x$. The class of $f$ is the **jet of a map** $f$ of order $r$ at $x$, or its $r$-jet, written $j^r f(x)$. The set of all $r$-jets at all points of $M$ is $J^r(M, N)$.
:::

By the chain rule the definition does not depend on the charts. Over a pair of charts of $M$ and $N$, an $r$-jet is given by $x$, by $y = f(x)$ and by the coefficients of a Taylor polynomial in $n$ components without constant term. A polynomial of degree at most $r$ in $m$ variables has $\binom{m + r}{r}$ coefficients. So $J^r(M, N)$ has charts with
$$ \dim J^r(M, N) = m + n \binom{m + r}{r} $$ {#eq:trnv-jet-dimension}
coordinates. For new charts of $M$ and $N$, the Taylor polynomial is composed with those of the two changes of coordinates and cut off after the degree $r$. The new coefficients are polynomials in the old ones, with smooth functions of $x$ and $y$ as coefficients. So the change is smooth, and $J^r(M, N)$ is a manifold. It is Hausdorff: jets with different $(x, y)$ are separated in $M \times N$, and jets with the same $(x, y)$ lie in one chart. It is second countable, since countably many pairs of charts cover it.

We have $J^0(M, N) = M \times N$. A 1-jet is a triple $(x, y, L)$ with a linear map $L \colon T_xM \to T_yN$, and $\dim J^1(M, N) = m + n + mn$. In charts $j^r f$ consists of derivatives of $f$, so it is a smooth map $M \to J^r(M, N)$.

## The jet transversality theorem

The **jet transversality theorem** says that a small change of $f$ makes $j^r f$ transverse to a given submanifold.

::: theorem thm:trnv-jet (Jet transversality theorem) {lean="none: Mathlib has jets of formal power series, and no manifold of jets"}
Let $M$ be a compact manifold without boundary, let $r \geq 0$, and let $Z_1, Z_2, \dots$ be finitely or countably many submanifolds of $J^r(M, N)$, closed or not. Let $f \colon M \to N$ be smooth, $q \geq 0$ and $\delta > 0$. There is a smooth $g$, smoothly homotopic to $f$, with $d_q(f, g) < \delta$ and $j^r g \pitchfork Z_i$ for each $i$.

If $Z$ is a submanifold and a closed subset of $J^r(M, N)$, then the maps $g$ with $j^r g \pitchfork Z$ form an open set in the $C^{r+1}$ topology.
:::

::: proof
*Plan.* Polynomials of degree $r$ can change the first $r$ derivatives at a point in any way. So we push $f$ by polynomials, and the family of all $r$-jets is a submersion.

*The family.* Let $N \subseteq \mathbb{R}^K$ be closed as a subset, with the retraction $\rho \colon U \to N$. Let $j \colon M \to \mathbb{R}^a$ be an embedding. Let $\mathcal{P}$ be the vector space of the polynomial maps $\mathbb{R}^a \to \mathbb{R}^K$ of degree at most $r$. Since $M$ is compact, there is an open ball $B$ around $0$ in $\mathcal{P}$ such that $f(x) + p(j(x)) \in U$ for all $x \in M$ and $p \in B$. Put
$$ f_p = \rho \circ (f + p \circ j) \colon M \to N , \qquad G(x, p) = j^r f_p(x) . $$ {#eq:trnv-jet-family}

*The map $G \colon M \times B \to J^r(M, N)$ is a submersion.* Let $\sigma \colon J^r(M, N) \to M$ send a jet at $x$ to $x$. Then $\sigma(G(x, p)) = x$. So it is enough that for fixed $x$ the map $p \mapsto G(x, p)$ is a submersion to the fibre $\sigma^{-1}(x)$. This map is a composition of two steps.

- The first step sends $p$ to the $r$-jet of $f + p \circ j$ at $x$. Since $dj_x$ is injective, some $m$ of the coordinates of $j$ form a chart of $M$ near $x$. The polynomials in these $m$ coordinates realize each Taylor polynomial of degree at most $r$ at $x$. So the map from $p$ to the $r$-jet of $p \circ j$ is linear and onto, and adding $f$ only shifts it.
- The second step sends the $r$-jet of a map $u$ to $U$ to the $r$-jet of $\rho \circ u$. In charts in which $\rho$ is a linear projection, it forgets some of the coefficients. So it is a submersion.

*End.* Since $G$ is a submersion, it is transverse to each $Z_i$. By @thm:trnv-parametric almost every $p \in B$ gives $j^r f_p \pitchfork Z_i$ for all $i$. For $p \to 0$ we have $d_q(f_p, f) \to 0$, so we can take $g = f_p$ with a small $p$. The homotopy is $f_{h(t)p}$ with the step $h$.

*The open set.* Embed $J^r(M, N)$ as a closed subset of a Euclidean space by @thm:msrd-whitney. In charts of $M$ and $N$ the map $j^r g$ into this space is a smooth function of $x$ and of the derivatives of $g$ up to the order $r$. On compact sets this function and its first derivatives are uniformly continuous, as after @def:trnv-c1-topology. So if $d_{r+1}(g, g')$ is small, then $d_1(j^r g, j^r g')$ is small. Now apply @thm:trnv-stability to maps $M \to J^r(M, N)$.
:::

For a noncompact $M$ the maps with $j^r g \pitchfork Z$ are still a [[residual-set|residual]] and dense set in the strong topology [@hirsch1976, Chapter 3].

::: check chk:trnv-jets
1. Find $\dim J^2(\mathbb{R}^2, \mathbb{R})$ and name the coordinates.
2. Which subset of $J^2(\mathbb{R}, \mathbb{R})$ describes the points with $f' = f'' = 0$, and what is its codimension? What does @thm:trnv-jet say about such points for functions on the circle?
3. Why do constant pushes $p$ not suffice in the proof for $r = 1$?
:::
