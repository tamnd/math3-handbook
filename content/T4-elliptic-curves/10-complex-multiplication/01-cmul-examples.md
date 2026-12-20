---
title: Curves with extra endomorphisms
---

Every elliptic curve has the endomorphisms $[n]$ for $n \in \mathbb{Z}$. Chapter 9 met a curve with more. On $y^2 = x^3 - x$ the map $[i](x, y) = (-x, iy)$ satisfies $[i]^2 = [-1]$ (@exr:isog-i-squared). So $a + bi \mapsto a + b[i]$ maps the [[gaussian-integer|Gaussian integers]] $\mathbb{Z}[i]$ into $\operatorname{End}(E)$, with $\deg(a + b[i]) = a^2 + b^2$ (@sec:isog-endomorphisms).

## The curve y^2 = x^3 + 1

Let $\omega = (-1 + \sqrt{-3})/2$. Then $\omega^2 + \omega + 1 = 0$ and $\omega^3 = 1$, and $\omega$ is the point $\rho = e^{2\pi i/3}$ of N5, Chapter 13. On the curve $E : y^2 = x^3 + 1$ over $\mathbb{C}$ put
$$ [\omega](x, y) = (\omega x, \ y) , \qquad [\omega](O) = O . $$ {#eq:cmul-omega}
Since $(\omega x)^3 + 1 = x^3 + 1$, the map sends $E$ to itself. It is a rational map with $O \mapsto O$, and its first coordinate $r = \omega x$ has degree 1. So $[\omega]$ is an endomorphism of degree 1, an automorphism, and its cube is the identity.

The three points $P$, $[\omega]P$ and $[\omega]^2P$ add up to $O$. Take $P = (x, y)$ with $x \neq 0$. The line $Y = y$ meets $E$ where $X^3 = y^2 - 1 = x^3$, so at $X = x$, $\omega x$ and $\omega^2 x$. These are the three points, and three points $P$, $Q$, $R$ on a line have $R = P * Q$, so $P + Q + R = O$ by @def:glaw-group. If $x = 0$, then $P = (0, \pm1)$ is fixed by $[\omega]$. The line $Y = \pm1$ meets $E$ only at $P$, three times, so $3P = O$ again. Hence
$$ [\omega]^2 + [\omega] + 1 = 0 \quad \text{in } \operatorname{End}(E) . $$ {#eq:cmul-omega-relation}

So $a + b\omega \mapsto a + b[\omega]$ is a ring homomorphism $\mathbb{Z}[\omega] \to \operatorname{End}(E)$. Part 1 of @thm:isog-endomorphism-classification gives $\alpha^2 - t\alpha + 1 = 0$ for $\alpha = [\omega]$. Subtracting @eq:cmul-omega-relation gives $(1 + t)\alpha = 0$, and $\alpha$ is onto, so $t = -1$. Hence
$$ \deg(a + b[\omega]) = a^2 - ab + b^2 , $$ {#eq:cmul-omega-degree}
the norm of $a + b\omega$. It vanishes only for $a = b = 0$, so the homomorphism is injective.

The endomorphism $1 - [\omega]$ has degree $1 + 1 + 1 = 3$. It is separable in characteristic 0, so its kernel has 3 points by @thm:isog-kernel-degree. These are $O$ and the fixed points $(0, \pm1)$.

## Endomorphisms as multipliers

Over $\mathbb{C}$ both maps are rotations of the torus. By @thm:ctor-j-agree a curve $y^2 = x^3 + ax + b$ over $\mathbb{C}$ is $\mathbb{C}/\Lambda$, with $x = \wp(z)$, $y = \wp'(z)/2$, $g_2(\Lambda) = -4a$ and $g_3(\Lambda) = -4b$. For $y^2 = x^3 + 1$, @exr:cmul-lattice-x3-plus-1 shows that $\omega\Lambda = \Lambda$, and that $\Lambda = c(\mathbb{Z} + \mathbb{Z}\omega)$ for some $c \in \mathbb{C}^\times$.

When $\omega\Lambda = \Lambda$, the substitution $\lambda = \omega\mu$ permutes the terms of the series for $\wp$. So $\wp(\omega z) = \omega^{-2}\wp(z) = \omega\wp(z)$, and then $\wp'(\omega z) = \omega^{-3}\wp'(z) = \wp'(z)$. In coordinates, $z \mapsto \omega z$ is $(x, y) \mapsto (\omega x, y)$, which is $[\omega]$. In the same way the lattice $\varpi(\mathbb{Z} + \mathbb{Z}i)$ of $y^2 = x^3 - x$ (Chapter 8) has $\wp(iz) = -\wp(z)$ and $\wp'(iz) = i\wp'(z)$. So $z \mapsto iz$ is $[i]$.

The same holds for every curve over $\mathbb{C}$. By @thm:ctor-maps the holomorphic maps $\mathbb{C}/\Lambda \to \mathbb{C}/\Lambda$ that fix 0 are the maps $z \mapsto \alpha z$ with $\alpha\Lambda \subseteq \Lambda$. Each of them is given by rational functions, and every endomorphism comes from one of them [@silverman2009, Theorem VI.4.1]. So, as in the proof of part 3 of @thm:isog-endomorphism-classification,
$$ \operatorname{End}(E) \cong R(\Lambda) = \{ \alpha \in \mathbb{C} : \alpha\Lambda \subseteq \Lambda \} , $$ {#eq:cmul-end-lattice}
and the endomorphism $\alpha$ has degree $[\Lambda : \alpha\Lambda] = |\alpha|^2$ by the remark after @thm:ctor-maps and @thm:isog-kernel-degree, since every isogeny is separable in characteristic 0. Since $R(c\Lambda) = R(\Lambda)$, we may take $\Lambda = \Lambda_\tau = \mathbb{Z} + \mathbb{Z}\tau$ with $\tau$ in the upper half plane $\mathbb{H}$.

::: lemma lem:cmul-quadratic-tau (Extra multipliers)
Let $\tau \in \mathbb{H}$. Then $R(\Lambda_\tau) \neq \mathbb{Z}$ if and only if $a\tau^2 + b\tau + c = 0$ for some integers $a, b, c$ with $a \neq 0$. In that case $a\tau \in R(\Lambda_\tau)$.
:::

::: proof
Let $\alpha \in R(\Lambda_\tau)$ with $\alpha \notin \mathbb{Z}$. Then $\alpha = m + n\tau$ and $\alpha\tau = k + l\tau$ with integers $k, l, m, n$. If $n = 0$, then $\alpha = m \in \mathbb{Z}$, so $n \neq 0$. Substituting the first equation in the second gives $n\tau^2 + (m - l)\tau - k = 0$. Conversely, let $a\tau^2 + b\tau + c = 0$ with $a \neq 0$. Then $a\tau \cdot 1 = a\tau$ and $a\tau \cdot \tau = -b\tau - c$ lie in $\Lambda_\tau$. So $a\tau \in R(\Lambda_\tau)$, and $a\tau \notin \mathbb{Z}$ since $\operatorname{Im}(a\tau) \neq 0$.
:::

A $\tau \in \mathbb{H}$ that satisfies such an equation is an *imaginary quadratic* number. Examples are $i$, $\omega$, $\sqrt{-2}$ and $(1 + \sqrt{-7})/2$, a root of $\tau^2 - \tau + 2 = 0$.

::: definition def:cmul-cm (Complex multiplication)
Let $E$ be an elliptic curve over a subfield $K$ of $\mathbb{C}$. Then $E$ has **complex multiplication** when its endomorphism ring over $\mathbb{C}$ is larger than $\mathbb{Z}$. We also call $E$ a CM curve.
:::

By @eq:cmul-end-lattice and @lem:cmul-quadratic-tau, $E$ has complex multiplication exactly when the $\tau$ of its lattice is imaginary quadratic. Then $\operatorname{End}(E)$ is commutative and larger than $\mathbb{Z}$. So by part 2 of @thm:isog-endomorphism-classification it is an order in an imaginary quadratic field, which Section 10.2 defines.

Over $\mathbb{F}_p$ the definition would say nothing, since the Frobenius endomorphism has degree $p$, not a square, and so lies outside $\mathbb{Z}$.

## The opening question

The curves $y^2 = x^3 - x$ and $y^2 = x^3 + 1$ have $j = 1728 = j(i)$ and $j = 0 = j(\omega)$. Section 10.4 finds $j(\sqrt{-2}) = 8000$ and $j((1 + \sqrt{-7})/2) = -3375$, also rational. The chapter asks which j-invariants of CM curves are rational numbers. By @thm:glaw-j-classifies these are the CM curves over $\mathbb{C}$ that have an equation over $\mathbb{Q}$.

The answer has 13 values, one for each order of class number one (@thm:cmul-class-one). Section 10.5 gives it.

::: check chk:cmul-examples
1. Show that $(x, y) \mapsto (-x, -iy)$ is an endomorphism of $y^2 = x^3 - x$, and write it in terms of $[i]$.
2. Find a number $\alpha \notin \mathbb{Z}$ with $\alpha\Lambda_{2i} \subseteq \Lambda_{2i}$.
3. Does $y^2 = x^3 + 1$ over $\mathbb{Q}$ have complex multiplication? Which $\tau \in \mathbb{H}$ gives its lattice up to homothety?
:::
