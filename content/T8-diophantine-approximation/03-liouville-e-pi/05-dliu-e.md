---
title: $e$ is transcendental
---

All parts are ready. The integers $Q, P_1, \dots, P_m$ of @prop:dliu-hermite-fractions approximate the powers of $e$, and we may choose the order $s$ of the zeros. The proof takes a prime $s = p$.

::: theorem thm:dliu-e (Hermite's theorem) {lean="none: not in the pinned Mathlib, which has LindemannWeierstrass.exp_polynomial_approx; later versions have transcendental_e"}
The number $e$ is transcendental.
:::

The theorem that $e$ is transcendental is **Hermite's theorem**. The plan of the proof, with the four steps:

1. The relation is a polynomial of degree $m$ with the root $e$. The auxiliary function is $f$ in @eq:dliu-hermite-function with $s = p$.
2. The number $N = a_0Q + a_1P_1 + \dots + a_mP_m$ is small, because all $Qe^k - P_k$ are small.
3. $N$ is not $0$, because $p$ divides every term except the first one.
4. $N$ is an integer, so $\lvert N\rvert \geq 1$.

::: proof
Suppose that $e$ is algebraic. Then there are $m \geq 1$ and integers $a_0, \dots, a_m$, not all $0$, with
$$ a_0 + a_1e + \dots + a_me^m = 0 . $$ {#eq:dliu-relation}
We may take $a_0 \neq 0$. Otherwise divide by a power of $e$. The degree is still at least $1$ after that, because a constant other than $0$ is not $0$. From now on $m$ and the $a_k$ are fixed.

Let $p$ be a prime with $p > m$ and $p > \lvert a_0\rvert$. Take $Q, P_1, \dots, P_m$ from @prop:dliu-hermite-fractions with $s = p$, and put
$$ N = a_0Q + a_1P_1 + \dots + a_mP_m . $$

*$N$ is not $0$.* By part 1 of the proposition $p$ divides $P_1, \dots, P_m$, and by part 2
$$ N \equiv a_0Q \equiv a_0\bigl((-1)^mm!\bigr)^p \pmod p . $$
Because $p > m$, the prime $p$ does not divide $m!$. Because $0 < \lvert a_0\rvert < p$, it does not divide $a_0$. A prime that divides a product divides a factor. So $p \nmid N$, and in particular $N \neq 0$.

*$N$ is small.* Subtract $Q$ times @eq:dliu-relation from $N$, and use part 3 of the proposition:
$$ \lvert N\rvert = \Bigl\lvert\sum_{k=1}^{m}a_k(P_k - Qe^k)\Bigr\rvert \leq \Bigl(\sum_{k=1}^{m}\lvert a_k\rvert ke^k\Bigr)\frac{m^{(m+1)p-1}}{(p-1)!} . $$ {#eq:dliu-e-small}
The factor in parentheses does not depend on $p$. There are infinitely many primes, and the right side tends to $0$ for $p \to \infty$. So we can choose $p$ at last so large that the right side is less than $1$. Then $\lvert N\rvert < 1$, but $N$ is an integer other than $0$. This is a contradiction.
:::

The prime is chosen after the relation. One prime does not serve all relations.

Why a prime? The number $F(0)$ is divisible by $(p-1)!$ but not by $p!$, and all the $F(k)$ with $k \geq 1$ are divisible by $p!$. This difference of one factor $p$ is the whole of step 3. For a composite order $s$ the number $a_0(m!)^s$ can be divisible by $s$, and then step 3 says nothing.

::: example ex:dliu-prime (Which prime is enough?)
The polynomial $x^2 - 2x - 2$ has the value $-0.0475\ldots$ at $e$. The theorem says that it is not $0$, but which prime shows it? Here $m = 2$ and $\lvert a_0\rvert = 2$, so $p \geq 3$. The bound in @eq:dliu-e-small is
$$ (2e + 2e^2)\,\frac{2^{3p-1}}{(p-1)!} = 20.21\ldots \cdot \frac{2^{3p-1}}{(p-1)!} . $$
It is about $5.3$ for $p = 23$ and $0.0051$ for $p = 29$. So $p = 29$ is the least prime for which this bound works. With the true maximum of $\lvert f\rvert$ much smaller primes are enough (@exr:dliu-degree-two).
:::

The proof does more than exclude $0$. Suppose that $a_0 + a_1e + \dots + a_me^m = \eta$ for integers $a_k$ with $a_0 \neq 0$. Then $N = Q\eta + \sum a_k(P_k - Qe^k)$. Take a prime $p$ with $p > m$ and $p > \lvert a_0\rvert$, so that $N \neq 0$. If $p$ is also so large that the sum is at most $\frac12$ in absolute value, then
$$ \lvert\eta\rvert \geq \frac{1}{2\lvert Q\rvert} . $$ {#eq:dliu-eta}
This is a lower bound for the value of a polynomial at $e$. It is explicit, because $p$ and $Q$ can be computed from $m$ and the $a_k$. @sec:dliu-classes gives such bounds a name.

::: pitfall pit:dliu-small-not-zero
A table of values cannot replace step 3. The number $e$ satisfies $\lvert 71e - 193\rvert < 0.002$, and there are integer polynomials whose values at $e$ are as small as we want. A small value is never a proof of $0$, and a proof of "not $0$" needs an argument such as divisibility.
:::

::: check chk:dliu-e
1. Where does the proof use $p > m$, and where $p > \lvert a_0\rvert$?
2. The relation $a_0 + a_1e + \dots + a_me^m = 0$ has $a_0 = 0$ and $a_1 \neq 0$. How does the proof start?
3. Does the proof show that $e^2$ is transcendental?
:::
