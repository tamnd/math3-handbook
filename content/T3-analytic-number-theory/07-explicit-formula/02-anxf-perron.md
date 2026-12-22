---
title: Perron's formula
---

We look for an integral that is $1$ for $n < x$ and $0$ for $n > x$. With $y = \frac xn$ we need a function of $y$ that jumps at $y = 1$. The integral of $\frac{y^s}{s}$ over the vertical segment from $1 - iT$ to $1 + iT$, divided by $2\pi i$, has this property for large $T$. Here are some values.

| $T$ | $y = 0.5$ | $y = 0.9$ | $y = 1$ | $y = 1.1$ | $y = 2$ |
| --- | --- | --- | --- | --- | --- |
| $5$ | $-0.0402$ | $0.2804$ | $0.4372$ | $0.5943$ | $1.1671$ |
| $20$ | $0.0044$ | $-0.0183$ | $0.4841$ | $1.0027$ | $0.9867$ |
| $80$ | $0.0012$ | $-0.0145$ | $0.4960$ | $0.9850$ | $0.9948$ |

The rows tend to $0, 0, \frac12, 1, 1$, and the convergence is slower near $y = 1$ (@fig:anxf-perron-kernel). So let
$$ \delta(y) = 0 \ \text{ for } 0 < y < 1 , \qquad \delta(1) = \tfrac12 , \qquad \delta(y) = 1 \ \text{ for } y > 1 . $$ {#eq:anxf-step}

::: figure fig:anxf-perron-kernel {fig=t3-anxf-perron-kernel width=0.95}
The integral $I(y, T)$ of @eq:anxf-kernel with $b = 1$ against $\log y$ for $T = 5$ (dotted), $T = 20$ (dashed) and $T = 80$ (solid). The gray line is the step $\delta(y)$. The scale of the waves is about $\frac1T$, and their height near the jump does not go to $0$.
:::

::: lemma lem:anxf-perron-kernel (The kernel of Perron's formula)
Let $b > 0$, $T > 0$ and $y > 0$, and let
$$ I(y, T) = \frac{1}{2\pi i} \int_{b - iT}^{b + iT} \frac{y^s}{s} \, ds . $$ {#eq:anxf-kernel}

1. For $y \neq 1$ we have $|I(y, T) - \delta(y)| \le y^b \min\big( 1, \frac{1}{\pi T |\log y|} \big)$.
2. For $y = 1$ we have $I(1, T) = \frac1\pi \arctan \frac Tb$, and $|I(1, T) - \frac12| \le \frac{b}{\pi T}$.
:::

::: proof
*Part 2.* On the segment $s = b + it$ and $\frac1s = \frac{b - it}{b^2 + t^2}$. The odd part cancels, and $\frac{1}{2\pi} \int_{-T}^T \frac{b}{b^2 + t^2} \, dt = \frac1\pi \arctan \frac Tb$. Also $\frac\pi2 - \arctan \frac Tb = \arctan \frac bT \le \frac bT$.

*Part 1, the bound with $T$.* Let $y > 1$. Take the rectangle with the right side on $\sigma = b$, the left side on $\sigma = -U$ and the horizontal sides at the heights $\pm T$. It contains the pole $s = 0$, whose residue is $1 = \delta(y)$. On the left side the integrand is at most $\frac{y^{-U}}{U}$ in absolute value, so this side tends to $0$ for $U \to \infty$. Each horizontal side gives at most
$$ \frac{1}{2\pi} \int_{-\infty}^b \frac{y^\sigma}{T} \, d\sigma = \frac{y^b}{2\pi T \log y} . $$
The two sides together give the claim. For $0 < y < 1$ we take a rectangle to the right of the segment. There is no pole in it, $\delta(y) = 0$, and $y^\sigma$ falls for $\sigma \to \infty$. The estimate is the same.

*Part 1, the bound $y^b$.* The ends of the segment lie on the circle $|s| = R$ with $R = \sqrt{b^2 + T^2}$. Let $y > 1$. Replace the segment by the arc of this circle to the left of $\sigma = b$. Between the two paths there is the pole $s = 0$, which gives $1$. On the arc $|y^s| \le y^b$ and $\frac{1}{|s|} = \frac1R$, and its length is at most $2\pi R$. So the integral over the arc is at most $y^b$ after the division by $2\pi$. For $0 < y < 1$ take the arc to the right. There $|y^s| \le y^b$ again, and there is no pole.
:::

::: pitfall pit:anxf-principal-value (The integral over the whole line)
The integral of $\frac{y^s}{s}$ over the line $\sigma = b$ does not converge absolutely, because $\int \frac{dt}{|b + it|}$ diverges. For $y = 1$ even the two halves of the line diverge: the imaginary part of $\frac{1}{b + it}$ is $\frac{-t}{b^2 + t^2}$. The integral has a value only as the limit over the symmetric segments from $b - iT$ to $b + iT$. In this chapter $\int_{b - i\infty}^{b + i\infty}$ means this limit.
:::

## The formula with an error

For a sequence $a_n$ and a real $x > 0$ let
$$ A_0(x) = \sum_{n < x} a_n + \tfrac12 a_x , $$ {#eq:anxf-half-sum}
where $a_x = 0$ if $x$ is not an integer. So a jump at $x$ counts one half. If $a_n = \Lambda(n)$, we write $\psi_0(x)$ for this sum.

::: theorem thm:anxf-perron (Perron's formula with an error)
Let $F(s) = \sum a_n n^{-s}$ converge absolutely at $s = b > 0$. For $x > 0$ and $T > 0$
$$ A_0(x) = \frac{1}{2\pi i} \int_{b - iT}^{b + iT} F(s) \, \frac{x^s}{s} \, ds + R , $$ {#eq:anxf-perron}
$$ |R| \le \sum_{n \neq x} |a_n| \Big( \frac xn \Big)^b \min\Big( 1, \frac{1}{\pi T |\log\frac xn|} \Big) + \frac{b \, |a_x|}{\pi T} . $$ {#eq:anxf-perron-error}
If also $b \le 3$, then with an absolute constant
$$ R = O\Big( \frac{x^b}{T} \sum_{n = 1}^\infty \frac{|a_n|}{n^b} + \sum_{\substack{x/2 < n < 2x \\ n \neq x}} |a_n| \min\Big( 1, \frac{x}{T|x - n|} \Big) + \frac{|a_x|}{T} \Big) . $$ {#eq:anxf-perron-clean}
:::

::: proof
On the segment $|a_n n^{-s}| = |a_n| n^{-b}$, so the series converges uniformly there, and we may integrate term by term. The integral in @eq:anxf-perron is $\sum_n a_n I(\frac xn, T)$. By definition $A_0(x) = \sum_n a_n \delta(\frac xn)$. Now @lem:anxf-perron-kernel with $y = \frac xn$ gives @eq:anxf-perron-error.

For the second bound let first $n \le \frac x2$ or $n \ge 2x$. Then $|\log\frac xn| \ge \log 2$, and these terms are at most $\frac{x^b}{\pi T \log 2} \cdot \frac{|a_n|}{n^b}$. Now let $\frac x2 < n < 2x$ and $n \neq x$. Then $(\frac xn)^b \le 2^b \le 8$. By the mean value theorem $|\log x - \log n| = \frac{|x - n|}{u}$ with a number $u$ between $x$ and $n$, so $u < 2x$. The minimum is at most $\min\big( 1, \frac{2x}{\pi T |x - n|} \big)$, and $\frac2\pi < 1$. The last term is at most $\frac{3 |a_x|}{\pi T}$.
:::

For fixed $x$ and $T \to \infty$ each term of @eq:anxf-perron-error tends to $0$, and it is at most $|a_n| (\frac xn)^b$. The sum of these bounds converges, so $R \to 0$. This gives **Perron's formula**
$$ A_0(x) = \frac{1}{2\pi i} \int_{b - i\infty}^{b + i\infty} F(s) \, \frac{x^s}{s} \, ds . $$ {#eq:anxf-perron-limit}

The error has a natural reading. A segment of height $T$ sees the numbers $n$ near $x$ only with the sharpness $\frac xT$. If $n$ is nearer to $x$ than this, then the integral cannot say on which side it is.

::: example ex:anxf-psi-perron (The error for the sum of Λ)
Let $a_n = \Lambda(n)$, $x \ge 2$ and $T > 0$. Let $\langle x \rangle$ be the distance from $x$ to the nearest prime power other than $x$ itself. For example $\langle 97 \rangle = 4$, because of the prime $101$, and $\langle 100.5 \rangle = 0.5$. We choose $b = 1 + \frac{1}{\log x}$, so $b < 3$ and $x^b = ex$. We claim that
$$ \psi_0(x) = \frac{1}{2\pi i} \int_{b - iT}^{b + iT} -\frac{\zeta'}{\zeta}(s) \, \frac{x^s}{s} \, ds + O\Big( \frac{x \log^2 x}{T} + \log x \, \min\Big( 1, \frac{x}{T \langle x \rangle} \Big) \Big) $$ {#eq:anxf-psi-perron}
with an absolute constant. The first sum in @eq:anxf-perron-clean is $-\frac{\zeta'}{\zeta}(b) = O\big( \frac{1}{b - 1} \big) = O(\log x)$, because $\frac{\zeta'}{\zeta}$ has a simple pole at $1$. So the first term is $O\big( \frac{x \log x}{T} \big)$.

In the second sum $\Lambda(n) \le \log 2x \le 2 \log x$. Let $n_1$ be the greatest prime power below $x$. Its term is at most $2 \log x \min\big( 1, \frac{x}{T \langle x \rangle} \big)$. The other prime powers below $x$ have distances from $x$ of at least $1, 2, 3, \dots$, since $x - n > n_1 - n$. They give at most $2 \log x \cdot \frac xT \sum_{j \le x} \frac1j = O\big( \frac{x \log^2 x}{T} \big)$. The numbers above $x$ are treated in the same way.
:::

## A smooth weight

Perron's formula converges badly because the sum $\sum_{n \le x} a_n$ stops with a jump. Now replace the jump by a smooth weight $w(n)$.

::: proposition prop:anxf-mellin-inversion (Mellin inversion for a smooth weight)
Let $0 < A < B$, and let $w \colon (0, \infty) \to \mathbb{C}$ be of class $C^2$ with $w(u) = 0$ outside $[A, B]$. Let
$$ W(s) = \int_0^\infty w(u) \, u^{s - 1} \, du , \qquad C(\sigma) = \int_A^B |w''(u)| \, u^{\sigma + 1} \, du . $$ {#eq:anxf-mellin}

1. $W$ is entire, and $|W(s)| \le \frac{C(\sigma)}{|s (s + 1)|}$ for $s \neq 0, -1$.
2. For every real $c$ and every $u > 0$
$$ w(u) = \frac{1}{2\pi i} \int_{c - i\infty}^{c + i\infty} W(s) \, u^{-s} \, ds , $$ {#eq:anxf-mellin-inversion}
and the integral converges absolutely.
3. If $F(s) = \sum a_n n^{-s}$ converges absolutely at $s = c$, then
$$ \sum_{n = 1}^\infty a_n w(n) = \frac{1}{2\pi i} \int_{c - i\infty}^{c + i\infty} F(s) \, W(s) \, ds . $$ {#eq:anxf-smooth-perron}
:::

::: proof
We use only the kernel $I(y, T)$, and no theorem on Fourier integrals.

*Part 1.* The integral over $[A, B]$ of a function that is continuous in $(u, s)$ and entire in $s$ is entire (@prop:cif-integral-holomorphic). The function $w$ and its derivatives are $0$ at $A$ and $B$. Two integrations by parts give
$$ s \, W(s) = - \int_A^B w'(u) \, u^s \, du , \qquad s (s + 1) \, W(s) = \int_A^B w''(u) \, u^{s + 1} \, du . $$ {#eq:anxf-mellin-parts}

*Part 2 for $c > 0$.* We put the first formula of @eq:anxf-mellin-parts into the integral over the segment from $c - iT$ to $c + iT$. The integrand is continuous on a rectangle, so we may exchange the two integrals:
$$ \frac{1}{2\pi i} \int_{c - iT}^{c + iT} W(s) \, u^{-s} \, ds = - \int_A^B w'(v) \, I\Big( \frac vu, T \Big) \, dv \qquad \text{with } b = c . $$
Let $T \to \infty$. Outside a small interval $|v - u| < \varepsilon$ the kernel tends uniformly to $\delta(\frac vu)$. Inside it the kernel is bounded by @lem:anxf-perron-kernel, so this part is $O(\varepsilon)$. Hence the limit is $-\int w'(v) \, \delta(\frac vu) \, dv$. This is the integral of $-w'$ over the part of $[A, B]$ to the right of $u$, and its value is $w(u)$.

*Part 2 for all $c$.* The function $W(s) u^{-s}$ is entire. The integrals over the lines $\sigma = c$ and $\sigma = c'$ differ by the limit of two horizontal segments at the heights $\pm T$. By part 1 these are $O(T^{-2})$. Part 1 also gives the absolute convergence, since $W$ is continuous near $t = 0$.

*Part 3.* The sum on the left is finite. Put @eq:anxf-mellin-inversion with $u = n$ into it. On the line $\sigma = c$ the partial sums of $F(s)$ converge uniformly to $F(s)$, and $\int |W(c + it)| \, dt < \infty$. So the sum and the integral can be exchanged.
:::

The function $W(s)$ is the *Mellin transform* of $w$, and @eq:anxf-mellin-inversion is the formula of **Mellin inversion**. For the jump $w(u) = 1$ on $(0, x]$ the transform is $\frac{x^s}{s}$. It falls only like $\frac{1}{|s|}$, and for a weight of class $C^2$ we get $\frac{1}{|s|^2}$. This is the whole difference between a series that converges absolutely and one that does not.

::: check chk:anxf-perron
1. Use @lem:anxf-perron-kernel to bound $|I(2, 80) - 1|$ for $b = 1$. Compare with the table.
2. Which sum do you get from @eq:anxf-perron-limit for $F(s) = \zeta(s)$, $b = 2$ and $x = 7$?
3. Let $w$ be a weight as in @prop:anxf-mellin-inversion. Find the Mellin transform of $w_x(u) = w(\frac ux)$ for $x > 0$.
:::
