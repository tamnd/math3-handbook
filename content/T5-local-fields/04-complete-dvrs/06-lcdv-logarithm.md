---
title: Logarithm and exponential
---

In this section $K$ has characteristic $0$ and $k$ has characteristic $p > 0$. We write $v$ for $v_K$ and $e$ for $e_K$. The series of the logarithm and of the exponential have denominators, and we first measure them.

::: lemma lem:lcdv-denominators (Valuations of $n$ and $n!$) {lean="none: this library has only the valuation of the factorials, not the bounds for the terms"}
For each integer $n \geq 1$,
$$ v(n) \leq \frac{e(n - 1)}{p - 1} , \qquad v(n!) = \frac{e(n - s_p(n))}{p - 1} \leq \frac{e(n - 1)}{p - 1} , \qquad v(n) \leq e\log_p n . $$ {#eq:lcdv-denominators}
Here $s_p(n) \geq 1$ is the sum of the digits of $n$ in base $p$, and $\log_p$ is the real logarithm in base $p$.
:::

::: proof
The formula for $n!$ is Legendre's formula (@thm:cheb-legendre-formula), multiplied by $e = v(p)$. Since $n$ divides $n!$, the first claim follows. If $p^a$ divides $n$, then $p^a \leq n$ and $a \leq \log_p n$.
:::

For $x \in \mathfrak{m}_K$ we have $v(x^n/n) \geq n - e\log_p n \to \infty$. So the series
$$ \log u = \sum_{n \geq 1} \frac{(-1)^{n + 1}}n (u - 1)^n , \qquad u \in U_K^{(1)} , $$ {#eq:lcdv-log}
converges. This function $U_K^{(1)} \to K$ is the **p-adic logarithm**. For the series $x^n/n!$ the second formula gives $v(x^n/n!) \geq v(x) + (n - 1)\bigl( v(x) - \frac e{p - 1} \bigr)$. So the series
$$ \exp x = \sum_{n \geq 0} \frac{x^n}{n!} , \qquad v(x) > \frac e{p - 1} , $$ {#eq:lcdv-exp}
converges, and it defines the **p-adic exponential**. For $\mathbb{Q}_p$ it is defined on $p\mathbb{Z}_p$ if $p$ is odd, and on $4\mathbb{Z}_2$ if $p = 2$.

@fig:lcdv-logarithm shows the valuations of the terms of the logarithm. The division by $n$ takes away digits at the multiples of $p$, but the line $n\,v(x)$ grows faster than each loss.

::: figure fig:lcdv-logarithm {fig=t5-lcdv-logarithm width=0.95}
The valuations $n\,v(x) - v(n)$ of the terms $x^n/n$ against $n$. Left: $\mathbb{Q}_5$ with $v(x) = 1$. The first term has the least valuation, and no other term reaches it. Right: $\mathbb{Q}_2$ with $v(x) = 1$. The terms $n = 1$ and $n = 2$ both have the valuation $1$, and they can cancel.
:::

::: theorem thm:lcdv-log-exp (Logarithm and exponential) {lean="none: Mathlib has no p-adic logarithm and no p-adic exponential"}
1. $\log: U_K^{(1)} \to K$ is a continuous homomorphism: $\log(uw) = \log u + \log w$.
2. For each integer $n > \frac e{p - 1}$ the logarithm is an isomorphism of topological groups $U_K^{(n)} \to \mathfrak{m}_K^n$, and its inverse is $\exp$. For $u \in U_K^{(n)}$ we have $v(\log u) = v(u - 1)$.
3. The kernel of $\log$ on $U_K^{(1)}$ is the group of roots of unity in $K$ whose order is a power of $p$.
:::

::: proof
**Plan.** The rules for $\log$ and $\exp$ are identities between formal power series over $\mathbb{Q}$. We show that we may put elements of $K$ into them, because all terms go to $0$ and can be summed in any order.

**Part 1, the product rule.** In the ring $\mathbb{Q}[[X, Y]]$ we have
$$ \log(1 + X) + \log(1 + Y) = \log(1 + Z) , \qquad Z = X + Y + XY . $$ {#eq:lcdv-formal-log}
For $X = 0$ both sides are $\log(1 + Y)$, and the derivatives for $X$ are $\frac1{1 + X}$ and $\frac{1 + Y}{(1 + X)(1 + Y)}$. So the two sides are equal. Now let $x, y \in \mathfrak{m}_K$ and $z = x + y + xy$. We have
$$ \frac{z^n}n = \sum_{i, j} \frac{c_{ij}^{(n)}}n\,x^iy^j , \qquad c_{ij}^{(n)} \in \mathbb{Z} , \qquad c_{ij}^{(n)} = 0 \text{ except for } n \leq i + j \leq 2n . $$
A term has at least the valuation $i + j - e\log_p n \geq n - e\log_p n$. For each bound only finitely many triples $(n, i, j)$ give a term with a valuation below it. By @lem:lcmp-double-series we may sum first over $n$. The coefficient of $x^iy^j$ becomes the one in @eq:lcdv-formal-log. So $\log((1 + x)(1 + y)) = \log(1 + x) + \log(1 + y)$.

**The size of the logarithm.** Let $x \in K$ with $m = v(x) > \frac e{p - 1}$. For $j \geq 2$ the lemma gives
$$ v\Bigl( \frac{x^j}j \Bigr) \geq jm - \frac{e(j - 1)}{p - 1} = m + (j - 1)\Bigl( m - \frac e{p - 1} \Bigr) > m . $$ {#eq:lcdv-log-size}
So the first term of the logarithm is the largest, and $v(\log(1 + x)) = m$. This is the second claim of part 2. It shows that $\log$ is injective on $U_K^{(n)}$ and maps it into $\mathfrak{m}_K^n$. It shows that $\log$ is continuous at $1$, and a homomorphism that is continuous at $1$ is continuous.

**Part 2, the inverse.** Let $\delta = m - \frac e{p - 1} > 0$ with $m = v(x) \geq n$. The terms of $y = \exp x - 1$ satisfy
$$ v\Bigl( \frac{x^j}{j!} \Bigr) \geq m + (j - 1)\delta \qquad (j \geq 1) , $$ {#eq:lcdv-exp-size}
so $\exp x \in U_K^{(n)}$. In $\mathbb{Q}[[X]]$ we have $\log(\exp X) = X$, since both sides have constant term $0$ and derivative $1$. To put $x$ into this identity we expand
$$ \frac{y^r}r = \sum_{j_1, \dots, j_r \geq 1} \frac1r \prod_{i = 1}^r \frac{x^{j_i}}{j_i!} . $$
Let $J = j_1 + \dots + j_r$. By @eq:lcdv-exp-size and the first bound of the lemma such a term has at least the valuation
$$ rm + (J - r)\delta - \frac{e(r - 1)}{p - 1} = m + (J - 1)\delta . $$
There are only finitely many tuples with a given $J$. So the terms go to $0$ and can be summed in any order, and $\log(\exp x) = x$. So $\log$ maps $U_K^{(n)}$ onto $\mathfrak{m}_K^n$, and the inverse map is $\exp$. The inverse is continuous, since $v(\exp x - 1) = v(x)$.

**Part 3.** If $\zeta \in U_K^{(1)}$ has the finite order $m$, then $m\log\zeta = \log 1 = 0$, so $\log\zeta = 0$. Conversely let $\log u = 0$ with $u \in U_K^{(1)}$. By @lem:lcdv-p-power the $p$-th power raises the level, so $u^{p^s} \in U_K^{(n)}$ for some $s$ and an $n$ as in part 2. The logarithm of $u^{p^s}$ is $p^s\log u = 0$, and $\log$ is injective on $U_K^{(n)}$. So $u^{p^s} = 1$. A root of unity of $p$-power order is in $U_K^{(1)}$, because $k^\times$ has no element of order $p$.
:::

Since $\exp$ is the inverse of a homomorphism, we have $\exp(x + y) = \exp x\exp y$ on its domain.

::: example ex:lcdv-log-six (The logarithm of 6 in $\mathbb{Q}_5$)
With $x = 5$ the terms are $5$, $-\frac{25}2$, $\frac{125}3$, $-\frac{625}4$, $\frac{5^5}5 = 5^4$, and so on. Their valuations are $1, 2, 3, 4, 4, 6, 7, \ldots$ So five terms are enough modulo $5^6$. The sum is
$$ \log 6 = 0 + 1 \cdot 5 + 2 \cdot 5^2 + 4 \cdot 5^3 + 2 \cdot 5^4 + 0 \cdot 5^5 + \cdots $$
In particular $\log 6 \equiv 55 \pmod{125}$. The rule $v(\log u) = v(u - 1)$ holds, since both are $1$. For $6^5$ the logarithm is $5\log 6$, and this explains the table of @sec:lcdv-opening: $v(6^{5^n} - 1) = v(5^n\log 6) = n + 1$.
:::

::: example ex:lcdv-log-minus-one (A series with the sum 0)
In $\mathbb{Q}_2$ the unit $-1 = 1 - 2$ is a root of unity, so $\log(-1) = 0$. The series is
$$ 0 = -\log(-1) = 2 + \frac{2^2}2 + \frac{2^3}3 + \frac{2^4}4 + \cdots $$ {#eq:lcdv-two-series}
So the rational numbers $\sum_{n \leq N} 2^n/n$ are divisible by high powers of $2$. For $N = 10$, $20$ and $39$ the exponents of $2$ are $10$, $21$ and $37$. No finite sum is $0$, since all terms are positive real numbers. This is a statement on ordinary fractions, and it is not easy to see without $\mathbb{Q}_2$.
:::

::: pitfall pit:lcdv-domains (The domains are different)
The logarithm is defined for $v(u - 1) > 0$, and the exponential only for $v(x) > \frac e{p - 1}$. In $\mathbb{Q}_2$ the number $\log 3$ is defined, and it has valuation $2$. So $\exp(\log 3)$ is defined, but it is $-3$ and not $3$: we have $\log(-3) = \log(-1) + \log 3 = \log 3$ and $-3 \in 1 + 4\mathbb{Z}_2$. The formula $\exp(\log u) = u$ holds only on $U_K^{(n)}$ with $n > \frac e{p - 1}$. The series of $\exp 1$ does not converge in $\mathbb{Q}_p$ (@exr:padl-exponential).
:::

::: check chk:lcdv-logarithm
1. For which $x \in \mathbb{Q}_3$ is $\exp x$ defined, and for which $u$ is $\log u$ defined?
2. How many terms of the series give $\log 8$ in $\mathbb{Q}_7$ modulo $7^4$?
3. Compute $\log 11$ in $\mathbb{Q}_5$ modulo $125$. Which $a$ modulo $25$ satisfies $6^a \equiv 11 \pmod{125}$?
:::
