---
title: The fundamental theorem of algebra
---

The real polynomial $x^2 + 1$ has no real root. The complex numbers were made to give it one, the number $i$. A new question follows. Do we need a new kind of number again for $z^2 = i$, or for $z^5 + z + 1 = 0$? Chapter 10 showed that $z^n = w$ always has solutions in $\mathbb{C}$. The answer is the same for all polynomials.

::: theorem thm:fta-fundamental (Fundamental theorem of algebra)
Every polynomial of degree $n \ge 1$ with complex coefficients has at least one complex root.
:::

This statement is the **fundamental theorem of algebra**. Section 3 explains why it is true, with a picture of circles and their images. That explanation uses two facts about continuous functions, and later volumes prove them. Gauss published a complete proof in 1816 (see the notes).

::: lean thm:fta-fundamental
:::

The theorem gives one root. The factor theorem then gives all of them.

::: corollary cor:fta-linear-factors (Factors of degree one)
Let $p$ be a polynomial of degree $n \ge 1$ with complex coefficients and the leading coefficient $a_n$. Then there are complex numbers $z_1, z_2, \dots, z_n$, not always different, with
$$ p(z) = a_n\,(z - z_1)(z - z_2) \cdots (z - z_n). $$ {#eq:fta-linear-factors}
The roots of $p$ are the numbers $z_1, \dots, z_n$, and no other numbers.
:::

::: proof
We use induction on $n$. For $n = 1$, $a_1 z + a_0 = a_1\left(z - \left(-\frac{a_0}{a_1}\right)\right)$. Let $n \ge 2$. By @thm:fta-fundamental, $p$ has a root $z_1$, and by @thm:fta-factor, $p(z) = (z - z_1)\,q(z)$, where $q$ has degree $n - 1$ and the leading coefficient $a_n$. By the induction hypothesis, $q(z) = a_n(z - z_2) \cdots (z - z_n)$. For the last claim, put $z = c$ in @eq:fta-linear-factors. The product is $0$ exactly when one factor $c - z_j$ is $0$.
:::

::: lean cor:fta-linear-factors
:::

A number can appear more than once in the list $z_1, \dots, z_n$. For example, $z^3 - 3z + 2 = (z - 1)^2(z + 2)$. The number of times that $c$ appears is the [multiplicity]{.idx} of the root $c$. Here $1$ is a root of multiplicity $2$, and $-2$ is a root of multiplicity $1$. If we count each root as many times as its multiplicity, a polynomial of degree $n$ has exactly $n$ roots.

::: example ex:fta-z4-minus-1
The roots of $z^4 - 1$ are the fourth roots of unity $1, i, -1, -i$. So
$$ z^4 - 1 = (z - 1)(z - i)(z + 1)(z + i). $$
In the same way $z^n - 1 = (z - 1)(z - \omega)(z - \omega^2) \cdots (z - \omega^{n - 1})$ for every $n \ge 1$.
:::

The factors also show the size of $p(z)$. Take the modulus of both sides of @eq:fta-linear-factors:
$$ |p(z)| = |a_n|\,|z - z_1|\,|z - z_2| \cdots |z - z_n|. $$ {#eq:fta-distances}
Each $|z - z_j|$ is the distance from $z$ to the root $z_j$. So $|p(z)|$ is $|a_n|$ times the product of the distances from $z$ to the roots (@fig:fta-product). It is $0$ exactly at the roots, and it is small near a root.

::: figure fig:fta-product {fig=s23-fta-product width=0.5}
For $p(z) = z^3 - z + 1$ and $z = 1 + i$, the product $d_1 d_2 d_3$ of the distances to the three roots is $|p(1 + i)| = |-2 + i| = \sqrt{5}$.
:::

## Polynomials with real coefficients

A polynomial with real coefficients is also a polynomial with complex coefficients, so it has $n$ complex roots. These roots have a symmetry.

::: theorem thm:fta-conjugate-roots (Conjugate roots)
Let $p$ be a polynomial with real coefficients. If $c$ is a root of $p$, then $\overline{c}$ is also a root of $p$.
:::

::: proof
The conjugate of a sum is the sum of the conjugates, and the conjugate of a product is the product of the conjugates (Chapter 6, @prop:cx-conj-rules). A real number $a$ has $\overline{a} = a$. So
$$ \overline{p(c)} = \overline{a_n}\,\overline{c}^{\,n} + \dots + \overline{a_1}\,\overline{c} + \overline{a_0} = a_n\,\overline{c}^{\,n} + \dots + a_1\,\overline{c} + a_0 = p(\overline{c}). $$
If $p(c) = 0$, then $p(\overline{c}) = \overline{0} = 0$.
:::

::: lean thm:fta-conjugate-roots
:::

The roots of a real polynomial are thus symmetric in the real axis. Panel (a) of @fig:fta-conjugate shows the five roots of $z^5 + z + 1$. Two of them are the cube roots of unity $\omega$ and $\overline{\omega}$, since $z^5 + z + 1 = (z^2 + z + 1)(z^3 - z^2 + 1)$.

::: figure fig:fta-conjugate {fig=s23-fta-conjugate width=0.8}
(a) The roots of $z^5 + z + 1$ come in conjugate pairs, plus one real root. (b) The roots of $z^3 - i$ are $-i$ and $\pm\frac{\sqrt{3}}{2} + \frac{1}{2}\,i$. The conjugate $i$ of the root $-i$ is not a root.
:::

::: pitfall pit:fta-real-coefficients (The coefficients must be real)
@thm:fta-conjugate-roots needs real coefficients. The polynomial $z - i$ has the root $i$, but not the root $-i$. Panel (b) of @fig:fta-conjugate shows $z^3 - i$: the root $-i$ is there, but its conjugate is not. Before you use conjugate roots, check that all coefficients are real.
:::

For a pair of conjugate roots $c$ and $\overline{c}$ the product of the two factors is real:
$$ (z - c)(z - \overline{c}) = z^2 - (c + \overline{c})\,z + c\,\overline{c} = z^2 - 2\operatorname{Re} c \; z + |c|^2. $$ {#eq:fta-real-quadratic}
This gives a factorization with real numbers only.

::: corollary cor:fta-real-factors (Real factors)
Every polynomial of degree $n \ge 1$ with real coefficients is a product of a real number, real factors $x - r$, and real factors $x^2 + bx + d$ with $b^2 - 4d < 0$.
:::

::: proof
We use induction on $n$. If $p$ has a real root $r$, then $p(x) = (x - r)\,q(x)$. The division in the proof of @thm:fta-factor uses only the coefficients of $p$ and the number $r$, so $q$ has real coefficients. Otherwise $p$ has a root $c$ that is not real, by @thm:fta-fundamental, and $\overline{c} \ne c$ is a root too. By @thm:fta-factor twice, $p(x) = (x - c)(x - \overline{c})\,q(x)$, and the product of the first two factors is the real quadratic $s(x)$ of @eq:fta-real-quadratic. It has no real root, so $b^2 - 4d < 0$. Now $q$ has real coefficients too. Indeed, let $\overline{q}$ be the polynomial whose coefficients are the conjugates of those of $q$. Then $s\,\overline{q} = \overline{p} = p = s\,q$, so $s\,(q - \overline{q})$ is the zero polynomial. If $q - \overline{q}$ were not zero, the product would have a leading coefficient that is not $0$. So $q = \overline{q}$. Apply the induction hypothesis to $q$.
:::

::: lean cor:fta-real-factors
:::

::: example ex:fta-leibniz
Factor $x^4 + 1$ into real factors.

The roots of $z^4 = -1$ are $\frac{\sqrt{2}}{2} \pm \frac{\sqrt{2}}{2}\,i$ and $-\frac{\sqrt{2}}{2} \pm \frac{\sqrt{2}}{2}\,i$. For the first pair, $2\operatorname{Re} c = \sqrt{2}$ and $|c|^2 = 1$. For the second pair, $2\operatorname{Re} c = -\sqrt{2}$ and $|c|^2 = 1$. By @eq:fta-real-quadratic,
$$ x^4 + 1 = \left(x^2 - \sqrt{2}\,x + 1\right)\left(x^2 + \sqrt{2}\,x + 1\right). $$
Check: the product is $(x^2 + 1)^2 - 2x^2 = x^4 + 1$. @fig:fta-real-factors shows the two pairs.
:::

::: figure fig:fta-real-factors {fig=s23-fta-real-factors width=0.55}
The four roots of $x^4 + 1$. Each conjugate pair gives one real quadratic factor.
:::

The quadratic factors have even degree. So a real polynomial of odd degree must have a factor $x - r$.

::: corollary cor:fta-odd-degree (Odd degree)
Every polynomial of odd degree with real coefficients has at least one real root.
:::

::: proof
In @cor:fta-real-factors, the degree of $p$ is the number of factors $x - r$ plus twice the number of quadratic factors. If the degree is odd, the number of factors $x - r$ is odd, so it is at least $1$, and $r$ is a real root.
:::

::: lean cor:fta-odd-degree
:::

The real graph also shows this: for odd degree and $a_n > 0$, $p(x)$ is negative for large negative $x$ and positive for large positive $x$, so the graph crosses the $x$-axis. Panel (a) of @fig:fta-opening is an example. For even degree there is no such rule: $x^4 + 1$ has no real root.

::: check chk:fta-fundamental
1. A polynomial with real coefficients has the roots $3$ and $2 - i$. Name one more root.
2. Factor $z^2 + 2z + 5$ into factors of degree $1$, and $x^3 - 8$ into real factors.
3. Can a polynomial of degree $3$ with real coefficients have exactly two real roots, of multiplicity $1$ each? Explain.
:::
