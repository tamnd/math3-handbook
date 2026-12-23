---
title: Rouché's theorem
---

To count the zeros of $f$ inside a curve, we can compare $f$ with a simpler function $g$ whose zeros we know. If the two functions are close on the curve, compared with the size of $f$, then they have the same number of zeros inside.

## The theorem

::: theorem thm:argp-rouche (Rouché's theorem) {lean="none: rests on thm:argp-argument-principle"}
Let $U$ be open, and let $f$ and $g$ be holomorphic on $U$. Let $\Gamma$ be a cycle in $U$ with $n(\Gamma, w) = 0$ for each $w \notin U$. If
$$ |f(z) - g(z)| < |f(z)| \qquad \text{for all } z \in \Gamma^* , $$ {#eq:argp-rouche}
then $\sum_a n(\Gamma, a) \, m_a(f) = \sum_a n(\Gamma, a) \, m_a(g)$, where $m_a(f)$ and $m_a(g)$ are the orders of the zeros of $f$ and $g$ at $a$. In particular, if $\gamma$ runs once around a bounded region $D$ with $\bar D \subseteq U$, then $f$ and $g$ have the same number of zeros in $D$.
:::

::: proof
By @eq:argp-rouche, $f(z) \ne 0$ and $g(z) \ne 0$ on $\Gamma^*$. The set $V$ of points of $U$ where $f \ne 0$ and $g \ne 0$ contains $\Gamma^*$, and on $V$ the quotient $h = g/f$ is holomorphic. Dividing @eq:argp-rouche by $|f(z)|$ gives $|1 - h(z)| < 1$ on $\Gamma^*$. So each closed curve of $h \circ \Gamma$ lies in the disc $D(1, 1)$. The set $\mathbb{C} \setminus D(1, 1)$ is connected, unbounded and contains $0$, so $0$ lies in the unbounded component of the complement of the image, and $n(h \circ \Gamma, 0) = 0$ by @thm:cint-index-integer. By @eq:argp-substitution and @eq:argp-log-rules,
$$ \frac{1}{2\pi i} \oint_\Gamma \frac{g'}{g} \, dz - \frac{1}{2\pi i} \oint_\Gamma \frac{f'}{f} \, dz = \frac{1}{2\pi i} \oint_\Gamma \frac{h'}{h} \, dz = n(h \circ \Gamma, 0) = 0 . $$
Let $U_0$ be the union of the components of $U$ that meet $\Gamma^*$. It is open, and neither $f$ nor $g$ is identically $0$ on a component of $U_0$. If $W$ is another component of $U$, its closure is connected and misses $\Gamma^*$, and its boundary points lie outside $U$. So the index is constant on $\bar W$ and $0$ at its boundary points, and $n(\Gamma, w) = 0$ for each $w \notin U_0$. By @thm:argp-argument-principle on $U_0$, both integrals are the sums in the statement.
:::

We call @thm:argp-rouche **Rouché's theorem**. It is often stated with $g = f + h$: if $|h| < |f|$ on the curve, then $f + h$ has as many zeros inside as $f$. The function $h$ is a perturbation that is too small to change the count.

The picture is a walk around a post at $0$. A man walks along $f(\gamma)$, and his dog along $g(\gamma)$ on a leash that is always shorter than the distance from the man to the post. Then the dog goes around the post as many times as the man. @fig:argp-rouche shows such a walk.

::: figure fig:argp-rouche {fig=n5-argp-rouche width=0.5}
The images of the unit circle under $f(z) = z^3 - 3z/10$ (the man) and $g(z) = f(z) + 7/20 + z/4$ (the dog), with the leash from $f(z)$ to $g(z)$ drawn at $40$ points. On the circle $|f| \ge 7/10$ and the leash is at most $3/5$ long, so it never passes $0$. Both curves wind three times about $0$.
:::

## The fundamental theorem of algebra again

Let $p(z) = z^n + c_{n-1} z^{n-1} + \dots + c_0$ with $n \ge 1$. Take $f(z) = z^n$ and $R > \max(1, |c_0| + \dots + |c_{n-1}|)$. On $|z| = R$,
$$ |p(z) - z^n| \le \sum_{k < n} |c_k| R^k \le R^{n-1} \sum_{k < n} |c_k| < R^n = |z^n| . $$
By Rouché's theorem, $p$ has $n$ zeros in $D(0, R)$, as $z^n$ does. This proves the fundamental theorem of algebra a second time (@thm:cif-fta), with the count of the zeros and a bound on their size.

The same comparison gives zeros of polynomials in discs and in annuli. On a circle, pick the term of the polynomial that is largest there, and compare the polynomial with that term.

::: example ex:argp-quintic (Zeros in an annulus)
Let $p(z) = z^5 + 3z + 1$. On $|z| = 1$, compare $p$ with $f(z) = 3z$. Then $|p - f| = |z^5 + 1| \le 2 < 3 = |f|$, so $p$ has one zero in the unit disc, as $3z$ does. On $|z| = 2$, compare with $z^5$: $|3z + 1| \le 7 < 32$, so $p$ has five zeros in $D(0, 2)$. No zero lies on the circle $|z| = 1$. So four zeros lie in the annulus $1 < |z| < 2$. @fig:argp-annulus shows them.
:::

::: figure fig:argp-annulus {fig=n5-argp-annulus width=0.45}
The zeros of $z^5 + 3z + 1$ and the circles $|z| = 1$ and $|z| = 2$ of the Rouché count. One zero, near $-0.33$, lies in the unit disc, and four lie in the shaded annulus, with moduli $1.26$ and $1.37$.
:::

## Zeros depend continuously on the coefficients

::: corollary cor:argp-roots-continuous (Roots move continuously) {lean="none: rests on thm:argp-rouche"}
Let $p$ be a polynomial of degree $n$ with a zero of order $m$ at $a$, and let $\varepsilon > 0$ be less than the distance from $a$ to the other zeros of $p$. Then there is $\eta > 0$ such that every polynomial $q$ of degree at most $n$ whose coefficients differ from those of $p$ by less than $\eta$ has exactly $m$ zeros in $D(a, \varepsilon)$.
:::

::: proof
The circle $C(a, \varepsilon)$ contains no zero of $p$, so $\delta = \min_{|z - a| = \varepsilon} |p(z)| > 0$. Let $\rho = |a| + \varepsilon$. If each coefficient of $q - p$ has modulus less than $\eta$, then on the circle $|q(z) - p(z)| < \eta (1 + \rho + \dots + \rho^n)$. Choose $\eta$ with $\eta (1 + \rho + \dots + \rho^n) \le \delta$. Then $|q - p| < |p|$ on the circle, and $q$ has $m$ zeros in $D(a, \varepsilon)$ by @thm:argp-rouche.
:::

A double zero can split into two simple zeros under a small change, as $z^2 - \eta$ shows, but the two stay close to the old zero. They move continuously, but not smoothly: $\pm \sqrt{\eta}$ moves faster than $\eta$.

::: check chk:argp-rouche
1. Show that $z^4 + 6z + 3$ has one zero in the unit disc and four in $D(0, 2)$.
2. How many zeros does $z^6 - 5z^4 + z - 1$ have in the unit disc?
3. On the unit circle, does @eq:argp-rouche hold for $f(z) = z$ and $g(z) = 2z$? Does it hold with the roles of $f$ and $g$ exchanged?
:::
