---
title: Kolmogorov's law
---

By @eq:dnkc-donsker-line the largest distance $\sqrt n \, \sup_t \lvert F_n(t) - F(t) \rvert$ has the limit law of $\sup \lvert B \rvert$ if $F$ is continuous. We find this law by counting. Two samples of the same size lead to paths that we can count, and their limit is a statement on $B$. Then the limit laws for one sample and for samples of different sizes follow.

## Two samples of the same size

::: theorem thm:dnkc-two-samples (The exact law for two samples) {lean="none: Mathlib has no count of paths between two lines"}
Let $X_1, \ldots, X_n, Y_1, \ldots, Y_n$ be independent with one continuous distribution function, and let $D$ be the largest distance between the empirical distribution functions of the two samples. For whole $k$ with $1 \le k \le n$
$$ P \Big( D \ge \frac kn \Big) = \frac{2}{\binom{2n}{n}} \sum_{j=1}^{\lfloor n/k \rfloor} (-1)^{j+1} \binom{2n}{n + jk} . $$ {#eq:dnkc-two-samples}
:::

::: proof
With the chance $1$ all $2n$ values are different. Read them in increasing order, and draw a path with a step $+1$ for each $X_i$ and $-1$ for each $Y_i$. Between two values the height of the path is $n$ times the difference of the two empirical distribution functions. The path goes from $0$ to $0$ in $2n$ steps, and all $\binom{2n}{n}$ such paths have the same chance. So we count the paths that touch the line at the height $k$ or the line at $-k$.

*Inclusion and exclusion.* Write down the sign of the line for each touch in the order of time, and leave out each sign that repeats the one before it. This gives the *word* of the path, for example $+ - +$. For $j \ge 1$ let $A_j$ be the set of the paths with times $t_1 < \cdots < t_j$ at which the heights are $k, -k, k, \ldots$, in turn and beginning with $k$. Let $B_j$ be the same set beginning with $-k$. Let the word of a path have the length $m \ge 1$. If it begins with $+$, the path lies in $A_1, \ldots, A_m$ and in $B_1, \ldots, B_{m-1}$, and in no other of these sets. If it begins with $-$, exchange $A$ and $B$. The sum $1 - 1 + 1 - \cdots$ of $m$ terms is $1$ for odd $m$ and $0$ for even $m$, and exactly one of $m$ and $m - 1$ is odd. So for every path with a touch
$$ \sum_{j \ge 1} (-1)^{j+1} ( \mathbf{1}_{A_j} + \mathbf{1}_{B_j} ) = 1 , $$
and for a path with no touch the sum is $0$. We add over all paths: the number of paths with a touch is $\sum_j (-1)^{j+1} ( \lvert A_j \rvert + \lvert B_j \rvert )$.

*Repeated reflection.* We show that $\lvert A_j \rvert$ is the number of the paths with $2n$ steps from $0$ to the height $2jk$. For a path in $A_j$ let $\tau_1$ be the first time at the height $k$, let $\tau_2$ be the first time after $\tau_1$ at $-k$, and so on up to $\tau_j$. For $i < j$ multiply the steps between $\tau_i$ and $\tau_{i+1}$ by $(-1)^i$, and the steps after $\tau_j$ by $(-1)^j$ (@fig:dnkc-reflections). From $\tau_i$ to $\tau_{i+1}$ the old path changes by $(-1)^i \, 2k$, so the new one rises by $2k$. After $\tau_j$ the new path rises by $k$. So it has the height $(2i - 1) k$ at $\tau_i$, for the first time, and it ends at $2jk$. Conversely, each path from $0$ to $2jk$ passes the heights $k, 3k, \ldots, (2j-1)k$ in this order. The first times there are the $\tau_i$, and the same multiplication gives back one path in $A_j$.

A path from $0$ to $2jk$ has $n + jk$ steps up. So $\lvert A_j \rvert = \binom{2n}{n + jk}$, which is $0$ for $jk > n$, and $\lvert B_j \rvert = \lvert A_j \rvert$ by the symmetry between $+$ and $-$.
:::

For $j = 1$ this is the reflection principle (@thm:reflection-principle).

::: figure fig:dnkc-reflections {fig=p7-dnkc-reflections width=0.95}
A path with $24$ steps that touches the line at $k = 3$ and later the line at $-3$ (thick). Its word is $+ -$. After the first touch the thin solid path is the mirror image at the height $3$; it ends at $2k = 6$. After the second touch the dashed path is a mirror image of the thin one at the height $9$; it ends at $4k = 12$.
:::

::: example ex:dnkc-five-sets (One path in five sets)
A path with the word $+ - +$ lies in $A_1, A_2, A_3, B_1, B_2$. The signs of these sets are $+ - +$ and $+ -$, with the sum $1$. A word of the length $m$ always lies in $2m - 1$ sets.
:::

## The limit

::: theorem thm:dnkc-kolmogorov (Kolmogorov's limit law) {lean="none: Mathlib has no Brownian bridge"}
Let $B$ be a Brownian bridge on $[0, 1]$. For $x > 0$
$$ P \big( \sup \lvert B \rvert > x \big) = P \big( \sup \lvert B \rvert \ge x \big) = 2 \sum_{j=1}^\infty (-1)^{j+1} e^{-2 j^2 x^2} . $$ {#eq:dnkc-kolmogorov}
Let $F$ be a continuous distribution function, and let $F_n$ and $F_m'$ be the empirical distribution functions of independent samples from $F$. Then
$$ \sqrt n \, \sup_t \lvert F_n(t) - F(t) \rvert \Rightarrow \sup \lvert B \rvert , \qquad \sqrt{\tfrac{nm}{n + m}} \, \sup_t \lvert F_n(t) - F_m'(t) \rvert \Rightarrow \sup \lvert B \rvert , $$
the second one if $n \to \infty$ and $m \to \infty$ in any way.
:::

::: proof
*A bound for the terms.* For $1 \le m \le n$
$$ \frac{\binom{2n}{n+m}}{\binom{2n}{n}} = \prod_{i=1}^m \Big( 1 - \frac{m}{n + i} \Big) \le \exp \Big( - \sum_{i=1}^m \frac{m}{n+i} \Big) \le e^{-m^2/(2n)} , $$ {#eq:dnkc-ratio}
since $n + i \le 2n$. If $m^2/n \to c$, then the logarithm of the product is $-\frac{m^2}{n} + O(m^3/n^2)$, so the quotient goes to $e^{-c}$.

*Equal samples.* Let $m = n$ and $D = \sup_t \lvert F_n(t) - F_n'(t) \rvert$. For $x > 0$ we have $\sqrt{n/2} \, D \ge x$ exactly if $n D \ge k$ for $k = \lceil x \sqrt{2n} \rceil$. In @eq:dnkc-two-samples the quotient with $m = jk$ goes to $e^{-2 j^2 x^2}$, since $k^2/n \to 2x^2$, and by @eq:dnkc-ratio it is at most $e^{-j^2 x^2}$. So by dominated convergence $P(\sqrt{n/2} \, D \ge x)$ goes to the series in @eq:dnkc-kolmogorov.

*The bridge.* Take uniform data. Then
$$ \sqrt{n/2} \, (F_n - F_n') = \tfrac1{\sqrt2} \sqrt n \, (F_n - F) - \tfrac1{\sqrt2} \sqrt n \, (F_n' - F) . $$
By part 2 of @cor:dnkc-slutsky and @prop:dnkc-mapping this goes to $(B - B')/\sqrt2$ with independent bridges $B$ and $B'$. This is a Gaussian process with continuous paths and the covariance of $B$, so it is a Brownian bridge. Hence $\sqrt{n/2} \, D \Rightarrow \sup \lvert B \rvert$. So the series is $P(\sup \lvert B \rvert \ge x)$ for each $x$ at which this function of $x$ is continuous. It is monotone, so these are all $x > 0$ up to a countable set. The series is continuous for $x > 0$, since it converges uniformly on $[x_0, \infty)$ for $x_0 > 0$. So the two agree for all $x > 0$, and no $x > 0$ has a positive chance.

*Other sizes.* The first limit law is @eq:dnkc-donsker-line with @prop:dnkc-mapping: $F$ takes all values in $(0, 1)$, so $\sup \lvert B \circ F \rvert = \sup \lvert B \rvert$. For the second one write
$$ \sqrt{\tfrac{nm}{n+m}} \, (F_n - F_m') = \sqrt{\tfrac{m}{n+m}} \sqrt n \, (F_n - F) - \sqrt{\tfrac{n}{n+m}} \sqrt m \, (F_m' - F) . $$
Each subsequence has a further one along which $\frac{n}{n+m} \to \lambda \in [0, 1]$. There the limit is $(\sqrt{1 - \lambda} \, B - \sqrt\lambda \, B') \circ F$, and this is $B \circ F$ in law for every $\lambda$.
:::

The law of $\sup \lvert B \rvert$ is the **Kolmogorov distribution**. Its distribution function is $K(x) = 1 - 2 \sum_{j \ge 1} (-1)^{j+1} e^{-2 j^2 x^2}$ for $x > 0$, as stated without proof in @eq:perm-kolmogorov. Smirnov printed a table of it [@smirnov1948].

::: example ex:dnkc-exact-limit (Exact tails and the limit)
With $x = \frac kn \sqrt{n/2}$:

| $n$ | distance | exact chance | $x$ | limit $1 - K(x)$ |
| --- | --- | --- | --- | --- |
| $20$ | $9/20$ | $0.0335$ | $1.4230$ | $0.0348$ |
| $50$ | $14/50$ | $0.0392$ | $1.4$ | $0.0397$ |
| $200$ | $28/200$ | $0.0396$ | $1.4$ | $0.0397$ |

The largest distance $14/50$ of the first section has the chance $0.0392$. The points with $1 - K(x) = 0.1$, $0.05$ and $0.01$ are $1.2238$, $1.3581$ and $1.6276$. @fig:dnkc-kolmogorov shows the laws.
:::

::: figure fig:dnkc-kolmogorov {fig=p7-dnkc-kolmogorov width=0.85}
The distribution function of $\sqrt{n/2} \, D$ for two samples of the size $n = 10$ (thin steps) and $n = 100$ (thick steps), computed from @eq:dnkc-two-samples, and the limit $K$ (smooth curve).
:::

::: example ex:dnkc-mean (The mean)
The terms of the series decrease in $j$ and change their signs, so the partial sums lie between $0$ and $2 e^{-2x^2}$. By dominated convergence we may integrate term by term:
$$ E \sup \lvert B \rvert = \int_0^\infty P(\sup \lvert B \rvert > x) \, dx = 2 \sum_{j=1}^\infty (-1)^{j+1} \frac{\sqrt{\pi/2}}{2j} = \sqrt{\frac\pi2} \, \ln 2 = 0.8687 . $$
:::

The largest value on one side needs one reflection only, and $P(\sup B > x) = e^{-2x^2}$ (@exr:dnkc-one-side).

## Bands and laws with jumps

Let $x_\alpha$ be the point with $1 - K(x_\alpha) = \alpha$. Then the band $F_n(t) \pm x_\alpha / \sqrt n$ contains a continuous $F$ for all $t$ at once with a chance that goes to $1 - \alpha$. If $F$ has jumps, then $\sup \lvert B \circ F \rvert \le \sup \lvert B \rvert$, so the limit of this chance is at least $1 - \alpha$. But the limit law is another one: $B$ is only looked at on the values of $F$, and @exr:dnkc-jump computes a case. So a table of $K$ gives chances that are too large for data with ties.

::: check chk:dnkc-kolmogorov
1. In how many of the sets $A_j$, $B_j$ does a path with the word $- + - +$ lie, and what is its sum?
2. Why do we first treat two samples of the same size, and not one sample?
3. Two samples of the sizes $80$ and $120$ have the largest distance $0.2$. Find $x$ and the approximate chance.
:::
