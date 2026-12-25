---
title: Complete sums
---

A sum over all classes modulo $q$ is called *complete*. The Gauss sums of Chapter 4 are complete sums, and we know their size exactly. For the next example we have only bounds.

::: definition def:anex-kloosterman (Kloosterman sum)
Let $q \ge 1$, $a$ and $b$ be integers. The **Kloosterman sum** is
$$ S(a, b; q) = \sum_{\substack{x \bmod q \\ \gcd(x, q) = 1}} e\Big( \frac{ax + b\bar x}{q} \Big) , \qquad x \bar x \equiv 1 \pmod q . $$ {#eq:anex-kloosterman-sum}
:::

For $q = 7$ the inverses of $1, \dots, 6$ are $1, 4, 5, 2, 3, 6$, and $S(1, 1; 7) = 2 \cos \frac{4\pi}{7} + 4 \cos \frac{2\pi}{7} = 2.0489$.

## A bound with the fourth moment

Kloosterman's idea is to add the fourth powers of all sums with the modulus $p$. This needs only the count of the solutions of two equations.

::: theorem thm:anex-kloosterman (Kloosterman)
Let $p$ be a prime, and let $a$ and $b$ be integers that are not both divisible by $p$. Then
$$ |S(a, b; p)| < 2^{1/4} \, p^{3/4} . $$ {#eq:anex-kloosterman}
:::

::: proof
If $p$ divides one of $a$ and $b$, then $S(a, b; p)$ is the sum of $e(\frac xp)$ over $x \not\equiv 0$, and this is $-1$. For $p = 2$ there is only one term. Let $p$ be odd and $p \nmid ab$. Putting $ux$ in place of $x$ gives $S(a, b; p) = S(ua, \bar u b; p)$ for $p \nmid u$. So $S(a, b; p) = S(1, ab; p)$, and each value $S(1, c; p)$ comes from $p - 1$ pairs $(a, b)$.

*Step 1: counting.* Expand $|S|^4 = S S \bar S \bar S$ and add over all $a$ and $b$ modulo $p$. The sum over $a$ is $p$ or 0, and so is the sum over $b$. The result is $p^2 A$, where $A$ is the number of $(x_1, x_2, x_3, x_4)$ with all $x_i \not\equiv 0$, $x_1 + x_2 \equiv x_3 + x_4$ and $\bar x_1 + \bar x_2 \equiv \bar x_3 + \bar x_4$. Let $s \equiv x_1 + x_2$. If $s \equiv 0$, then $x_2 \equiv -x_1$ and $x_4 \equiv -x_3$, and both equations hold. These are $(p - 1)^2$ solutions. If $s \not\equiv 0$, the second equation says $\frac{s}{x_1 x_2} \equiv \frac{s}{x_3 x_4}$, so $x_1 x_2 \equiv x_3 x_4$. Then $x_3, x_4$ are the zeros of the same quadratic polynomial as $x_1, x_2$, so they are $x_1, x_2$ in one of the two orders. There are $p - 1$ pairs with $x_1 = x_2$, each with one solution, and $(p - 1)(p - 3)$ other pairs, each with two. Together $A = 3 (p - 1)(p - 2)$.

*Step 2: one sum.* In the sum over $a$ and $b$ the pair $a = b = 0$ gives $(p - 1)^4$. The $2(p - 1)$ pairs with one zero give 1 each. The other pairs give $(p - 1) \sum_c S(1, c; p)^4$. So
$$ \sum_{c = 1}^{p - 1} |S(1, c; p)|^4 = 3p^2 (p - 2) - (p - 1)^3 - 2 = 2p^3 - 3p^2 - 3p - 1 < 2p^3 . $$ {#eq:anex-fourth-moment}
Each term is less than $2p^3$.
:::

Weil proved $|S(a, b; p)| \le 2\sqrt p$ for $p \nmid ab$ [@weil1948]. We state this without proof. The fourth moment shows that the exponent $\frac12$ is the best possible. For $p = 7$ the bound is $2 \sqrt 7 = 5.2915$. For $p = 1009$ the largest value is $62.92$, and $2 \sqrt p = 63.53$ (@fig:anex-kloosterman).

::: figure fig:anex-kloosterman {fig=t3-anex-kloosterman width=0.8}
The numbers $\frac{S(1, b; p)}{2 \sqrt p}$ for $p = 1009$ and $b = 1, \dots, 1008$ as a histogram. They lie between $-1$ and 1, and the histogram is close to a half ellipse (dashed).
:::

## From a complete sum to a short sum

::: lemma lem:anex-completion (Completion)
Let $q \ge 2$, let $g \colon \mathbb{Z} \to \mathbb{C}$ have the period $q$, and let $\hat g(h) = \sum_{n \bmod q} g(n) e(\frac{hn}{q})$. For an interval $I$ with at most $N$ integers
$$ \Big|\sum_{n \in I} g(n) \Big| \le \frac Nq \, |\hat g(0)| + (1 + \log q) \max_{h \not\equiv 0} |\hat g(h)| . $$ {#eq:anex-completion}
:::

::: proof
We have $g(n) = \frac1q \sum_{h \bmod q} \hat g(h) e(-\frac{hn}{q})$. Add over $n \in I$. The class $h = 0$ gives the first term. For $1 \le |h| \le \frac q2$ the sum of $e(-\frac{hn}{q})$ over $n \in I$ is at most $\frac{q}{2|h|}$ in absolute value by @lem:anex-geometric. So the other classes give at most $\max |\hat g(h)| \cdot \sum_{1 \le h \le q/2} \frac1h$, and this sum is at most $1 + \log q$.
:::

::: example ex:anex-inverses (Inverses of small numbers)
Let $p \nmid b$, and let $g(n) = e(\frac{b \bar n}{p})$ for $p \nmid n$ and $g(n) = 0$ for $p \mid n$. Then $\hat g(h) = S(h, b; p)$ and $\hat g(0) = -1$. For $N \le p$ we get $\sum_{n \in I, \, p \nmid n} e(\frac{b \bar n}{p}) = O(p^{3/4} \log p)$. With Weil's bound the exponent is $\frac12$.
:::

For a character $g = \chi$ the lemma gives the inequality of Pólya and Vinogradov (@thm:anch-polya-vinogradov) again. Burgess found bounds for shorter sums [@burgess1962]. For a prime $p$, a character $\chi \neq \chi_0$ modulo $p$, an integer $r \ge 1$ and $\varepsilon > 0$ the sum of $\chi(n)$ over $N$ consecutive integers $n$ is $O_{\varepsilon, r}(N^{1 - \frac1r} \, p^{\frac{r + 1}{4r^2} + \varepsilon})$. We state this without proof. For $N = p^{1/4 + \delta}$ and large $r$ it is better than the trivial bound.

::: check chk:anex-complete
1. Compute $S(1, 1; 5)$ from the definition.
2. Which sum $\hat g(h)$ appears in @lem:anex-completion for $g(n) = e(\frac{n^2}{q})$, and what is its size for an odd prime $q$?
:::
