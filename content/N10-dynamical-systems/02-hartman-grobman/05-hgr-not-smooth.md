---
title: How smooth is the conjugacy?
---

The Hartman-Grobman theorem gives a homeomorphism and no more. This section shows that a smoother conjugacy can fail to exist, for two reasons. A homeomorphism forgets the eigenvalues, and a diffeomorphism cannot. And even when the eigenvalues match, a resonance among them can block a conjugacy of class $C^2$.

## A conjugacy forgets the eigenvalues

The maps $f(x) = x/2$ and $g(x) = x/4$ of $\mathbb{R}$ are topologically conjugate. The homeomorphism $h(x) = x |x|$ satisfies
$$ h(f(x)) = \frac{x}{2} \cdot \frac{|x|}{2} = \frac{h(x)}{4} = g(h(x)) . $$
It is $C^1$, but $h'(0) = 0$, and its inverse $\operatorname{sign}(y) \sqrt{|y|}$ is not differentiable at $0$. No diffeomorphism can do better. If $k$ is a diffeomorphism near $0$ with $k(0) = 0$ and $k \circ f = g \circ k$, the chain rule at $0$ gives $k'(0)/2 = k'(0)/4$, so $k'(0) = 0$.

The same argument works in any dimension. If $k$ is a $C^1$ diffeomorphism with $k(p) = q$ and $k \circ f = g \circ k$, then $Dk(p) \, Df(p) = Dg(q) \, Dk(p)$, so $Df(p)$ and $Dg(q)$ are similar matrices. A homeomorphism keeps only the dimensions of the stable and unstable subspaces and, for maps, whether $A$ keeps or reverses the orientation on each of them. @exr:hgr-classify works this out for linear maps.

So the question is whether $f$ is conjugate to $Df(p)$ itself by a smooth map. Here a new obstruction appears.

## Resonance

::: definition def:hgr-resonance (Resonant eigenvalues)
Let $\lambda_1, \ldots, \lambda_n$ be the eigenvalues of a matrix $A$, listed with multiplicity. A *resonance of order $m$* is a relation
$$ \lambda_i = \lambda_1^{m_1} \lambda_2^{m_2} \cdots \lambda_n^{m_n} , $$ {#eq:hgr-resonance}
with integers $m_j \ge 0$ and $m_1 + \cdots + m_n = m \ge 2$. The eigenvalues are **resonant eigenvalues** if there is a resonance of some order.
:::

The eigenvalues $2$ and $4$ are resonant, since $4 = 2^2$. The eigenvalues $\frac12$ and $3$ satisfy no resonance: every product $2^{-m_1} 3^{m_2}$ with $m_1 + m_2 \ge 2$ differs from $\frac12$ and from $3$, by unique factorization. A resonance is what lets a quadratic term in $f$ survive every polynomial change of coordinates, as the next proposition shows.

::: proposition prop:hgr-no-c2 (A resonant map without a $C^2$ linearization)
Let $f(x, y) = (2x, \, 4y + x^2)$ and $A = \operatorname{diag}(2, 4)$.

1. The map $h(x, y) = (x, \, y + g(x))$ with $g(x) = -\dfrac{x^2 \log|x|}{4 \log 2}$ and $g(0) = 0$ is a $C^1$ diffeomorphism of the plane with $h \circ f = A \circ h$.
2. No $C^2$ diffeomorphism $k$ defined near $0$ with $k(0) = 0$ satisfies $k \circ f = A \circ k$ near $0$.
:::

::: proof
1. The equation $h \circ f = A \circ h$ says $4y + x^2 + g(2x) = 4y + 4g(x)$, that is $g(2x) = 4g(x) - x^2$. With $c = -1/(4 \log 2)$,
$$ g(2x) = 4 c x^2 (\log 2 + \log|x|) = 4 g(x) + 4 c \log 2 \cdot x^2 = 4 g(x) - x^2 . $$
For $x \ne 0$, $g'(x) = c (2x \log|x| + x)$, which tends to $0$ as $x \to 0$. And $(g(x) - g(0))/x = c x \log|x| \to 0$, so $g'(0) = 0$ and $g$ is $C^1$. The map $h$ has the $C^1$ inverse $(x, y) \mapsto (x, y - g(x))$.

2. Suppose $k$ is such a map. Taylor's theorem writes $k(z) = Lz + Q(z) + o(|z|^2)$ with $L = Dk(0)$ invertible and $Q$ a quadratic map. The terms of first order in $k \circ f = A \circ k$ give $LA = AL$. Since $A$ is diagonal with distinct entries, $L = \operatorname{diag}(a, d)$ with $a d \ne 0$. The terms of second order give
$$ L \begin{pmatrix} 0 \\ x^2 \end{pmatrix} + Q(2x, 4y) = A \, Q(x, y) . $$
Write the second component of $Q$ as $\alpha x^2 + \beta x y + \gamma y^2$. The second component of the equation is $d x^2 + 4 \alpha x^2 + 8 \beta x y + 16 \gamma y^2 = 4 \alpha x^2 + 4 \beta x y + 4 \gamma y^2$. The coefficients of $x^2$ give $d = 0$, a contradiction.
:::

The second part shows where the resonance enters. The coefficient $\alpha$ of the change of coordinates is multiplied by $2^2$ on the left, from $Q(Ax)$, and by $4$ on the right, from $AQ$. These two numbers are equal because $4 = 2^2$, so $\alpha$ cancels and cannot absorb the term $d x^2$. Without the resonance, $\alpha$ could be solved for. @fig:hgr-resonance draws the conjugacies of this section.

::: figure fig:hgr-resonance {fig=n10-hgr-resonance panels=2 width=1.0}
(a) The conjugacy $h(x) = x|x|$ from $x/2$ to $x/4$, whose slope at $0$ is $0$. (b) For the resonant map $f(x, y) = (2x, 4y + x^2)$, the curves $y = c + x^2 \log_2|x| / 4$ that the $C^1$ conjugacy of @prop:hgr-no-c2 sends to the lines $y = c$. They curve at $0$ like $x^2 \log|x|$, which has no second derivative there.
:::

## Smooth linearization

When the eigenvalues are not resonant, every polynomial term can be removed in turn, and Sternberg showed that for smooth maps the result converges to a smooth conjugacy [@sternberg1957].

::: theorem thm:hgr-sternberg (Sternberg's theorem for contractions)
Let $f$ be a $C^\infty$ map near a fixed point $p$ such that the eigenvalues of $A = Df(p)$ have $0 < |\lambda_i| < 1$ and are not resonant. Then there is a $C^\infty$ diffeomorphism $k$ near $p$ with $k(p) = 0$ and $k \circ f = A \circ k$.
:::

We do not prove @thm:hgr-sternberg. Sternberg later extended it to every hyperbolic fixed point. In one dimension a resonance would say $\lambda = \lambda^m$ with $m \ge 2$, which is impossible for $0 < |\lambda| < 1$. @sec:hgr-koenigs proves the one-dimensional case completely, with a formula for the conjugacy.

::: check chk:hgr-not-smooth
1. Find a homeomorphism of $\mathbb{R}$ that conjugates $x \mapsto 2x$ to $x \mapsto 8x$.
2. Are the eigenvalues $\frac13$ and $\frac19$ resonant? Are $\frac12$ and $\frac13$?
3. Show that $f(x, y) = (2x, 3y + x^2)$ is conjugate to $\operatorname{diag}(2, 3)$ by $h(x, y) = (x, y + c x^2)$ for some $c$.
:::
