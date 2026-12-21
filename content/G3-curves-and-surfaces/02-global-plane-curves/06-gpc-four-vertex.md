---
title: The four vertex theorem
---

Along a closed curve the curvature takes a largest and a smallest value, so its derivative vanishes at least twice. For an ellipse it vanishes four times, at the ends of the two axes. This section proves that four is the least number for every closed convex curve with $\kappa_s > 0$, a theorem of Mukhopadhyaya from 1909. The proof uses only the vanishing of two integrals and a line through two points of the curve.

::: definition def:gpc-vertex (Vertex)
A **vertex** of a regular plane curve $\boldsymbol{\beta}$ of class $C^3$ is a point $\boldsymbol{\beta}(s)$ where $\kappa_s'(s) = 0$.
:::

::: lean def:gpc-vertex
:::

In any regular parameter $t$, $d\kappa_s/dt = (d\kappa_s/ds)\,(ds/dt)$ with $ds/dt > 0$, so the vertices are the zeros of $d\kappa_s/dt$. On a circle every point is a vertex. A closed curve has at least two vertices, where $\kappa_s$ takes its largest and its smallest value (@thm:extreme-value).

::: example ex:gpc-ellipse-vertices (The vertices of an ellipse)
For the ellipse $(a\cos t, b\sin t)$ with $a > b > 0$, @eq:gpc-ellipse-curvature gives $\kappa_s = ab\,D^{-3/2}$ with $D = a^2\sin^2 t + b^2\cos^2 t$. Then $dD/dt = (a^2 - b^2)\sin 2t$, so
$$ \frac{d\kappa_s}{dt} = -\frac{3ab}{2}\,(a^2 - b^2)\,\frac{\sin 2t}{D^{5/2}} . $$
This is $0$ exactly where $\sin 2t = 0$, at $t = 0, \pi/2, \pi, 3\pi/2$. The ellipse has four vertices, the ends of its axes.
:::

## Two integrals

::: lemma lem:gpc-moment (Two integrals of the curvature)
Let $\boldsymbol{\beta}$ be a closed unit speed plane curve of class $C^3$ and length $L$. Then
$$ \int_0^L \kappa_s'(s)\,ds = 0 , \qquad \int_0^L \kappa_s'(s)\,\boldsymbol{\beta}(s)\,ds = \mathbf{0} . $$ {#eq:gpc-moment}
:::

::: proof
The first integral is $\kappa_s(L) - \kappa_s(0) = 0$. For the second, integrate by parts:
$$ \int_0^L \kappa_s'\,\boldsymbol{\beta}\,ds = \big[ \kappa_s\boldsymbol{\beta} \big]_0^L - \int_0^L \kappa_s\,\mathbf{T}\,ds = -\int_0^L \kappa_s\,\mathbf{T}\,ds . $$
Since $J$ is linear and $J^2 = -I$, $(J\mathbf{T})' = J\mathbf{T}' = \kappa_s J^2\mathbf{T} = -\kappa_s\mathbf{T}$. So the last integral is $-\big[ J\mathbf{T} \big]_0^L = \mathbf{0}$.
:::

::: lean lem:gpc-moment
:::

## Ovals

The proof of the theorem needs a curve that a line cuts into two arcs, one on each side of the line. Curves with $\kappa_s > 0$ and index $1$ have this property.

A closed regular plane curve of class $C^2$ with $\kappa_s > 0$ everywhere and rotation index $1$ is an [oval]{.idx}.

::: proposition prop:gpc-oval (Ovals are simple and convex)
Let $\boldsymbol{\beta}$ be an oval of length $L$, by arc length.

1. For every $s$, the height function @eq:gpc-height has $h_s(u) > 0$ for all $u$ that do not differ from $s$ by a multiple of $L$. So $\boldsymbol{\beta}$ is simple and convex.
2. Let $p < q < p + L$, and let $\mathbf{w} \ne \mathbf{0}$ be orthogonal to $\boldsymbol{\beta}(q) - \boldsymbol{\beta}(p)$. Then the function $g(s) = (\boldsymbol{\beta}(s) - \boldsymbol{\beta}(p)) \cdot \mathbf{w}$ has one strict sign on $(p, q)$ and the opposite strict sign on $(q, p + L)$.
:::

::: proof
1. Let $\theta$ be an angle function. It increases strictly, since $\theta' = \kappa_s > 0$, and $\theta(s + L) = \theta(s) + 2\pi$. Since $J\mathbf{T}(s) = \mathbf{e}(\theta(s) + \pi/2)$,
$$ h_s'(u) = \mathbf{T}(u) \cdot J\mathbf{T}(s) = \sin\big( \theta(u) - \theta(s) \big) . $$
Let $u^*$ be the parameter in $(s, s + L)$ with $\theta(u^*) = \theta(s) + \pi$. Then $h_s' > 0$ on $(s, u^*)$ and $h_s' < 0$ on $(u^*, s + L)$. So $h_s$ increases from $h_s(s) = 0$ and then decreases to $h_s(s + L) = 0$, and $h_s > 0$ on $(s, s + L)$. In particular $\boldsymbol{\beta}(u) \ne \boldsymbol{\beta}(s)$ there, so the curve is simple, and it is convex by @def:gpc-convex-curve.

2. First, no three points of the curve lie on one line. Suppose that $\boldsymbol{\beta}(s_1), \boldsymbol{\beta}(s_2), \boldsymbol{\beta}(s_3)$ do, with $\boldsymbol{\beta}(s_2) = \lambda\boldsymbol{\beta}(s_1) + (1 - \lambda)\boldsymbol{\beta}(s_3)$ for some $0 < \lambda < 1$. The function $\mathbf{x} \mapsto (\mathbf{x} - \boldsymbol{\beta}(s_2)) \cdot J\mathbf{T}(s_2)$ is affine, so $0 = h_{s_2}(s_2) = \lambda h_{s_2}(s_1) + (1 - \lambda) h_{s_2}(s_3) > 0$ by part 1, a contradiction. So $g$ has no zeros in $[p, p + L)$ other than $p$ and $q$, and it has one strict sign on each of the two open arcs. Suppose that the signs are the same, say $g \ge 0$ everywhere. Then $g$ has a minimum at $p$, so $g'(p) = \mathbf{T}(p) \cdot \mathbf{w} = 0$, and $\mathbf{T}(p)$ is parallel to the chord. Then $\boldsymbol{\beta}(q)$ lies on the tangent line at $\boldsymbol{\beta}(p)$, which contradicts $h_p(q) > 0$.
:::

## The theorem

The **four vertex theorem** says that a regular simple closed curve of class $C^3$ has at least four vertices. We prove it for ovals, where the proof is shortest, and come back to general simple closed curves at the end of the section. @fig:gpc-four-vertex shows an ellipse with its four vertices, and a limaçon with only two.

::: theorem thm:gpc-four-vertex (The four vertex theorem for ovals)
An oval of class $C^3$ has at least four vertices.
:::

::: proof
Let $\boldsymbol{\beta}$ be the oval, by arc length with period $L$. If it has infinitely many vertices in $[0, L)$, there is nothing to prove. Otherwise $\kappa_s'$ has finitely many zeros in a period, and between two neighbouring zeros it has a constant sign. Going once around the curve, the sign changes an even number of times. If it never changes, $\kappa_s' \ge 0$ everywhere or $\kappa_s' \le 0$ everywhere. Since $\int_0^L \kappa_s' = 0$ by @lem:gpc-moment, then $\kappa_s' = 0$ everywhere, and every point is a vertex.

Suppose that the sign changes exactly twice, at the parameters $p < q < p + L$. Then $\kappa_s'$ has one sign on $(p, q)$ and the other sign on $(q, p + L)$, and it is not $0$ on all of $(p, q)$. Take $\mathbf{w}$ and $g$ as in part 2 of @prop:gpc-oval. Then $g$ has one strict sign on $(p, q)$ and the opposite one on $(q, p + L)$. So the product $\kappa_s'\,g$ has the same sign, $\ge 0$ or $\le 0$, on the whole period. By @lem:gpc-moment,
$$ \int_0^L \kappa_s'(s)\,g(s)\,ds = \Big( \int_0^L \kappa_s'\,\boldsymbol{\beta}\,ds \Big) \cdot \mathbf{w} - \big( \boldsymbol{\beta}(p) \cdot \mathbf{w} \big) \int_0^L \kappa_s'\,ds = 0 . $$
A continuous function of one sign with integral $0$ is $0$ everywhere. So $\kappa_s'\,g = 0$, and since $g \ne 0$ on $(p, q)$, $\kappa_s' = 0$ on $(p, q)$, a contradiction.

So the sign changes at least four times, and each change happens at a different vertex.
:::

::: figure fig:gpc-four-vertex {fig=g3-gpc-four-vertex width=1.0}
The ellipse $(2\cos t, \sin t)$ and the limaçon $r = \frac12 + \cos t$, each with its signed curvature as a function of $t$. The dots mark the vertices. The ellipse has four. The limaçon has $\kappa_s > 0$ but rotation index $2$, and it has only two vertices.
:::

The hypothesis that the index is $1$ cannot be dropped. The limaçon $\boldsymbol{\gamma}(t) = (b + \cos t)(\cos t, \sin t)$ with $b > 0$ has the speed $(b^2 + 1 + 2b\cos t)^{1/2}$, so it is regular for $b \ne 1$. For a curve $r(t)$ in polar coordinates the signed curvature is $(r^2 + 2r'^2 - r r'')/(r^2 + r'^2)^{3/2}$ (@exr:gpc-limacon-vertices), so here
$$ \kappa_s(t) = \frac{b^2 + 2 + 3b\cos t}{(b^2 + 1 + 2b\cos t)^{3/2}} . $$ {#eq:gpc-limacon-curvature}
For $b = \frac12$ the numerator is at least $\frac34$, so $\kappa_s > 0$, and the index is $2$ by @ex:gpc-index-examples. The derivative is $d\kappa_s/dt = 3b\sin t\,(1 + b\cos t)/(b^2 + 1 + 2b\cos t)^{5/2}$, and for $b = \frac12$ it vanishes only at $t = 0$ and $t = \pi$. There $\kappa_s$ is $\frac{10}{9}$ and $6$. So this curve has two vertices.

## Beyond ovals

The four vertex theorem holds for every simple closed curve of class $C^3$ that is not a circle, also when $\kappa_s$ changes sign. Mukhopadhyaya proved it for ovals in 1909 [@mukhopadhyaya1909], and Adolf Kneser for all simple closed curves in 1912. A short proof for all simple closed curves is due to Robert Osserman [@osserman1985]. He uses the smallest circle that contains the curve. Suppose that the curve meets this circle in $n$ separate pieces. Then $n \ge 2$ or one piece is an arc of the circle, and the curve has at least $2n$ vertices, two more if a piece is an arc [@deturck2006].

In the proof of @thm:gpc-four-vertex, $\kappa_s'$ changes sign at least four times, so $\kappa_s$ has at least two local maxima and two local minima. The converse is also true, and it shows that this is the only condition on the curvature of a simple closed curve.

::: theorem thm:gpc-dahlberg (Dahlberg)
Let $\kappa$ be a continuous function on the circle that is either a nonzero constant or has at least two local maxima and at least two local minima. Then there is a simple closed curve whose curvature at the point with parameter $t$ is $\kappa(t)$ [@dahlberg2005].
:::

Herman Gluck proved this in 1971 for $\kappa > 0$. Björn Dahlberg proved the general case in 1997. He died in January 1998, and his paper appeared in 2005, edited by colleagues [@deturck2006]. In the theorem the parameter $t$ of the curve need not be arc length. Otherwise the condition $\int \kappa = 2\pi$ of @thm:gpc-hopf would be needed.

::: check chk:gpc-four-vertex
1. Why does $\kappa_s'$ change sign an even number of times along a closed curve of class $C^3$ with finitely many vertices?
2. For which $b > 1$ is the limaçon of @eq:gpc-limacon-curvature an oval?
3. Where are the vertices of the graph of $y = x^4$, and why does this not contradict the theorem?
:::
