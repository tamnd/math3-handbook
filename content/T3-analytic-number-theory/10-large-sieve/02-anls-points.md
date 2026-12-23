---
title: Well-spaced points
---

Let $\delta > 0$. The real numbers $\alpha_1, \dots, \alpha_R$ are **well-spaced points** with the distance $\delta$ if
$$ \lVert \alpha_r - \alpha_s \rVert \ge \delta \quad\text{for } r \ne s . $$ {#eq:anls-spaced}
This is a distance on the circle. The points $0.05$ and $0.95$ have the distance $0.1$ and not $0.9$. If $R \ge 2$, then the $R$ arcs between neighbours have the total length 1, so $R\delta \le 1$ and $\delta \le \frac12$. For $R = 1$ there is no condition, and then we permit every $\delta$ with $0 < \delta \le 1$.

The main example is the set of all fractions $\frac aq$ with $1 \le a \le q \le Q$ and $\gcd(a, q) = 1$ (@fig:anls-farey). It is far from evenly spaced: near 0 and near $\frac12$ there are wide gaps, because a fraction with a small denominator keeps the others away.

::: figure fig:anls-farey {fig=t3-anls-farey width=0.62}
The 32 fractions with denominators up to 10 on a circle of length 1. A larger dot has a smaller denominator. The least distance is $\frac19 - \frac1{10} = \frac1{90}$.
:::

## A value and a mean

How can a value at a point be bounded by a mean over an interval? For a function that changes slowly this is possible, and the price is a mean of the derivative.

::: lemma lem:anls-gallagher (Gallagher's inequality)
Let $\delta > 0$ and let $I = [u - \frac\delta2, u + \frac\delta2]$. If $f \colon I \to \mathbb C$ has a continuous derivative, then
$$ |f(u)| \le \frac1\delta \int_I |f(x)| \, dx + \frac12 \int_I |f'(x)| \, dx . $$ {#eq:anls-gallagher}
:::

::: proof
For $x \in I$ we have $f(u) = f(x) + \int_x^u f'(t) \, dt$. Take the mean over $x \in I$. The first term gives at most $\frac1\delta \int_I |f|$. In the second term a point $t < u$ counts only for $x \in [u - \frac\delta2, t]$, and a point $t > u$ only for $x \in [t, u + \frac\delta2]$. These $x$ have a total length of at most $\frac\delta2$. After the division by $\delta$, the weight of $|f'(t)|$ is at most $\frac12$.
:::

::: figure fig:anls-gallagher {fig=t3-anls-gallagher width=0.9}
Gallagher's inequality for $f(x) = |S(x)|^2$ near a peak. The dot is the value $f(u)$. The dashed line is the mean of $f$ over the interval $I$ of length $\delta$, and the arrow is the part that the derivative has to pay.
:::

@fig:anls-gallagher shows the two parts. A long interval makes the first term small and the second one large. With this lemma the large sieve inequality takes a few lines [@gallagher1967].

::: proposition prop:anls-weak (A first large sieve inequality)
Let $\alpha_1, \dots, \alpha_R$ be well-spaced points with the distance $\delta$. Then
$$ \sum_{r = 1}^R |S(\alpha_r)|^2 \le \Big(\pi N + \frac1\delta\Big) \sum_{n = M + 1}^{M + N} |a_n|^2 . $$
:::

::: proof
First we centre the frequencies. Let $k = M + \lceil \frac N2 \rceil$ and $T(\alpha) = e(-k\alpha) S(\alpha)$. Then $|T(\alpha)| = |S(\alpha)|$, and $T$ is a sum of terms $a_n e((n - k)\alpha)$ with $|n - k| \le \frac N2$.

Apply @lem:anls-gallagher to $f = T^2$ at each point $\alpha_r$, with the interval $I_r$ of length $\delta$ around $\alpha_r$:
$$ |S(\alpha_r)|^2 \le \frac1\delta \int_{I_r} |T|^2 \, d\alpha + \int_{I_r} |T \, T'| \, d\alpha . $$
Modulo 1 two of these intervals have at most end points in common, by @eq:anls-spaced. For $R = 1$ the one interval has a length of at most 1. Since $T$ has the period 1, the sum over $r$ is at most
$$ \frac1\delta \int_0^1 |T|^2 \, d\alpha + \int_0^1 |T \, T'| \, d\alpha . $$
By @eq:anls-parseval the first integral is $\sum |a_n|^2$. The derivative $T'$ has the coefficients $2\pi i (n - k) a_n$, so $\int_0^1 |T'|^2 \, d\alpha \le (\pi N)^2 \sum |a_n|^2$. The inequality of Cauchy and Schwarz holds for integrals of continuous functions, as a limit of sums. It bounds the second integral by $\pi N \sum |a_n|^2$.
:::

Without the shift by $k$ the frequencies could be as large as $M + N$, and the bound would depend on $M$. For the 32 fractions and $N = 100$ we get $100\pi + 90 = 404.2$ in place of 3200. The factor $\pi$ is a defect of the method, and the next section removes it.

## A matrix and its transpose

Write $c_{rn} = e(n\alpha_r)$. The left side of @eq:anls-ls is a sum over the rows of the matrix $(c_{rn})$. We may exchange rows and columns.

::: lemma lem:anls-duality (Duality)
Let $(c_{rn})$ be a complex matrix with $R$ rows and $N$ columns, and let $\Delta \ge 0$. The following two statements are equivalent.

1. For all complex $a_1, \dots, a_N$ we have $\sum_r \big| \sum_n c_{rn} a_n \big|^2 \le \Delta \sum_n |a_n|^2$.
2. For all complex $b_1, \dots, b_R$ we have $\sum_n \big| \sum_r c_{rn} b_r \big|^2 \le \Delta \sum_r |b_r|^2$.
:::

::: proof
Assume 1, and let $b_1, \dots, b_R$ be given. Put $a_n = \overline{\sum_r c_{rn} b_r}$, and let $E = \sum_n |a_n|^2$ be the left side of 2. Then
$$ E = \sum_n a_n \sum_r c_{rn} b_r = \sum_r b_r \sum_n c_{rn} a_n \le \Big(\sum_r |b_r|^2\Big)^{1/2} \Big(\sum_r \Big|\sum_n c_{rn} a_n\Big|^2\Big)^{1/2} $$
by the inequality of Cauchy and Schwarz. By 1 the last factor is at most $(\Delta E)^{1/2}$. So $E^2 \le \Delta E \sum_r |b_r|^2$, and 2 follows after a division by $E$ if $E > 0$. For $E = 0$ statement 2 holds. The other direction is the same statement for the transposed matrix.
:::

::: example
For $N = 4$ and the points $0$ and $\frac12$ the matrix has the rows $(1, 1, 1, 1)$ and $(-1, 1, -1, 1)$. The dual side is
$$ 2|b_1 - b_2|^2 + 2|b_1 + b_2|^2 = 4\big(|b_1|^2 + |b_2|^2\big) . $$
It is an equality for all $b_1$ and $b_2$. So the constant 4 of Section 10.1 needs no inequality at all on this side.
:::

In the dual form the arbitrary numbers belong to the points $\alpha_r$, and the sum over $n$ has no coefficients. It is a geometric series, and we can compute it.

::: check chk:anls-points
1. Which $\delta$ is the best for the points $0.1, 0.35, 0.9$?
2. Use @lem:anls-gallagher for a constant function $f$. Is there equality?
3. In the proof of @prop:anls-weak, where do we use that $T$ has the period 1?
:::
