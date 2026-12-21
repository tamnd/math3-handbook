---
title: Degree
---

The four maps of Section 2.1 take almost every value the same number of times. This section shows that this holds for each nonconstant holomorphic map of compact surfaces, once the preimages are counted with multiplicity.

## Multiplicity

In this section $X$ and $Y$ are Riemann surfaces and $f \colon X \to Y$ is a nonconstant holomorphic map. By the local normal form of Section 1.5, each point $p \in X$ has a chart $z$ with $z(p) = 0$, and $f(p)$ has a chart $w$ with $w(f(p)) = 0$, such that $w \circ f = z^k$ near $p$ for some integer $k \ge 1$.

::: definition def:brc-multiplicity (Multiplicity)
Let $p \in X$, and let $z$ and $w$ be charts at $p$ and $f(p)$ that vanish there. The order $k \ge 1$ of the zero of $w \circ f$ at $p$, written in the chart $z$, is the multiplicity of $f$ at $p$. It is written $e_p$, or $e_p(f)$, and it is also called the **ramification index** of $f$ at $p$.
:::

The order does not depend on the charts. Another chart at $p$ is $\varphi(z)$ with $\varphi(0) = 0$ and $\varphi'(0) \ne 0$, and another chart at $f(p)$ is $\psi(w)$ with $\psi(0) = 0$ and $\psi'(0) \ne 0$. Neither change alters the order of a zero. In the charts of the normal form, $e_p$ is the exponent $k$. Let $f$ be a meromorphic function on $X$, seen as a map to $\mathbb{P}^1$ as in Section 1.5. Then $e_p$ is the order of the zero of $f - f(p)$ at $p$ when $f(p) \ne \infty$, and the order of the pole when $f(p) = \infty$. If $g \colon Y \to Z$ is another nonconstant holomorphic map, the orders of zeros multiply under composition, so
$$ e_p(g \circ f) = e_{f(p)}(g) \, e_p(f) . $$ {#eq:brc-multiplicity-chain}

::: definition def:brc-branch-point (Ramification points and branch points)
A point $p \in X$ with $e_p \ge 2$ is a **ramification point** of $f$, and its image $f(p)$ is a **branch point** of $f$.
:::

In the normal form $w = z^k$, the derivative $k z^{k-1}$ is not $0$ for $z \ne 0$, so each point near $p$ other than $p$ has multiplicity $1$. Thus the ramification points form a closed discrete set, and a compact $X$ has finitely many of them. The map $z \mapsto z^n$ of Section 2.1 has the ramification points $0$ and $\infty$, each with $e = n$. The map $x$ on the surface of $y^2 = x^5 - 1$ has six ramification points with $e = 2$, the map $\wp$ has four, and the projection of the Fermat curve $C_d$ has $d$, each with $e = d$.

## The degree

::: theorem thm:brc-degree (The degree)
Let $X$ and $Y$ be compact Riemann surfaces and let $f \colon X \to Y$ be a nonconstant holomorphic map.

1. For each $q \in Y$ the fibre $f^{-1}(q)$ is finite, and the number
$$ d_q = \sum_{p \in f^{-1}(q)} e_p $$ {#eq:brc-fibre-sum}
does not depend on $q$.
2. If $g \colon Y \to Z$ is a nonconstant holomorphic map to a compact Riemann surface $Z$, then $d(g \circ f) = d(g) \, d(f)$, where $d$ is the number of part 1.
:::

::: proof
1. The fibre $f^{-1}(q)$ is closed, so it is compact. It is discrete by the normal form, since $p$ is the only point near $p$ with $z^k = 0$. So it is finite, say $\{ p_1, \dots, p_r \}$, with $e_{p_i} = k_i$. Take pairwise disjoint open neighbourhoods $U_i$ of $p_i$ with charts $z_i$ in which $f$ is $z_i \mapsto z_i^{k_i}$, for one chart $w$ at $q$ with $w(q) = 0$. Fix $\delta > 0$ small, and shrink $U_i$ to the disc $|z_i| < \delta^{1/k_i}$. Then $f$ maps each $U_i$ onto the set $V_0$ where $|w| < \delta$.

We claim that some neighbourhood $V \subseteq V_0$ of $q$ has $f^{-1}(V) \subseteq U_1 \cup \dots \cup U_r$. If not, there are points $x_m \notin \bigcup U_i$ with $w(f(x_m)) \to 0$. The set $X \setminus \bigcup U_i$ is compact, so a subsequence of $(x_m)$ converges to a point $x$ outside $\bigcup U_i$, and $f(x) = q$ by continuity. This contradicts $f^{-1}(q) \subseteq \bigcup U_i$.

Let $q' \in V$ with $q' \ne q$, and $w(q') = c \ne 0$. In $U_i$ the equation $z_i^{k_i} = c$ has $k_i$ solutions, and $k_i z_i^{k_i - 1} \ne 0$ at each, so each is a point of multiplicity $1$. Since $f^{-1}(q') \subseteq \bigcup U_i$, this gives $d_{q'} = k_1 + \dots + k_r = d_q$. So $q \mapsto d_q$ is locally constant, and it is constant because $Y$ is connected.

2. By part 1 for $f$ and @eq:brc-multiplicity-chain, the fibre of $g \circ f$ over $s \in Z$ gives
$$ \sum_{q \in g^{-1}(s)} \sum_{p \in f^{-1}(q)} e_q(g) \, e_p(f) = \sum_{q \in g^{-1}(s)} e_q(g) \, d(f) = d(g) \, d(f) . $$
:::

::: definition def:brc-degree (Degree)
The number $d_q$ of @thm:brc-degree is the **degree of a holomorphic map** $f$, written $\deg f$.
:::

So $f$ takes each value of $Y$ exactly $\deg f$ times, counted with multiplicity, and it takes the values that are not branch points exactly $\deg f$ times (@fig:brc-fibre-count). Each value is taken, so $f$ is onto, as Section 1.5 showed. For a meromorphic function $f$ on a compact $X$, the fibre over $\infty$ gives $\deg f$ as the number of poles, counted with their orders. The fibre over $0$ gives the number of zeros, so a nonconstant meromorphic function on a compact surface has as many zeros as poles.

::: figure fig:brc-fibre-count {fig=g6-brc-fibre-count width=0.7}
A map of degree $3$, drawn with $X$ above $Y$. Over most points of $Y$ the fibre has three points. Over the branch point $q$ two sheets meet at a point $p$ with $e_p = 2$, and the fibre is $\{ p, p' \}$ with $e_p + e_{p'} = 2 + 1 = 3$.
:::

The maps of Section 2.1 have the degrees $n$, $2$, $2$ and $d$. For the map $x$ on the surface of $y^2 = x^5 - 1$ the fibre over $\infty$ is the one point $\infty_X$, where $x$ has a pole of order $2$. For $\wp$ this is @prop:brc-wp-degree.

::: corollary cor:brc-simple-pole (One simple pole)
Let $X$ be a compact Riemann surface with a meromorphic function $f$ that has exactly one pole, of order $1$. Then $f \colon X \to \mathbb{P}^1$ is a biholomorphic map.
:::

::: proof
The fibre over $\infty$ gives $\deg f = 1$. So each fibre is one point $p$ with $e_p = 1$, and $f$ is a bijection. In the normal form $f$ is $z \mapsto z$ near each point, so the inverse map is holomorphic.
:::

So a compact surface of genus $g \ge 1$ has no meromorphic function with one simple pole, since $\mathbb{P}^1$ has genus $0$. For a torus this is @cor:ell-no-order-one of N5.

## Rational functions

By Chapter 1, the meromorphic functions on $\mathbb{P}^1$ are the rational functions (@thm:laur-rational). We write $f = p/q$ with polynomials $p$ and $q$ without a common root, $q \ne 0$.

::: proposition prop:brc-rational-degree (Degree of a rational function)
Let $f = p/q$ be a nonconstant rational function in lowest terms. Then $f \colon \mathbb{P}^1 \to \mathbb{P}^1$ has degree $\max(\deg p, \deg q)$.
:::

::: proof
Count the fibre over $0$. If $p(a) = 0$ for $a \in \mathbb{C}$, then $q(a) \ne 0$, so $f$ has a zero at $a$ of the same order as $p$. These zeros contribute $\deg p$ in all. At $\infty$, in the chart $u = 1/z$,
$$ f(1/u) = u^{\deg q - \deg p} \, \frac{a_0 + a_1 u + \dots}{b_0 + b_1 u + \dots} , $$
where $a_0$ and $b_0$ are the leading coefficients of $p$ and $q$. So $f$ has a zero of order $\deg q - \deg p$ at $\infty$ if $\deg q > \deg p$, and $f(\infty) \ne 0$ otherwise. The sum is $\deg p + \max(0, \deg q - \deg p) = \max(\deg p, \deg q)$.
:::

The Möbius maps are the rational functions of degree $1$, so they are the automorphisms of $\mathbb{P}^1$, as in Section 1.5.

::: check chk:brc-degree
1. Find the ramification points of $f(z) = z^2 + 1/z^2$ on $\mathbb{P}^1$ and their multiplicities, and check that the fibre over $\infty$ gives $\deg f = 4$.
2. Use @eq:brc-multiplicity-chain to find $e_0$ of $z \mapsto (z^2)^3$, and compare with the degree.
3. Let $f$ be a nonconstant meromorphic function on a torus $\mathbb{C}/\Lambda$. Why does $f$ have at least two poles, counted with order?
:::
