---
title: Generic points and periodic orbits
---

The measure $\frac1N \sum_{n < N} \delta_{T^n x}$ puts the mass $\frac1N$ on each of the first $N$ points of the orbit of $x$, counted with repetition. The integral of $f$ for it is $A_N f(x)$.

::: definition def:uqe-generic (Generic point)
Let $X$ be a compact metric space, $T : X \to X$ continuous and $\mu$ a Borel probability measure on $X$. A point $x$ is a **generic point of a measure** $\mu$ if $A_N f(x) \to \int f \, d\mu$ for each $f \in C(X)$.
:::

A point can be generic for one measure at most. That measure is invariant, since $A_N (f \circ T)(x) - A_N f(x) = \frac1N (f(T^N x) - f(x)) \to 0$.

The boundary $\partial B$ is the set of the points in the closure of $B$ and in the closure of its complement.

::: lemma lem:uqe-boundary (Sets with a small boundary)
Let $x$ be generic for $\mu$, and let $B$ be a Borel set with $\mu(\partial B) = 0$. Then $A_N 1_B(x) \to \mu(B)$.
:::

::: proof
If $B$ is empty, there is nothing to prove. If not, let $g_j(y) = \max(1 - j \, d(y, \overline{B}), 0)$. These continuous functions decrease to $1_{\overline{B}}$. So the upper limit of $A_N 1_B(x)$ is at most $\int g_j \, d\mu$ for each $j$, and this tends to $\mu(\overline{B}) = \mu(B)$. The same bound for the complement of $B$ gives the lower limit.
:::

::: theorem thm:uqe-generic (Almost every point is generic)
Let $X$ be a compact metric space and $T : X \to X$ continuous. If $\mu \in M(X, T)$ is ergodic, then almost every $x$ with respect to $\mu$ is generic for $\mu$.
:::

::: proof
For one function $f$ we have $A_N f \to \int f \, d\mu$ outside a null set $E_f$, by @thm:bkh-birkhoff. There are uncountably many functions, so we use a countable set of them. By @cor:sw-separable there is a countable dense set $D \subseteq C(X)$. The set $E = \bigcup_{f \in D} E_f$ is a null set.

Let $x \notin E$, $f \in C(X)$ and $\varepsilon > 0$. Choose $g \in D$ with $\lVert f - g \rVert_\infty < \varepsilon$. Then $A_N f(x)$ differs from $A_N g(x)$ by less than $\varepsilon$, and so do the integrals of $f$ and $g$. So the upper limit of $\lvert A_N f(x) - \int f \, d\mu \rvert$ is at most $2\varepsilon$, for each $\varepsilon$.
:::

::: example ex:uqe-doubling (Generic points of one map)
Let $T$ be the doubling map. The point $0$ is generic for $\delta_0$, and $\frac13$ is generic for $\frac12(\delta_{1/3} + \delta_{2/3})$. A number is generic for $m$ exactly if it is [[normal-number|normal]] in base $2$. Each continuous function is a uniform limit of step functions on dyadic intervals, and the other direction is @lem:uqe-boundary.

Write $x$ in base $2$ with independent digits that are $1$ with the probability $\frac14$. The law of $x$ is another ergodic measure (@exr:uqe-uncountable). The right part of @fig:uqe-generic shows the start of an orbit with such digits.
:::

::: figure fig:uqe-generic {fig=n16-uqe-generic width=0.95}
The first $10^5$ points of two orbits of the doubling map, sorted into $32$ intervals. The binary digits of the start are random. Left: the digit $1$ has the probability $\frac12$. Right: it has the probability $\frac14$. The black lines are the law: the height $1$ on the left, and on the right $32 \cdot (\frac14)^j (\frac34)^{5 - j}$ for a word of length $5$ with $j$ ones.
:::

@thm:uqe-generic needs an ergodic $\mu$: for $\mu = \frac12(\delta_0 + \delta_1)$ and the identity of $\{0, 1\}$ no point is generic. A map may also have points that are generic for no measure (@exr:uqe-no-limit).

## Periodic orbits in a full shift

If $T^q p = p$, then $p$ is generic for $\frac1q \sum_{n<q} \delta_{T^n p}$. An irrational rotation has no such measures. For a full shift they come close to each invariant measure. For the topology of $\Sigma_k^{\pm}$ see @prop:symb-two-sided. The [[cylinder-set|cylinder]] $[w]$ of a word $w = w_0 \dots w_{l-1}$ is the set of the sequences $x$ with $x_i = w_i$ for $0 \le i < l$.

::: theorem thm:uqe-periodic-dense (Periodic orbits are dense in the measures)
Let $X$ be the one-sided space $\Sigma_k$ or the two-sided space $\Sigma_k^{\pm}$, with the shift $\sigma$. For each $\mu \in M(X, \sigma)$, ergodic or not, there is a sequence of periodic points whose measures converge weakly to $\mu$.
:::

::: proof
We claim that for each $L$ and $\varepsilon > 0$ there is a periodic point $p$ whose measure $\mu_p$ has $\lvert \mu_p([w]) - \mu([w]) \rvert < \varepsilon$ for each word $w$ of length $\le L$. This is enough: take $L \to \infty$ and $\varepsilon \to 0$. Both measures are invariant, so a cylinder at other places has the same measure as the one at $0, \dots, l - 1$. A function of finitely many coordinates is a combination of indicators of cylinders, so its integrals converge. These functions are dense in $C(X)$, since a continuous function on $X$ is uniformly continuous.

*Counting inside long words.* Let $n \ge L$, and let $w$ have the length $l \le L$. For a word $u$ of length $n$ let $\lvert u \rvert_w$ be the number of places at which $w$ occurs in $u$. For each $j \le n - l$ the measure $\mu([w]) = \mu(\sigma^{-j}[w])$ is the sum of $\mu([u])$ over the words $u$ of length $n$ in which $w$ occurs at the place $j$. We add over $j$ and get $(n - l + 1) \, \mu([w]) = \sum_{u} \mu([u]) \, \lvert u \rvert_w$.

*Gluing.* Choose integers $c \ge 1$ and $c_u \ge 0$ with $\sum_u c_u = c$ and $\sum_u \lvert \frac{c_u}{c} - \mu([u]) \rvert < \frac1n$. Write $c_u$ copies of each word $u$ one after the other, and let $p$ be the periodic sequence with this block of length $cn$. The occurrences of $w$ in one period are those inside a copy of some $u$, and at most $l - 1$ for each of the $c$ places where two copies meet. So $\mu_p([w])$ differs from $\frac{1}{cn} \sum_u c_u \lvert u \rvert_w$ by at most $\frac{l - 1}{n}$. Since $\lvert u \rvert_w \le n$, this sum differs from $\frac1n \sum_u \mu([u]) \lvert u \rvert_w$ by less than $\frac1n$. By the count above the last number is $\mu([w])$ up to $\frac{l - 1}{n}$. Together the error is less than $\frac{2L}{n}$, and we take $n \ge \frac{2L}{\varepsilon}$.
:::

A periodic measure is ergodic. So in a full shift the corners of $M(X, \sigma)$ are dense in it, unlike those in @fig:uqe-simplex.

::: check chk:uqe-generic
1. Let $x \in \Sigma_2$ have the symbol $0$ at the places $1, 2, 4, 8, \dots$ and $1$ elsewhere. For which measure is $x$ generic? What share of time does its orbit spend in the open set $U$ of the sequences that are not $111\ldots$, and why is this no contradiction to @lem:uqe-boundary?
2. Where does the proof of @thm:uqe-generic use that $X$ is compact?
3. Let $\mu = \frac12(\delta_{000\ldots} + \delta_{111\ldots})$ on $\Sigma_2$. Give for each $n$ a periodic point whose measure is close to $\mu$.
:::
