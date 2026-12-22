---
title: Complex characters
---

Multiply all four functions $L(s, \chi)$ modulo 5. For real $s > 1$ the factors of $\chi$ and $\bar\chi$ are conjugate, so the product $P(s)$ is real.

| $s$ | $L(s, \chi_0)$ | $\lvert L(s, \chi) \rvert^2$ | $L(s, \chi_5)$ | $P(s)$ |
| --- | --- | --- | --- | --- |
| $1.1$ | $8.782$ | $0.813$ | $0.465$ | $3.32$ |
| $1.01$ | $80.784$ | $0.792$ | $0.434$ | $27.77$ |
| $1.001$ | $800.784$ | $0.790$ | $0.431$ | $272.44$ |

The factors that are not principal are less than 1, but the product is large. It grows like a constant times $\frac{1}{s - 1}$. Suppose that some $L(1, \chi)$ were 0. Then the product would grow more slowly, or it would tend to 0. The next proposition shows that it cannot tend to 0.

::: proposition prop:anpr-complex (At most one zero at the point 1)
Let $q \ge 1$, and let $P(s) = \prod_\chi L(s, \chi)$ be the product over all characters modulo $q$.

1. For real $s > 1$ the number $P(s)$ is real, and $P(s) \ge 1$.
2. At most one character $\chi \ne \chi_0$ modulo $q$ has $L(1, \chi) = 0$. The zero is then simple, and $\chi$ is real.

So $L(1, \chi) \ne 0$ for every complex character $\chi$.
:::

::: proof
For part 1 add the series @eq:anpr-log-l over all characters. By @eq:anch-orthogonality-chi with $a = 1$ the sum $\sum_\chi \chi(p^k)$ is $\varphi(q)$ if $p^k \equiv 1 \pmod q$, and it is 0 if not. So
$$ \sum_\chi \log L(s, \chi) = \varphi(q) \sum_{p^k \equiv 1 \, (q)} \frac{1}{k \, p^{ks}} \ge 0 . $$ {#eq:anpr-product}
By @lem:anpr-log-l the exponential of the left side is $P(s)$.

For part 2 look at the factors near $s = 1$. By @prop:anch-continuation, $L(s, \chi_0)$ has a simple pole there, so $(s - 1) L(s, \chi_0)$ is bounded for $1 < s \le 2$. The other factors are holomorphic at 1. Let $m$ be the sum of the orders of their zeros at $s = 1$. Then
$$ P(s) \le C (s - 1)^{m - 1} \qquad (1 < s \le 2) $$
with a constant $C$ that depends on $q$. If $m \ge 2$, then $P(s) \to 0$ for $s \to 1$, and this contradicts part 1. So $m \le 1$: there is at most one zero, and it is simple.

Now let $\chi$ be complex, that is $\chi \ne \bar\chi$. The number $L(1, \bar\chi) = \sum \frac{\overline{\chi(n)}}{n}$ is the conjugate of $L(1, \chi)$. If one of them were 0, the other one would be 0 too. These are two zeros of two different factors, and this is impossible.
:::

The proof counts orders: one pole can pay for one zero, but not for two. For a real character the partner is the character itself, so the argument says nothing.

::: example ex:anpr-seven (The characters modulo 7)
There are six characters modulo 7. Two are real: $\chi_0$ and $\chi_{-7}$. The other four are two pairs of conjugates. @prop:anpr-complex shows without a computation that the four values $L(1, \chi)$ are not 0. The program of @sec:anpr-computing gives them as $0.8042 \pm 0.3987 i$ and $0.5377 \pm 0.1053 i$. For $\chi_{-7}$ the series is $1 + \frac12 - \frac13 + \frac14 - \frac15 - \frac16 + \cdots = 1.1874\ldots$, and a proof must use that this character is real.
:::

## What a zero would do to the primes

Suppose that a real character $\chi_1$ modulo $q$ had $L(1, \chi_1) = 0$. We follow the proof of @prop:anpr-reduction again. The zero is simple, so $\log L(s, \chi_1) = -\log \frac{1}{s - 1} + O_q(1)$. The other characters give bounded terms. For $\gcd(a, q) = 1$ we would get
$$ \sum_{p \equiv a \, (q)} \frac{1}{p^s} = \frac{1 - \chi_1(a)}{\varphi(q)} \log \frac{1}{s - 1} + O_q(1) . $$ {#eq:anpr-ghost}
Half of the classes have $\chi_1(a) = 1$, and their primes would be so rare that $\sum \frac1p$ over them converges. The other classes would have twice their share. Nothing in the first step of the proof excludes such a world. We must show that a real character cannot have $\chi_1(p) = -1$ for almost all primes.

::: remark rem:anpr-ghost
In the case of @eq:anpr-ghost the character $\chi_1$ would imitate the Möbius function: $\chi_1(p) = -1 = \mu(p)$ for most primes. The next section shows that $L(1, \chi_1)$ is then still positive. Chapter 6 asks for the same effect near the point 1: can $L(\beta, \chi_1) = 0$ for a real $\beta < 1$ that is very close to 1?
:::

::: check chk:anpr-complex
1. Compute the limit of $(s - 1) P(s)$ for $s \to 1$ and $q = 5$ from $L(1, \chi) = 0.8648 + 0.2042 i$ and $L(1, \chi_5) = 0.4304$. Compare it with the last row of the table.
2. Find three moduli $q > 2$ for which every character is real. What does @prop:anpr-complex still say for them?
3. Suppose that $L(1, \chi) \ne 0$ for all $\chi \ne \chi_0$. Show from @eq:anpr-product that infinitely many prime powers are $\equiv 1 \pmod q$. Why is this trivial?
:::
