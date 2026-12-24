---
title: Prime degree with two nonreal roots
---

The proof for $x^5 - 4x + 2$ used three facts: the degree is a prime, the polynomial is irreducible, and exactly two roots are not real. Nothing else about the polynomial entered. This section states the general theorem and builds such a polynomial in every prime degree.

## The theorem

::: theorem thm:quin-prime-two-nonreal (Prime degree with exactly two nonreal roots)
Let $p$ be a prime and let $f \in \mathbb{Q}[x]$ be irreducible of degree $p$, with exactly two nonreal roots in $\mathbb{C}$. Then the Galois group of $f$ over $\mathbb{Q}$ is $S_p$. If $p \ge 5$, then $f$ is not solvable by radicals.
:::

::: proof
Let $G$ be the Galois group, acting on the $p$ roots. Since $f$ is irreducible, $p$ divides $\lvert G\rvert$ (@prop:ftgt-transitive), so $G$ has an element of order $p$ (@thm:act-cauchy). In $S_p$ an element of order $p$ is a $p$-cycle, because the least common multiple of its cycle lengths is $p$ and no cycle is longer than $p$. Complex conjugation restricts to a transposition in $G$ (@prop:quin-conjugation). By @prop:quin-cycle-transposition, $G = S_p$. For $p \ge 5$ the group $S_p$ is not solvable (@thm:solv-sn), and Galois's criterion (@thm:kumm-criterion) finishes the proof.
:::

::: lean thm:quin-prime-two-nonreal
:::

The hypothesis on the roots cannot be weakened to "some nonreal roots". With four nonreal roots, conjugation is a product of two transpositions, and the group generated with a 5-cycle may be $D_5$, as for $x^5 - 5x + 12$ (@sec:quin-solvable). The degree must also be prime. In degree 4 a 4-cycle and a transposition can generate a group of order 8.

## A polynomial in each prime degree

For every prime $p \ge 5$ there is an irreducible polynomial of degree $p$ with exactly $p - 2$ real roots. The construction starts from a polynomial whose real roots are known exactly and then moves it down a little.

::: proposition prop:quin-build-prime (Polynomials with group $S_p$) {lean="none: the proof is long and is left to a later pass"}
Let $p \ge 5$ be prime and $m = (p - 3)/2$. Put
$$
g(x) = (x^2 + 2)\, x\, (x^2 - 2^2)(x^2 - 4^2) \cdots (x^2 - (2m)^2),
$$
a polynomial of degree $2 + 1 + 2m = p$ with integer coefficients. For every large enough odd integer $N$, the polynomial $f = N g - 2$ is irreducible over $\mathbb{Q}$ and has exactly two nonreal roots. So its Galois group is $S_p$.
:::

::: proof
The real roots of $g$ are the $p - 2$ even integers $0, \pm 2, \dots, \pm 2m$, and $g$ changes sign at each of them. At the odd integers between them $g$ is a nonzero integer, so $\lvert g(k)\rvert \ge 1$ there. For $N \ge 3$ the value $N g(k) - 2$ has the sign of $g(k)$ at each odd $k$ with $\lvert k\rvert \le 2m + 1$. Between consecutive odd integers $k < k + 2$ in that range, $g$ has exactly one simple root, so $g(k)$ and $g(k + 2)$ have opposite signs. The odd integers from $-(2m + 1)$ to $2m + 1$ cut off $2m + 1 = p - 2$ such intervals, and $f$ changes sign on each. So $f$ has at least $p - 2$ real roots, one in each interval.

Next, $f$ has at most $p - 2$ real roots. Write $\alpha_1, \dots, \alpha_p$ for the roots of $f$ in $\mathbb{C}$. The roots of $g$ are $\beta_j = 0, \pm 2, \dots, \pm 2m$ and $\pm i\sqrt 2$. Since $f = N g - 2$ has the same leading coefficient $N$ and the same coefficients in degrees $p - 1$ and $p - 2$ as $Ng$, the first two power sums agree:
$$
\sum_k \alpha_k = \sum_j \beta_j = 0, \qquad \sum_k \alpha_k^2 = \sum_j \beta_j^2 = 2\sum_{n=1}^{m} (2n)^2 - 4.
$$
Here $p - 2 \ge 1$ is used: the constant term $-2$ sits in degree 0, below degree $p - 2$. As $N \to \infty$ the roots of $f$ tend to the roots of $g$, since $f/N \to g$ coefficientwise. So for large $N$ the $p - 2$ real roots found above lie within a small distance $\eta$ of the even integers. Their squares then sum to at least $2\sum (2n)^2 - \varepsilon$, where $\varepsilon$ is small with $\eta$. If all $p$ roots were real, the two remaining roots would have squares summing to at most $-4 + \varepsilon < 0$. That is impossible for real numbers. So exactly two roots are nonreal.

Finally, $f = N g - 2$ is Eisenstein at 2 when $N$ is odd. Every coefficient of $g$ below the top is even, since each factor $x^2 - (2n)^2$ and $x^2 + 2$ has even lower coefficients. The leading coefficient $N$ is odd, and the constant term $N g(0) - 2 = -2$ is not divisible by 4. So $f$ is irreducible (@thm:irrt-eisenstein), and @thm:quin-prime-two-nonreal gives the group.
:::

For small primes $N = 1$ already works, checked by the Sturm count of @alg:quin-sturm. For $p = 5$, $g = (x^2 + 2)\,x\,(x^2 - 4)$ and
$$
f = x^5 - 2x^3 - 8x - 2,
$$
with real roots near $-1.9556$, $-0.2464$ and $2.0394$. For $p = 7$,
$$
f = x^7 - 18x^5 + 24x^3 + 128x - 2,
$$
with five real roots near $-4.0$, $-2.0$, $0.016$, $2.0$ and $4.0$, and the nonreal pair $-0.0046 \pm 1.4142\,i$ (@fig:quin-prime-degree). For $p = 11$ the polynomial $x^{11} - 118x^9 + 4128x^7 - 43744x^5 + 42496x^3 + 294912x - 2$ has nine real roots. All three are Eisenstein at 2, so each has the full symmetric group.

::: figure fig:quin-prime-degree {fig=a5-quin-prime-degree width=0.95}
The septic $x^7 - 18x^5 + 24x^3 + 128x - 2$. Left: the graph, scaled down by 1000, crosses the axis near $-4, -2, 0, 2, 4$; the hollow points mark the even integers, roots of $g$. Right: the seven roots in the plane. Five lie on the real axis, and the pair near $\pm i\sqrt 2$ comes from the factor $x^2 + 2$. Conjugation swaps that pair, a transposition.
:::

So the Abel-Ruffini theorem has explicit witnesses in every prime degree $p \ge 5$. A polynomial of degree $n$ with group $S_n$ exists for every $n$, prime or not. The proof uses Hilbert's irreducibility theorem (@prop:cgal-hilbert-irreducibility).

::: check chk:quin-prime-degree
1. Write down $g$ and $f = g - 2$ for $p = 5$ in the construction above. Is $f$ Eisenstein at 2?
2. Why does the proof of @thm:quin-prime-two-nonreal fail for an irreducible quartic with two nonreal roots?
3. An irreducible quintic over $\mathbb{Q}$ has five real roots. Does the argument decide its group?
:::
