---
title: Gauss sums and character sums
---

The value $e(\frac nq)$ goes once around the circle as $n$ runs modulo $q$. The value $\chi(n)$ jumps on the circle. What happens if we multiply the two and add? For the character modulo $5$ with $\chi(2) = i$ the sum is
$$ e(\tfrac15) + i \, e(\tfrac25) - i \, e(\tfrac35) - e(\tfrac45) = -1.1756 + 1.9021 i , $$
and its absolute value is $2.2361 = \sqrt5$. For the character modulo $4$ the sum is $i - (-i) = 2i$. The size $\sqrt q$ is no accident.

## The size of a Gauss sum

The **Gauss sum of a character** $\chi$ modulo $q$ is
$$ g(\chi) = \sum_{n \bmod q} \chi(n) \, e\Big( \frac nq \Big) . $$ {#eq:anch-gauss-sum-definition}
For the Legendre symbol it is the [[gauss-sum|Gauss sum]] of T1.

::: theorem thm:anch-gauss-sum (Gauss sum of a primitive character)
Let $\chi$ be a primitive character modulo $q \ge 1$. Then for every integer $a$
$$ \sum_{n \bmod q} \chi(n) \, e\Big( \frac{an}{q} \Big) = \overline{\chi(a)} \, g(\chi) , $$ {#eq:anch-gauss-shift}
and
$$ |g(\chi)| = \sqrt q , \qquad g(\bar\chi) = \chi(-1) \, \overline{g(\chi)} , \qquad g(\chi) \, g(\bar\chi) = \chi(-1) \, q . $$ {#eq:anch-gauss-size}
:::

::: proof
Let $S(a)$ be the left side of @eq:anch-gauss-shift. If $\gcd(a, q) = 1$, let $n' = an$. Then $\chi(n) = \overline{\chi(a)} \chi(n')$, and $n'$ runs modulo $q$ as $n$ does. So $S(a) = \overline{\chi(a)} \, g(\chi)$, for every character.

Let $\gcd(a, q) = d > 1$. The right side is $0$. Put $r = \frac qd$ and $a = da'$. The number $e(\frac{an}{q}) = e(\frac{a'n}{r})$ depends only on $n$ modulo $r$. Since $r$ is a proper divisor of $q$ and $\chi$ is primitive, $\chi$ is not induced from $r$. By @lem:anch-induced there is an $m$ with $\gcd(m, q) = 1$, $m \equiv 1 \pmod r$ and $\chi(m) \neq 1$. Replace $n$ by $mn$. The number $e(\frac{an}{q})$ does not change, so $S(a) = \chi(m) S(a)$, and $S(a) = 0$.

For the size, add $|S(a)|^2$ over all $a$ modulo $q$ in two ways. By @eq:anch-gauss-shift the sum is $\varphi(q) |g(\chi)|^2$. On the other hand it is
$$ \sum_{m, n \bmod q} \chi(m) \overline{\chi(n)} \sum_{a \bmod q} e\Big( \frac{a(m - n)}{q} \Big) = q \sum_{n \bmod q} |\chi(n)|^2 = q \, \varphi(q) , $$
because the sum over $a$ is $q$ for $m = n$ and $0$ for $m \neq n$. So $|g(\chi)|^2 = q$. Finally the conjugate of $g(\chi)$ is $\sum_n \bar\chi(n) e(\frac{-n}{q}) = \chi(-1) g(\bar\chi)$. Multiply by $g(\chi)$ to get the last formula.
:::

For $q = 13$ the Gauss sum is a path with twelve steps of length $1$ (@fig:anch-gauss-sum). It could reach the distance $12$, but it ends at the distance $\sqrt{13} = 3.61$. This is the usual distance after thirteen random steps of length $1$.

::: figure fig:anch-gauss-sum {fig=t3-anch-gauss-sum width=0.6}
The Gauss sum of the character modulo $13$ with $\chi(2) = e(\frac1{12})$. The twelve terms $\chi(n) e(\frac{n}{13})$ are placed end to end, for $n = 1, \dots, 12$. Each has the length $1$. The path ends on the circle with the radius $\sqrt{13}$ (dashed).
:::

For a character that is not primitive, both parts of the theorem can fail. The character modulo $8$ that is induced from $\chi_{-4}$ has the Gauss sum $0$. @exr:anch-gauss-induced has the general value.

Use @eq:anch-gauss-shift for $\bar\chi$ and divide by $g(\bar\chi) \neq 0$. A primitive character is a sum of waves with equal sizes:
$$ \chi(n) = \frac{1}{g(\bar\chi)} \sum_{a \bmod q} \bar\chi(a) \, e\Big( \frac{an}{q} \Big) \qquad (n \in \mathbb{Z}) . $$ {#eq:anch-chi-expansion}
The variable $n$ is no longer inside $\chi$. This is the use of Gauss sums in this chapter.

::: lemma lem:anch-gauss-product (Gauss sum of a product)
Let $\gcd(q_1, q_2) = 1$, and let $\chi_1$ and $\chi_2$ be characters modulo $q_1$ and $q_2$. Then $g(\chi_1 \chi_2) = \chi_1(q_2) \, \chi_2(q_1) \, g(\chi_1) \, g(\chi_2)$.
:::

::: proof
Each class $n$ modulo $q_1 q_2$ is $n \equiv q_2 n_1 + q_1 n_2$ for exactly one pair of classes $n_1$ modulo $q_1$ and $n_2$ modulo $q_2$. For this $n$ we have $\chi_1(n) = \chi_1(q_2) \chi_1(n_1)$, $\chi_2(n) = \chi_2(q_1) \chi_2(n_2)$ and $e(\frac{n}{q_1 q_2}) = e(\frac{n_1}{q_1}) e(\frac{n_2}{q_2})$. Multiply and add.
:::

## The sign of a real Gauss sum

For a real primitive character, @eq:anch-gauss-size gives $g(\chi)^2 = \chi(-1) q$. This fixes $g(\chi)$ up to its sign, and it is all that T1 proves for the Legendre symbol. The numbers $2i$ for $q = 4$ and $\sqrt5$ for $q = 5$ suggest that the sign is always the same. We follow Dirichlet and compute a sum without characters.

::: theorem thm:anch-quadratic-gauss (Quadratic Gauss sum)
For every integer $N \ge 1$
$$ \sum_{n = 0}^{N - 1} e\Big( \frac{n^2}{N} \Big) = \frac{1 + i^{-N}}{1 - i} \sqrt N = \begin{cases} (1 + i) \sqrt N & \text{if } N \equiv 0 \pmod 4 , \\ \sqrt N & \text{if } N \equiv 1 \pmod 4 , \\ 0 & \text{if } N \equiv 2 \pmod 4 , \\ i \sqrt N & \text{if } N \equiv 3 \pmod 4 . \end{cases} $$ {#eq:anch-quadratic-gauss}
:::

::: proof
The plan is to expand a periodic function in a Fourier series. Its coefficients are pieces of one integral, and the case $N = 1$ gives the value of this integral.

*Step 1: a periodic function.* For $0 \le x \le 1$ let $f(x) = \sum_{n = 0}^{N - 1} e\big( \frac{(n + x)^2}{N} \big)$. The sum in the theorem is $f(0)$. We have $f(1) - f(0) = e(N) - e(0) = 0$. So $f$ extends to a continuous function on $\mathbb{R}$ with the period $1$. Let $c_k = \int_0^1 f(x) e(-kx) \, dx$. Two integrations by parts for $k \neq 0$ give
$$ c_k = \frac{1}{2\pi i k} \int_0^1 f'(x) e(-kx) \, dx = \frac{1}{(2\pi i k)^2} \Big( f'(0) - f'(1) + \int_0^1 f''(x) e(-kx) \, dx \Big) , $$
where the first boundary term is $0$ because $f(0) = f(1)$. So $|c_k| \le \frac{C_N}{k^2}$, and $\sum |c_k| < \infty$. By @lem:anzf-fourier-sum, $f(0) = \sum_{k \in \mathbb{Z}} c_k$.

*Step 2: the coefficients.* Since $e(-kx) = e(-k(n + x))$, the $N$ integrals over $[0, 1]$ join to one integral over $[0, N]$. Complete the square with $u = y + \frac{kN}{2}$:
$$ c_k = \int_0^N e\Big( \frac{u^2}{N} - ku \Big) du = e\Big( - \frac{k^2 N}{4} \Big) \int_{-kN/2}^{N - kN/2} e\Big( \frac{y^2}{N} \Big) dy . $$ {#eq:anch-gauss-coefficient}
For even $k$ the factor before the integral is $1$. For odd $k$ it is $i^{-N}$, because $k^2 \equiv 1 \pmod 4$.

*Step 3: the sum.* As $k$ runs through the even integers, the intervals in @eq:anch-gauss-coefficient cover the line once. The same holds for the odd integers. The integral $J = \int_{-\infty}^\infty e(u^2) \, du$ converges, because for $0 < A < B$ an integration by parts gives $\int_A^B e(u^2) \, du = O(\frac1A)$ with an absolute constant. With $y = \sqrt N \, u$ we get
$$ f(0) = (1 + i^{-N}) \sqrt N \, J . $$
For $N = 1$ the left side is $e(0) = 1$. So $J = \frac{1}{1 - i}$, and the first formula follows. The four cases are the four values of $i^{-N}$.
:::

::: corollary cor:anch-real-gauss (Gauss sum of a real character)
For every fundamental discriminant $D$,
$$ g(\chi_D) = \begin{cases} \sqrt D & \text{if } D > 0 , \\ i \sqrt{|D|} & \text{if } D < 0 . \end{cases} $$ {#eq:anch-real-gauss}
:::

::: proof
First let $D$ be a prime discriminant. For an odd prime $p$ the congruence $n^2 \equiv r \pmod p$ has $1 + \big( \frac rp \big)$ solutions. So
$$ \sum_{n = 0}^{p - 1} e\Big( \frac{n^2}{p} \Big) = \sum_{r = 0}^{p - 1} \Big( 1 + \Big( \frac rp \Big) \Big) e\Big( \frac rp \Big) = g(\chi_{p^*}) , $$
and @thm:anch-quadratic-gauss gives $\sqrt p$ for $p^* > 0$ and $i \sqrt p$ for $p^* < 0$. For $-4$ the sum is $2i$. For $8$ and $-8$ it is
$$ 2 \cos \tfrac\pi4 - 2 \cos \tfrac{3\pi}{4} = 2 \sqrt2 , \qquad 2i \sin \tfrac\pi4 + 2i \sin \tfrac{3\pi}{4} = 2 \sqrt2 \, i . $$
Now let the formula hold for $D_1$, and let $D = D_1 p^*$ with $p \nmid D_1$. By @lem:anch-gauss-product, $g(\chi_D)$ is $g(\chi_{D_1}) g(\chi_{p^*})$ times
$$ \chi_{D_1}(p) \, \Big( \frac{|D_1|}{p} \Big) = \Big( \frac{D_1}{p} \Big) \Big( \frac{|D_1|}{p} \Big) , $$
where we used @thm:anch-real-characters. This factor is $1$ if $D_1 > 0$. If $D_1 < 0$, it is $\big( \frac{-1}{p} \big)$, the sign of $p^*$. So it is $-1$ exactly when $D_1$ and $p^*$ are both negative. In that case the two factors $i$ give $i^2 = -1$, and the signs cancel. In the other cases there is at most one factor $i$. Each $D$ comes from one prime discriminant by such steps, if we begin with the even one when there is one.
:::

## Sums over an interval

How large is $\sum \chi(n)$ over an interval? The bound @eq:anch-trivial-sum is $q$. The table has the largest value of $\big| \sum_{n \le x} \big( \frac np \big) \big|$ over $x$ for some primes $p$.

| $p$ | $5$ | $101$ | $1009$ | $10007$ | $100003$ | $1000003$ |
|---|---|---|---|---|---|---|
| largest sum | $1$ | $7$ | $18$ | $130$ | $263$ | $756$ |
| $\sqrt p$ | $2.2$ | $10.0$ | $31.8$ | $100.0$ | $316.2$ | $1000.0$ |
| $\sqrt p \, \log p$ | $3.6$ | $46.4$ | $219.7$ | $921.4$ | $3640.8$ | $13815.5$ |

The sums have the size of $\sqrt p$. The next bound is almost as good, and it is the **Pólya-Vinogradov inequality**.

::: theorem thm:anch-polya-vinogradov (Pólya-Vinogradov inequality)
Let $\chi$ be a character modulo $q$ with $\chi \neq \chi_0$. Then for all integers $M$ and $N \ge 0$
$$ \Big| \sum_{M < n \le M + N} \chi(n) \Big| < 2 \sqrt q \, \log q . $$ {#eq:anch-polya-vinogradov}
If $\chi$ is primitive, the factor $2$ can be left out.
:::

::: proof
For a primitive character we replace $\chi(n)$ by waves, and sum each wave as a geometric series.

*Step 1: geometric series.* Let $\chi$ be primitive, and let $S$ be the sum. By @eq:anch-chi-expansion and $|g(\bar\chi)| = \sqrt q$,
$$ |S| \le \frac{1}{\sqrt q} \sum_{a = 1}^{q - 1} \Big| \sum_{M < n \le M + N} e\Big( \frac{an}{q} \Big) \Big| \le \frac{1}{\sqrt q} \sum_{a = 1}^{q - 1} \frac{1}{\sin(\pi a/q)} , $$ {#eq:anch-pv-first}
since the sum over $n$ is at most $\frac{2}{|1 - e(a/q)|} = \frac{1}{\sin(\pi a/q)}$ in absolute value.

*Step 2: an integral.* The function $h(x) = \frac{1}{\sin \pi x}$ is convex on $(0, 1)$. So its value at $\frac aq$ is at most its mean over the interval of length $\frac1q$ with this midpoint. These intervals join, and with $\int h(x) \, dx = \frac1\pi \log \tan \frac{\pi x}{2}$ we get
$$ \sum_{a = 1}^{q - 1} \frac{1}{\sin(\pi a/q)} \le q \int_{1/2q}^{1 - 1/2q} \frac{dx}{\sin \pi x} = \frac{2q}{\pi} \log \cot \frac{\pi}{4q} < \frac{2q}{\pi} \log \frac{4q}{\pi} , $$
because $\cot y < \frac1y$ for $0 < y < \frac\pi2$. So
$$ |S| < \frac{2}{\pi} \sqrt q \, \log \frac{4q}{\pi} . $$ {#eq:anch-pv-sharp}
Here $\frac2\pi \log \frac4\pi < 0.154$, and $(1 - \frac2\pi) \log q > 0.25$ for $q \ge 2$. So the right side is less than $\sqrt q \, \log q$.

*Step 3: other characters.* Let the primitive character $\chi^*$ modulo $f$ induce $\chi$. Since $\chi \neq \chi_0$, we have $f > 1$. Let $r$ be the product of the primes that divide $q$ but not $f$. Then $\chi(n) = \chi^*(n)$ if $\gcd(n, r) = 1$, and $\chi(n) = 0$ otherwise. By @prop:arf-mobius-sum,
$$ \sum_{M < n \le M + N} \chi(n) = \sum_{e \mid r} \mu(e) \chi^*(e) \sum_{M/e < m \le (M + N)/e} \chi^*(m) . $$
There are $2^{\omega(r)}$ divisors $e$, where $\omega(r)$ is the number of primes in $r$. Step 2 bounds each inner sum by $\sqrt f \log f$. Moreover $\frac{2^{\omega(r)}}{\sqrt r} = \prod_{p \mid r} \frac{2}{\sqrt p} \le \frac{2}{\sqrt2} \cdot \frac{2}{\sqrt3} < 2$, because the factors with $p \ge 5$ are less than $1$. So the sum is less than $2 \sqrt r \sqrt f \log f \le 2 \sqrt q \log q$, since $rf$ divides $q$.
:::

@fig:anch-polya-vinogradov shows the sums for the prime $1009$. They stay far below the bound.

::: figure fig:anch-polya-vinogradov {fig=t3-anch-polya-vinogradov width=0.95}
The sums $\sum_{n \le x} \big( \frac{n}{1009} \big)$ for $0 \le x \le 1009$. The largest absolute value is $18$. The dashed lines are at $\pm\sqrt{1009} = \pm 31.8$. The bound $\sqrt q \log q = 219.7$ is far outside the picture.
:::

The bound is better than $q$ when $\log q$ is less than $\sqrt q$, and it says something for an interval of length $N$ only if $N$ is larger than $\sqrt q \log q$. For intervals like this the values of $\chi$ must cancel, wherever the interval lies. For $q = 100003$ the bound is $3640.8$ and the truth is $263$. The factor $\log q$ is probably too large, but some partial sum always reaches $\frac{\sqrt q}{2\pi}$ (@exr:anch-lower-sum).

::: check chk:anch-gauss-sums
1. Let $\chi$ be the primitive character modulo $12$. Find $g(\chi)$ without adding four complex numbers.
2. Let $\chi$ be primitive modulo $q$ with $\chi(-1) = -1$. Show that $\sum_a \chi(a) \cos \frac{2\pi a}{q} = 0$.
3. How long must an interval be so that @thm:anch-polya-vinogradov proves that the Legendre symbol modulo $1009$ takes both values $1$ and $-1$ there?
:::
