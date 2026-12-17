---
title: "Link: the uniform law and every distribution"
---

This section proves two facts that P1 used without proof: the uniform probability on $[0, 1]$ exists and is unique, and every distribution function belongs to a probability on the line. It ends with the quantile transform, which builds every such probability from the uniform one. The later chapters do not depend on this section.

## The uniform probability

P1 stated the existence of the uniform probability as @thm:uniform-interval-exists: there is exactly one probability $\mathbb{P}$ on the Borel sets of $[0, 1]$ with $\mathbb{P}([c, d]) = d - c$ for $0 \le c \le d \le 1$. P1 said that N6 proves it. Here is the proof.

*Existence.* The Borel sets of $[0, 1]$ are the Borel sets of $\mathbb{R}$ that lie in $[0, 1]$. Let $\mathbb{P}$ be Lebesgue measure on them. It is a measure by @prop:omeas-borel-measurable, $\mathbb{P}([c, d]) = d - c$ by @thm:omeas-interval, and $\mathbb{P}([0, 1]) = 1$.

*Uniqueness.* Let $\mathbb{Q}$ be a second such probability. Then $\mathbb{Q}(\{c\}) = \mathbb{Q}([c, c]) = 0$, so $\mathbb{Q}((c, d]) = d - c$ as well. Extend $\mathbb{Q}$ to the Borel sets of $\mathbb{R}$ by $\nu(B) = \mathbb{Q}(B \cap [0, 1])$. Then $\nu((a, b]) = m((a, b] \cap [0, 1])$ for all $a < b$, so $\nu$ and the measure $B \mapsto m(B \cap [0, 1])$ agree on the algebra $\mathcal{A}$ of @sec:omeas-extension. Both are finite, so they are equal by @thm:omeas-extension, and $\mathbb{Q} = \mathbb{P}$.

The same argument gives the uniform probability on any interval $[a, b]$, with $\mathbb{P}(B) = m(B)/(b - a)$, and on the unit square, with $\mathbb{P}(B) = m_2(B)$.

## Every distribution function

P1 proved that a distribution function $F$ is increasing, right continuous, and tends to $0$ at $-\infty$ and to $1$ at $\infty$ (@thm:cdf-properties). The converse needs a measure.

::: corollary cor:omeas-cdf-exists
Let $F : \mathbb{R} \to [0, 1]$ be increasing and right continuous, with $F(x) \to 0$ as $x \to -\infty$ and $F(x) \to 1$ as $x \to \infty$. Then there is exactly one probability $\mu$ on the Borel sets of $\mathbb{R}$ with $\mu((-\infty, x]) = F(x)$ for every $x$, namely $\mu = \mu_F$.
:::

::: proof
By @thm:omeas-stieltjes there is a unique Borel measure $\mu_F$ with $\mu_F((a, b]) = F(b) - F(a)$. Let $a \to -\infty$: by continuity from below $\mu_F((-\infty, b]) = F(b) - 0 = F(b)$. Let $b \to \infty$: $\mu_F(\mathbb{R}) = 1$. A probability with $\mu((-\infty, x]) = F(x)$ has $\mu((a, b]) = F(b) - F(a)$, so it is $\mu_F$ by the uniqueness in @thm:omeas-stieltjes.
:::

So a law on the line and its distribution function carry the same information, and any function with the four properties is the distribution function of some law. With @cor:omeas-cdf-exists, P1's statement that a distribution function determines the distribution (@thm:cdf-determines-distribution) has both directions.

## The quantile transform

Lebesgue measure on $(0, 1)$ is enough to build every law on the line. P1 did this with random variables in @thm:inverse-transform. Here is the same fact in terms of measures. Let $G(u) = \inf \{ x : F(x) \ge u \}$ be the quantile function of $F$ (@def:quantile-function), for $0 < u < 1$. @fig:omeas-quantile shows $G$ at work for a law with two smooth parts and a jump.

::: figure fig:omeas-quantile {fig=n6-omeas-quantile width=0.75}
The distribution function $F$ with density $\frac12$ on $[0, 1)$, a jump of $\frac14$ at $1$, and density $\frac14$ on $[2, 3)$. From the heights $u = 0.1, 0.3, 0.6, 0.7, 0.85, 0.95$ the arrows go across to the graph and down to $G(u) = 0.2, 0.6, 1, 1, 2.4, 2.8$. All $u \in (\frac12, \frac34]$ go to the jump at $1$, and no $u$ goes into the flat part $(1, 2)$.
:::

The jump of $F$ at $1$ has height $\frac14$, and the set of $u$ that $G$ sends to $1$ is the interval $(\frac12, \frac34]$, of length $\frac14$. The flat part of $F$ on $[1, 2)$ carries no mass, and $G$ sends no $u$ into $(1, 2)$. So $G$ carries length on $(0, 1)$ to the mass of $\mu_F$.

::: proposition prop:omeas-quantile
Let $F$ be as in @cor:omeas-cdf-exists and let $G$ be its quantile function. For $u \in (0, 1)$ and $x \in \mathbb{R}$,
$$ G(u) \le x \iff u \le F(x). $$ {#eq:omeas-switch}
For every Borel set $B \subseteq \mathbb{R}$ the set $G^{-1}(B) = \{ u \in (0, 1) : G(u) \in B \}$ is a Borel set, and
$$ m(G^{-1}(B)) = \mu_F(B). $$ {#eq:omeas-quantile}
:::

::: proof
If $u \le F(x)$, then $x$ is in the set $\{ y : F(y) \ge u \}$, so its infimum $G(u)$ is at most $x$. Conversely, the set $\{ y : F(y) \ge u \}$ is a half line, since $F$ is increasing, and it contains its left end, since $F$ is right continuous; it is not empty and not all of $\mathbb{R}$, since $0 < u < 1$. So $F(G(u)) \ge u$, and if $G(u) \le x$ then $F(x) \ge F(G(u)) \ge u$.

By @eq:omeas-switch, $G^{-1}((-\infty, x]) = (0, F(x)] \cap (0, 1)$, an interval of length $F(x)$ when $F(x) < 1$, and of length $1$ when $F(x) = 1$. The family of sets $B$ for which $G^{-1}(B)$ is Borel is a $\sigma$-algebra, since preimages commute with complements and countable unions, and it contains the half lines $(-\infty, x]$. So it contains every Borel set. Then $\nu(B) = m(G^{-1}(B))$ is a probability on the Borel sets with $\nu((-\infty, x]) = F(x)$, and $\nu = \mu_F$ by @cor:omeas-cdf-exists.
:::

For the $F$ of @fig:omeas-quantile, @eq:omeas-quantile with $B = \{1\}$ gives $m(G^{-1}(\{1\})) = m((\frac12, \frac34]) = \frac14 = \mu_F(\{1\})$, the jump. Chapter 4 calls $G$ a measurable map and $\mu_F$ the image of Lebesgue measure under $G$; then @prop:omeas-quantile says that every law on $\mathbb{R}$ is an image of the uniform law. In P1's words, $G(U)$ has the distribution function $F$ when $U$ is uniform on $(0, 1)$, which is @thm:inverse-transform.

::: check chk:omeas-link-p1
1. For the uniform probability on $[0, 1]$, find $\mathbb{P}(\mathbb{Q} \cap [0, 1])$ and the probability of the Cantor set.
2. Find the quantile function of $F(x) = 1 - e^{-x}$ for $x \ge 0$, $F = 0$ for $x < 0$, and check @eq:omeas-switch at $u = \frac12$.
3. For the $F$ of @fig:omeas-quantile, find $m(G^{-1}((1, 2)))$ and explain the answer from the graph.
:::
