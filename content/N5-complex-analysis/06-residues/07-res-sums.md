---
title: Sums of series
---

By @ex:res-cot the function $\pi \cot \pi z$ has a simple pole with the residue $1$ at each integer. If $f$ is holomorphic at the integer $n$, the product $\pi \cot(\pi z) f(z)$ has the residue $f(n)$ there, by @prop:res-simple-pole. So a sum $\sum f(n)$ is a sum of residues. If the integrals over large closed curves tend to $0$, the residues at the integers and at the poles of $f$ add up to $0$.

## The squares

Let $C_N$ be the boundary of the square with the vertices $(N + \frac12)(\pm 1 \pm i)$, run counterclockwise, for $N = 1, 2, \dots$. Its sides pass halfway between two integers, and it stays away from all the poles of $\pi \cot \pi z$, as @fig:res-squares shows.

::: figure fig:res-squares {fig=n5-res-squares width=0.55}
The squares $C_1$, $C_2$ and $C_3$ with the vertices $(N + \frac12)(\pm 1 \pm i)$, the poles of $\pi \cot \pi z$ at the integers, and the poles $\pm i$ of $\frac{1}{z^2 + 1}$. On every square $|\cot \pi z| \le \coth \frac{\pi}{2} \approx 1.090$.
:::

::: lemma lem:res-cot-bound (The cotangent on the squares)
For each $N \ge 1$ and $z \in C_N^*$, $|\cot \pi z| \le \coth \frac{\pi}{2} < 2$.
:::

::: proof
On the vertical sides $z = \pm (N + \frac12) + iy$. The cotangent has the period $\pi$ and $\cot(w + \frac{\pi}{2}) = -\tan w$, so $\cot \pi z = -\tan(i\pi y) = -i \tanh \pi y$, whose modulus is less than $1$. On the horizontal sides $z = x + iy$ with $|y| = N + \frac12 \ge \frac12$. With $q = e^{2\pi i z}$ we have $\cot \pi z = i \frac{q + 1}{q - 1}$ and $|q| = e^{-2\pi y}$. For $y \ge \frac12$, $|q| \le e^{-\pi}$ and $|\cot \pi z| \le \frac{1 + e^{-\pi}}{1 - e^{-\pi}} = \coth \frac{\pi}{2}$. For $y \le -\frac12$ the same bound follows with $1/q$ in place of $q$.
:::

::: lean lem:res-cot-bound
:::

## Sums of rational functions

::: theorem thm:res-series-sum (Sums by residues) {lean="none: rests on thm:res-residue-theorem"}
Let $f = P/Q$ be a rational function with $\deg Q \ge \deg P + 2$, and let $a_1, \dots, a_k$ be its poles. Then
$$ \sum_{n \in \mathbb{Z}, \, n \ne a_j} f(n) = -\sum_{j=1}^{k} \operatorname{Res}\big( \pi \cot(\pi z) f(z), a_j \big) , $$ {#eq:res-series-sum}
where the sum on the left runs over the integers that are not poles of $f$, and converges absolutely.
:::

::: proof
For large $|z|$, $|f(z)| \le K/|z|^2$, so the sum converges absolutely by comparison with $\sum 1/n^2$. Let $g(z) = \pi \cot(\pi z) f(z)$. Its poles are the integers and the $a_j$. Take $N$ so large that all $|a_j| < N$. The curve $C_N$ has the index $1$ about the integers $n$ with $|n| \le N$ and about each $a_j$. By @thm:res-residue-theorem,
$$ \oint_{C_N} g(z) \, dz = 2\pi i \Big( \sum_{|n| \le N, \, n \ne a_j} f(n) + \sum_{j=1}^{k} \operatorname{Res}(g, a_j) \Big) . $$
On $C_N$, $|z| \ge N + \frac12$, so $|g| \le 2\pi K/N^2$ by @lem:res-cot-bound. The length of $C_N$ is $4(2N + 1)$, and the integral is at most $\frac{8\pi K (2N + 1)}{N^2} \to 0$. Let $N \to \infty$.
:::

::: example ex:res-sum-squares-plus (The sum of $1/(n^2 + b^2)$)
Let $b > 0$ and $f(z) = \frac{1}{z^2 + b^2}$, with the poles $\pm ib$. By @eq:res-simple-pole and $\cot(iw) = -i \coth w$,
$$ \operatorname{Res}(g, ib) = \frac{\pi \cot(i\pi b)}{2ib} = -\frac{\pi \coth \pi b}{2b} , $$
and the residue at $-ib$ is the same. So
$$ \sum_{n \in \mathbb{Z}} \frac{1}{n^2 + b^2} = \frac{\pi}{b} \coth \pi b . $$ {#eq:res-sum-b}
For $b = 1$ the value is $\pi \coth \pi \approx 3.1533$.
:::

::: proposition prop:res-basel (The sum of the reciprocal squares)
$$ \sum_{n=1}^{\infty} \frac{1}{n^2} = \frac{\pi^2}{6} . $$
:::

::: proof
Apply @thm:res-series-sum to $f(z) = \frac{1}{z^2}$, whose only pole is $0$. By @sec:res-residues the residue of $\frac{\pi \cot \pi z}{z^2}$ at $0$ is $-\frac{\pi^2}{3}$, from @eq:res-cot-series. So $\sum_{n \ne 0} \frac{1}{n^2} = \frac{\pi^2}{3}$, and the terms with $n$ and $-n$ are equal.
:::

::: lean prop:res-basel
:::

@fig:res-basel shows how slowly the series converges. The error after $N$ terms is $\sum_{n > N} \frac{1}{n^2}$, which lies between $\frac{1}{N + 1}$ and $\frac{1}{N}$ by the integral test of N1. The residue computation gives the limit at once.

::: figure fig:res-basel {fig=n5-res-basel width=0.6}
The partial sums $s_N = \sum_{n=1}^{N} \frac{1}{n^2}$ for $N = 1, \dots, 30$, and the limit $\frac{\pi^2}{6} \approx 1.6449$. The error $\frac{\pi^2}{6} - s_N$ is about $\frac1N$: it is $0.0952$ for $N = 10$ and $0.0328$ for $N = 30$.
:::

The same method sums series with a double pole at a point that is not an integer.

::: example ex:res-shifted-squares (The sum of $1/(n + a)^2$)
Let $a$ be a real number that is not an integer, and let $f(z) = \frac{1}{(z + a)^2}$, with a double pole at $-a$. By @eq:res-higher-pole the residue of $\frac{\pi \cot \pi z}{(z + a)^2}$ at $-a$ is the derivative of $\pi \cot \pi z$ at $-a$, which is $-\frac{\pi^2}{\sin^2 \pi a}$. So @thm:res-series-sum gives
$$ \sum_{n \in \mathbb{Z}} \frac{1}{(n + a)^2} = \frac{\pi^2}{\sin^2 \pi a} . $$ {#eq:res-shifted-squares}
For $a = \frac12$ the left side is $4 \sum_{n \in \mathbb{Z}} \frac{1}{(2n + 1)^2} = 8 \sum_{n \ge 0} \frac{1}{(2n + 1)^2}$, and the right side is $\pi^2$. So the odd reciprocal squares add up to $\frac{\pi^2}{8}$, which agrees with @prop:res-basel: the even terms are $\frac14$ of the whole sum, and $\frac34 \cdot \frac{\pi^2}{6} = \frac{\pi^2}{8}$.
:::

Alternating sums use $\frac{\pi}{\sin \pi z}$ in place of $\pi \cot \pi z$. By @ex:res-cot it has the residue $(-1)^n$ at the integer $n$, and it is bounded on the squares $C_N$ in the same way. So $\sum (-1)^n f(n)$ is minus the sum of the residues of $\frac{\pi f(z)}{\sin \pi z}$ at the poles of $f$. The details are in @exr:res-mitrinovic.

The same proof with the function $\frac{\pi}{\sin \pi z}$, which has the residue $(-1)^n$ at $n$, gives alternating sums (@exr:res-mitrinovic). The coefficient of $z^3$ in @eq:res-cot-series gives $\sum 1/n^4 = \pi^4/90$ (@exr:res-zeta-four). Chapter 12 returns to these values as values of the zeta function.

::: check chk:res-sums
1. Compute $\operatorname{Res}\big( \frac{\pi \cot \pi z}{z^2 + 4}, 2i \big)$.
2. Why does the sum in @prop:res-basel leave out $n = 0$?
3. Which coefficient of @eq:res-cot-series gives $\sum_{n=1}^\infty \frac{1}{n^4}$?
:::
