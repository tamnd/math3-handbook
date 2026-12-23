---
title: Does the average settle?
---

Let $Tx = 2x \bmod 1$ on $[0, 1)$, and let $f$ be the indicator function of $[\frac12, 1)$. The binary digit number $n + 1$ of $x$ is $f(T^n x)$. So the share of the digit $1$ among the first $N$ digits is the mean of $f$ over the first $N$ points of the orbit.

::: definition def:bkh-averages (Sums and averages along orbits)
Let $f : X \to \mathbb{C}$ be a measurable function on a system. For $N \ge 1$ put
$$ S_N f(x) = \sum_{n=0}^{N-1} f(T^n x) , \qquad A_N f(x) = \frac1N S_N f(x) , $$ {#eq:bkh-average}
and $S_0 f = 0$. The number $A_N f(x)$ is the [[birkhoff-average|time average]] of $f$ over the first $N$ points of the orbit of $x$.
:::

The first $M + N$ points are $M$ points and then $N$ more, so
$$ S_{M+N} f = S_M f + (S_N f) \circ T^M . $$ {#eq:bkh-cocycle}

The digit number $n$ of the fourth number of @fig:bkh-opening is $1$ if $4^j \le n < 2 \cdot 4^j$ for some $j \ge 0$, and $0$ if not. The table lists the shares $A_N f(x)$ for the four numbers.

| Number | $N = 10$ | $N = 100$ | $N = 1000$ | $N = 10^4$ |
| --- | --- | --- | --- | --- |
| $\frac13$ | $0.5$ | $0.5$ | $0.5$ | $0.5$ |
| $\frac17$ | $0.3$ | $0.33$ | $0.333$ | $0.3333$ |
| $\sqrt2 - 1$ | $0.4$ | $0.53$ | $0.493$ | $0.5031$ |
| the number with blocks | $0.5$ | $0.58$ | $0.341$ | $0.5461$ |

The table cannot tell whether the third row has a limit, since a limit does not depend on the first $10^4$ digits. For the last row we can decide by hand.

::: example ex:bkh-blocks (A number without a limit)
Among the first $4^{j+1} - 1$ digits of the fourth number there are $1 + 4 + \dots + 4^j = \frac{4^{j+1} - 1}{3}$ ones, so the share is $\frac13$. The ones among the first $2 \cdot 4^j - 1$ digits are the same ones, and the share is $\frac{4^{j+1} - 1}{3 (2 \cdot 4^j - 1)}$. This tends to $\frac23$. So the averages of $f$ have no limit at this point.
:::

The averages still have no limit if we change digits at the places $10, 10^2, 10^3, \dots$ only. So there are uncountably many numbers like this one. A theorem that holds at each point is impossible, even for the doubling map. We ask for the limit at almost every point, or for a limit in $L^2$.

What can the limit be? Suppose that $f$ is bounded and that $A_N f(x) \to f^*(x)$ for almost every $x$. By @eq:bkh-average,
$$ A_N f(Tx) - A_N f(x) = \frac{f(T^N x) - f(x)}{N} \to 0 , $$
so $f^*(Tx) = f^*(x)$: the limit is invariant. Let $A$ be a set with $T^{-1}A = A$. Then $1_A \cdot (f \circ T^n) = (1_A f) \circ T^n$, and by @prop:mps-integral each $A_N f$ has the same integral over $A$ as $f$. By dominated convergence $\int_A f^* \, d\mu = \int_A f \, d\mu$. These two properties leave one candidate.

::: definition def:bkh-invariant-algebra (Invariant sets)
The **invariant σ-algebra** of a system is $\mathcal{I} = \{ A \in \mathcal{B} : T^{-1}A = A \}$.
:::

This family contains $X$, complements and countable unions, so it is a σ-algebra. The candidate for the limit is the [[conditional-expectation-sigma-algebra|conditional expectation]] $\mathbb{E}[f \mid \mathcal{I}]$ on the probability space $(X, \mathcal{B}, \mu)$. Many functions satisfy $f \circ T = f$ only almost everywhere. The next lemma says that this makes no difference.

::: lemma lem:bkh-invariant (Invariance and null sets)
1. A measurable $g : X \to \mathbb{C}$ satisfies $g \circ T = g$ at each point exactly if it is $\mathcal{I}$-measurable.
2. If $g \circ T = g$ almost everywhere, then $g = g^*$ almost everywhere for some $\mathcal{I}$-measurable $g^*$.
3. If $f$ is integrable, then $\mathbb{E}[f \circ T \mid \mathcal{I}] = \mathbb{E}[f \mid \mathcal{I}]$ almost everywhere.
4. The system is ergodic exactly if $\mathbb{E}[f \mid \mathcal{I}] = \int f \, d\mu$ almost everywhere for each integrable $f$.
:::

::: proof
1. If $g \circ T = g$, then $T^{-1}\{ g \in E \} = \{ g \in E \}$ for each Borel set $E$. Conversely, let $g$ be $\mathcal{I}$-measurable and $x \in X$. The set $A = \{ y : g(y) = g(x) \}$ lies in $\mathcal{I}$ and contains $x$. So $x \in T^{-1}A$, and $g(Tx) = g(x)$.
2. Take real and imaginary parts, so that $g$ is real. Let $g^*(x) = \limsup_n g(T^n x)$ where this is finite and $g^*(x) = 0$ elsewhere. Then $g^* \circ T = g^*$ at each point. The set where $g \circ T^{n+1} = g \circ T^n$ for all $n \ge 0$ has the measure $1$, since $T$ keeps $\mu$. On this set $g^* = g$.
3. Both sides are $\mathcal{I}$-measurable. For $A \in \mathcal{I}$ we have $\int_A f \circ T \, d\mu = \int (1_A f) \circ T \, d\mu = \int_A f \, d\mu$.
4. In an ergodic system $\mathbb{E}[f \mid \mathcal{I}]$ is invariant, so it is constant almost everywhere by @thm:mps-ergodic-forms, and its integral is $\int f \, d\mu$. Conversely, if $A \in \mathcal{I}$, then $1_A = \mathbb{E}[1_A \mid \mathcal{I}] = \mu(A)$ almost everywhere. So $\mu(A)$ is $0$ or $1$.
:::

The doubling map is ergodic (@prop:mps-doubling). So the candidate for the share of the digit $1$ is the constant $\int f \, dm = \frac12$, and the numbers $\frac17$ and @ex:bkh-blocks are exceptions. The chapter proves this in three steps. @sec:bkh-mean proves convergence in $L^2$. @sec:bkh-maximal bounds the largest average, and @sec:bkh-pointwise gets the limit at almost every point from this bound.

::: check chk:bkh-opening
1. What is the limit of the share of the digit $1$ for $\frac15$?
2. Find $\mathcal{I}$ for the identity map, and $\mathbb{E}[f \mid \mathcal{I}]$.
3. Let $T$ be the map $x \mapsto 1 - x$ on $[0, 1]$ with $m$. Find $\mathbb{E}[f \mid \mathcal{I}]$ for $f(x) = x^2$.
:::
