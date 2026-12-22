---
title: Stability without roots
---

Is the recursion $y[n] = 1.2\, y[n-1] - 0.8\, y[n-2] + 0.3\, y[n-3] + x[n]$ stable? The coefficients are not small, so no quick estimate helps. We could compute the roots of a cubic. This section gives the answer with three divisions.

## Poles inside the unit circle

::: theorem thm:ztrf-stability (Stability of a recursion)
Let the recursion @eq:ztrf-recursion with a zero past have the transfer function $H = B/A$ in lowest terms. It is stable if and only if every pole $p \ne 0$ of $H$ has $\lvert p \rvert < 1$.
:::

::: proof
Let all $\lvert p_i \rvert < 1$. By @thm:ztrf-rational[(a)], $h[n]$ is a finite sum of terms $n^l p_i^n$, apart from finitely many samples. Each sum $\sum_n n^l \lvert p_i \rvert^n$ is finite, so $h \in \ell^1$, and the system is stable by @thm:ltis-stability.

Now let $h \in \ell^1$, and put $w = \frac1z$. Then $\sum_{n \ge 0} h[n] w^n$ converges absolutely for $\lvert w \rvert \le 1$, and there its modulus is at most $\lVert h \rVert_1$. For $\lvert w \rvert < 1$ and $A \ne 0$ it equals $B/A$. If $p$ is a pole with $\lvert p \rvert \ge 1$, then $w_0 = \frac1p$ lies in the closed unit disc with $A = 0$ and $B \ne 0$. So $B/A$ is unbounded as $w \to w_0$ from inside the disc. This is a contradiction.
:::

Three words of the theorem matter. The system is *causal*: the formula $\frac{1}{1 - 2/z}$ also belongs to a stable signal, $-2^n$ for $n < 0$, but no recursion with a zero past computes it. The poles are counted in the plane of $z$, so stable means inside the circle. A pole at $0$ does no harm. And $H$ is in *lowest terms*, which hides a danger.

::: pitfall pit:ztrf-cancelled (A cancelled pole)
The recursion $y[n] = 2y[n-1] + x[n] - 2x[n-1]$ has $H(z) = \frac{1 - 2/z}{1 - 2/z} = 1$. With a zero past it returns its input, and as a system it is stable. But a running program is not in this ideal state. Suppose that rounding puts an error of $10^{-10}$ into $y[0]$. The error follows $e[n] = 2e[n-1]$, and after 40 steps it is $2^{40} \cdot 10^{-10} = 110$. So test the denominator $A$ of the program as it stands, before you cancel.
:::

## The test of Schur and Cohn

From here on let $P(z) = z^N + c_1 z^{N-1} + \dots + c_N$ be a polynomial with real or complex coefficients. For the recursion take $c_j = -a_j$. Then $P(z) = z^N A(z)$, and the program is safe when all roots of $P$ lie in the open unit disc.

One coefficient gives a first test: $c_N$ is, up to the sign, the product of the roots. If $\lvert c_N \rvert \ge 1$, some root has modulus at least $1$. If $\lvert c_N \rvert < 1$, we know nothing yet, but we can remove one degree. The tool is the reversed polynomial
$$ P^*(z) = z^N\, \overline{P(1/\bar z)} = 1 + \bar c_1 z + \dots + \bar c_N z^N . $$ {#eq:ztrf-reversed}
For $\lvert z \rvert = 1$ we have $1/\bar z = z$, so $\lvert P^*(z) \rvert = \lvert P(z) \rvert$. Put $\gamma = c_N = P(0)$. The combination $P - \gamma P^*$ has the constant term $\gamma - \gamma = 0$, so we can divide it by $z$.

::: theorem thm:ztrf-schur-cohn (Test of Schur and Cohn)
Let $P$ be a monic polynomial of degree $N \ge 1$ with complex coefficients, and let $\gamma = P(0)$.

(a) If $\lvert \gamma \rvert \ge 1$, then $P$ has a root with $\lvert z \rvert \ge 1$.

(b) If $\lvert \gamma \rvert < 1$, then
$$ Q(z) = \frac{P(z) - \gamma P^*(z)}{(1 - \lvert \gamma \rvert^2)\, z} $$ {#eq:ztrf-schur-step}
is a monic polynomial of degree $N - 1$. All roots of $P$ lie in the open unit disc if and only if all roots of $Q$ do.

(c) Start with $P_N = P$. As long as $\gamma_n = P_n(0)$ has $\lvert \gamma_n \rvert < 1$, let $P_{n-1}$ be the $Q$ of $P_n$. All roots of $P$ lie in the open unit disc if and only if this process reaches $P_0 = 1$, that is, if $\lvert \gamma_n \rvert < 1$ for $n = N, N-1, \dots, 1$.
:::

::: proof
(a) The product of the $N$ roots is $(-1)^N \gamma$. If all of them had a modulus less than $1$, so would the product.

(b) The coefficient of $z^N$ in $P - \gamma P^*$ is $1 - \gamma \bar \gamma$, and the constant term is $0$. So $Q$ is monic of degree $N - 1$. Put $G = P - \gamma P^* = (1 - \lvert \gamma \rvert^2)\, z\, Q$.

Let all roots of $P$ lie in the open disc. On the unit circle $P \ne 0$, and
$$ \lvert P(z) - G(z) \rvert = \lvert \gamma \rvert\, \lvert P^*(z) \rvert = \lvert \gamma \rvert\, \lvert P(z) \rvert < \lvert P(z) \rvert . $$ {#eq:ztrf-rouche}
By Rouché's theorem (@thm:argp-rouche) $G$ has as many zeros in the open disc as $P$, that is, $N$. One of them is the zero at $0$ from the factor $z$. The other $N - 1$ are all the roots of $Q$.

Now let all roots of $Q$ lie in the open disc. Then $G$ has $N$ zeros there and no zero on the circle. If $P(z_0) = 0$ for a point of the circle, then $\lvert P^*(z_0) \rvert = \lvert P(z_0) \rvert = 0$ and $G(z_0) = 0$, a contradiction. So $P \ne 0$ on the circle, @eq:ztrf-rouche holds there, and $P$ has $N$ zeros in the open disc by the same theorem.

(c) If the process reaches $P_0$, go back up: $P_0 = 1$ has no roots, so by (b) all roots of $P_1, P_2, \dots, P_N$ lie in the open disc. If the process stops at $P_n$ with $\lvert \gamma_n \rvert \ge 1$, then $P_n$ has a root outside the open disc by (a). By (b) so do $P_{n+1}, \dots, P_N$.
:::

The numbers $\gamma_N, \dots, \gamma_1$ are the test numbers of the **Schur-Cohn test**. For real coefficients they are real. A stop says that a root lies on or outside the unit circle. It does not say how many, and it does not tell the two cases apart. For example $z - 1$ and $z - 2$ both stop at once, and $z^2 + \frac52 z + 1$ stops with $\gamma_2 = 1$, although its roots are $-\frac12$ and $-2$.

In coefficients, step @eq:ztrf-schur-step replaces $c_j$ by $\frac{c_j - \gamma \bar c_{n-j}}{1 - \lvert \gamma \rvert^2}$ for $1 \le j \le n-1$.

::: example ex:ztrf-schur-cohn (Three coefficients)
For the recursion at the start of the section, $c = (-1.2,\ 0.8,\ -0.3)$. The first test number is $\gamma_3 = -0.3$, and $1 - \gamma_3^2 = 0.91$. The new coefficients are
$$ \frac{-1.2 + 0.3 \cdot 0.8}{0.91} = -1.05495 , \qquad \frac{0.8 + 0.3 \cdot (-1.2)}{0.91} = 0.48352 . $$
So $\gamma_2 = 0.48352$. The last step has one coefficient, and
$$ \gamma_1 = \frac{-1.05495\, (1 - \gamma_2)}{1 - \gamma_2^2} = \frac{-1.05495}{1 + \gamma_2} = -0.71111 . $$
All three have a modulus less than $1$, so the recursion is stable. The computed roots confirm it: the largest has the modulus $0.67354$. Now change $0.3$ to $0.7$. The test numbers are $-0.7$, $-0.07843$ and $-1.36170$, and the recursion is unstable.
:::

::: algorithm alg:ztrf-schur-cohn (Stability from the coefficients)
1. input: the coefficients $c_0 = 1, c_1, \dots, c_N$ of $P$.
2. for $n = N, N-1, \dots, 1$:
3. | let $\gamma = c_n$; if $\lvert \gamma \rvert \ge 1$, return "not stable"
4. | replace $c_j$ by $(c_j - \gamma\, \bar c_{n-j}) / (1 - \lvert \gamma \rvert^2)$ for $0 \le j \le n - 1$, all at once
5. return "stable"
:::

```go file=examples/C6/ztransform/schurcohn.go region=schur-cohn
```

The step for the degree $n$ needs about $n$ multiplications, so the test needs about $\frac{N^2}{2}$. On 10 000 random polynomials of degree up to 8 the program gives the same answer as the computed roots.

The step can be reversed. From $G = P - \gamma P^*$ one finds $P = zQ + \gamma Q^*$, where $Q^*$ is $Q$ reversed with the degree $N - 1$. So each choice of $N$ numbers $\gamma_n$ in the open unit disc gives one polynomial with all roots in the disc, and each such polynomial comes from one choice. A program that adapts its filter while it runs can store the $\gamma_n$ and stays stable.

For $N = 2$ and real coefficients the region is a triangle. @exr:ztrf-triangle derives it: the recursion $y[n] = a_1 y[n-1] + a_2 y[n-2] + x[n]$ is stable exactly for $\lvert a_2 \rvert < 1$ and $\lvert a_1 \rvert < 1 - a_2$.

::: figure fig:ztrf-triangle {fig=c6-ztrf-triangle width=0.7}
The stable recursions $y[n] = a_1 y[n-1] + a_2 y[n-2] + x[n]$ (gray triangle, without its sides). Below the dashed parabola $a_1^2 + 4 a_2 = 0$ the poles are a pair $re^{\pm i\theta}$ with $r^2 = -a_2$, and above it they are real. Dots: sample points with a stable recursion. Crosses: sample points with an unstable one.
:::

::: check chk:ztrf-stability
1. Is $y[n] = -0.5\, y[n-2] + x[n]$ stable? Find the poles, and then run the test.
2. Run the test for $P(z) = z^3 - 0.9 z^2 + 0.5 z + 0.2$.
3. All $a_j \ge 0$ and $\sum_j a_j \ge 1$. Show that the program is not stable. Look at $P(1)$.
:::
