---
title: Functions with a certificate
---

Many functions of combinatorics are not defined on a vector space, so convexity has no meaning for them. But a value $f(x)$ often has a certificate: a list of the coordinates that matter for it, with weights that say how much. If $y$ agrees with $x$ on the coordinates that matter, then $f(y)$ cannot be much smaller than $f(x)$. The convex distance is made for such functions, because it allows different weights for each $x$.

::: theorem thm:tcd-weights (Functions with weights) {lean="none: rests on thm:tcd-talagrand"}
Let $f : S \to \mathbb{R}$ be a Borel function and let $\sigma > 0$. Suppose that for each $x \in S$ there is a vector $\alpha(x) \in \mathbb{R}^n$ with $\alpha_i(x) \ge 0$ and $\lvert \alpha(x) \rvert \le \sigma$, such that
$$ f(x) \le f(y) + \sum_{i=1}^n \alpha_i(x) \, \mathbf{1}_{x_i \ne y_i} \qquad \text{for all } y \in S . $$ {#eq:tcd-weights}
Let $Mf$ be a median of $f(X)$. Then for each $t \ge 0$
$$ \mathbb{P}\big( f(X) \ge Mf + t \big) \le 2e^{-t^2/(4\sigma^2)} , \qquad \mathbb{P}\big( f(X) \le Mf - t \big) \le 2e^{-t^2/(4\sigma^2)} . $$ {#eq:tcd-weights-tails}
:::

The weights depend on $x$ and not on $y$. We do not ask that $\alpha$ is a measurable function of $x$. Bounded differences are the special case $\alpha_i(x) = c_i$, with $\sigma^2 = \sum c_i^2$.

::: proof
Let $a \in \mathbb{R}$ and $t > 0$, and let $A = \{ f \le a \}$ and $D = \{ f \ge a + t \}$. Suppose that both sets are nonempty, and let $x \in D$. For all $y \in A$, @eq:tcd-weights gives $\sum_i \alpha_i(x) \mathbf{1}_{x_i \ne y_i} \ge f(x) - f(y) \ge t$. So $\alpha(x) \ne 0$. Use $\alpha(x)/\lvert \alpha(x) \rvert$ in @def:tcd-convex-distance to get
$$ d_T(x, A) \ge \frac{t}{\lvert \alpha(x) \rvert} \ge \frac t\sigma . $$
By @cor:tcd-borel, $\mathbb{P}(f \le a) \, \mathbb{P}(f \ge a + t) \le e^{-t^2/(4\sigma^2)}$. This is trivial if one of the sets is empty. The level $a = Mf$ gives the upper tail, and $a = Mf - t$ gives the lower tail. For $t = 0$ both bounds are $2$.
:::

The two tails come from two different sets $A$. For the upper tail $A$ is the set of the points below the median, and for the lower tail it is the set of the points far below the median. In both cases the weights belong to the point with the larger value.

## Weights that depend on the value

For a function that counts something, the length of $\alpha(x)$ often grows with $f(x)$.

::: proposition prop:tcd-self (Weights bounded by the function) {lean="none: rests on thm:tcd-talagrand"}
Let $f : S \to [0, \infty)$ be a Borel function that satisfies @eq:tcd-weights with $\alpha_i(x) \ge 0$ and $\lvert \alpha(x) \rvert^2 \le f(x)$. Then for $a \ge 0$ and $t > 0$
$$ \mathbb{P}\big( f(X) \le a \big) \, \mathbb{P}\big( f(X) \ge a + t \big) \le \exp\Big( -\frac{t^2}{4(a + t)} \Big) . $$ {#eq:tcd-self}
In particular, $\mathbb{P}(f(X) \ge Mf + t) \le 2 e^{-t^2/(4(Mf + t))}$, and $\mathbb{P}(f(X) \le Mf - t) \le 2e^{-t^2/(4Mf)}$ if $Mf > 0$.
:::

::: proof
Let $A = \{ f \le a \}$ be nonempty, and let $f(x) \ge a + t$. For all $y \in A$ the sum in @eq:tcd-weights is at least $f(x) - a > 0$. Divide by $\lvert \alpha(x) \rvert \le \sqrt{f(x)}$:
$$ d_T(x, A) \ge \frac{f(x) - a}{\sqrt{f(x)}} = \sqrt{f(x)} - \frac a{\sqrt{f(x)}} \ge \sqrt{a + t} - \frac a{\sqrt{a + t}} = \frac t{\sqrt{a + t}} , $$
because the difference increases with $f(x)$. Now @cor:tcd-borel gives @eq:tcd-self. The levels $a = Mf$ and $a = Mf - t$ give the two tails. For $t > Mf$ the lower tail is $0$, since $f \ge 0$.
:::

The number of the coordinates with $x_i = 1$ in $\{0, 1\}^n$ is an example, with $\alpha_i(x) = x_i$. The bound for the upper tail then has a form similar to Bernstein's inequality (@thm:sgv-bernstein-bounded), with the median in the place of the variance.

## Increasing subsequences

Let $X_i = (U_i, V_i)$ be $n$ independent uniform points of the square $[0, 1]^2$. An increasing chain is a set of these points in which $U_i < U_j$ implies $V_i < V_j$ and no two points have a coordinate in common. Let $L_n$ be the largest size of an increasing chain. @fig:tcd-increasing shows one sample. If we sort the points by the first coordinate, their second coordinates are in a uniform random order. So $L_n$ has the law of the length of a [[longest-increasing-subsequence|longest increasing subsequence]] of a random permutation of $n$ numbers.

::: figure fig:tcd-increasing {fig=p8-tcd-increasing width=1.0 panels=2}
Left: $200$ random points of the square and an increasing chain with the largest size, CHAIN points. Right: the values of $L_n$ in $2{,}000$ samples with $n = 10^4$. The median is LISMED. The bar below the axis is the interval from @cor:tcd-increasing that has a probability of at least $0.95$.
:::

::: corollary cor:tcd-increasing (Fluctuations of the longest chain) {lean="none: rests on thm:tcd-talagrand"}
Let $M$ be a median of $L_n$. Then $1 \le M \le 3 \sqrt n$, and for $t > 0$
$$ \mathbb{P}(L_n \ge M + t) \le 2e^{-t^2/(4(M + t))} , \qquad \mathbb{P}(L_n \le M - t) \le 2e^{-t^2/(4M)} . $$ {#eq:tcd-increasing}
In particular $\mathbb{P}\big( \lvert L_n - M \rvert \ge s n^{1/4} \big) \le 4e^{-s^2/16}$ for $0 \le s \le n^{1/4}$.
:::

::: proof
*The weights.* For $x \in ([0, 1]^2)^n$ let $L(x)$ be the largest size of a chain. It is a Borel function, because each of the finitely many sets of indices is a chain on a Borel set. Choose a largest chain $I(x)$, and let $\alpha_i(x) = 1$ for $i \in I(x)$ and $0$ otherwise. For any $y$ the indices $i \in I(x)$ with $x_i = y_i$ form a chain of $y$, so $L(y) \ge L(x) - \sum_i \alpha_i(x) \mathbf{1}_{x_i \ne y_i}$. This is @eq:tcd-weights, and $\lvert \alpha(x) \rvert^2 = L(x)$. So @prop:tcd-self gives @eq:tcd-increasing.

*The median.* Since $L_n \ge 1$, also $M \ge 1$. For $n = 1$ the median is $1$. Let $n \ge 2$ and $k = \lceil 3\sqrt n \rceil$, so $k \ge 5$. A fixed set of $k$ indices is a chain with the probability $1/k!$. By the union bound and $k! \ge (k/e)^k$
$$ \mathbb{P}(L_n \ge k) \le \binom nk \frac1{k!} \le \frac{n^k}{(k!)^2} \le \Big( \frac{e^2n}{k^2} \Big)^k \le \Big( \frac{e^2}9 \Big)^5 < 0.38 . $$
If a median were above $3 \sqrt n$, then $L_n \ge k$ would have at least the probability $\frac12$.

*The window.* For $t = sn^{1/4} \le \sqrt n$ we have $M + t \le 4 \sqrt n$, so both exponents are at most $-\frac{s^2 \sqrt n}{16 \sqrt n}$. For $s = 0$ the bound is trivial.
:::

So $L_n$ has the order $\sqrt n$ at most, and its fluctuations have at most the order $n^{1/4}$. Bounded differences give only the order $\sqrt n$ for the fluctuations, because all $n$ points can matter. The certificate has only $L_n$ points.

::: example ex:tcd-lis (Ten thousand points)
In $2{,}000$ samples with $n = 10^4$ the median of $L_n$ was LISMED, and the standard deviation was LISSD. With $M = LISMED$ the upper bound in @eq:tcd-increasing is $0.025$ for $t = 67.4$, and the lower one for $t = 58.0$. So $L_n$ is in an interval of the length $125$ with a probability of at least $0.95$. In the samples, 95 percent of the values are in the interval from LISQLO to LISQHI.
:::

::: check chk:tcd-certificate
1. Let $f(x) = \max_i x_i$ on $[0, 1]^n$. Find weights with $\sigma = 1$.
2. Why is $\alpha_i(x) = 1$ for all $i$ also a valid choice for the longest chain, and what does it give?
3. In which place does the proof of @prop:tcd-self use the lower bound $f(x) \ge a + t$ a second time?
:::
