---
title: Markov sources
---

A Markov chain is the simplest source with a memory: the next letter depends on the past only through the present letter. P1 numbers the times of a chain from $0$. Here the times start at $1$, so a chain is $X_1, X_2, \ldots$, and we write $P(x, y)$ for the chance to go from $x$ to $y$. If $X_1$ has the law $\mu$, then by @prop:markov-path
$$ p(x^n) = \mu(x_1) \, P(x_1, x_2) \, P(x_2, x_3) \cdots P(x_{n-1}, x_n) . $$ {#eq:aepr-chain-word}
Let $\pi$ be a stationary law of the chain (@def:stationary-distribution). If $X_1$ has the law $\pi$, then $X_2$ has it too. So by @eq:aepr-chain-word each word has the same probability from the place $2$ on as from the place $1$, and the chain is a stationary source.

::: theorem thm:aepr-markov-rate (Entropy rate of a Markov chain) {lean="none: not in Mathlib"}
Let $X_1, X_2, \ldots$ be a Markov chain on the finite set $\mathcal{X}$ with the transition matrix $P$, and let $X_1$ have a stationary law $\pi$. Then
$$ \overline H = H(X_2 \mid X_1) = \sum_{x \in \mathcal{X}} \pi(x) \, H(P(x, \cdot)) , $$ {#eq:aepr-markov-rate}
where $P(x, \cdot)$ is the row of $x$, a law on $\mathcal{X}$. If the chain is irreducible, there is exactly one stationary law, and $\overline H$ depends only on $P$.
:::

::: proof
Let $n \ge 2$. Given $X^{n-1} = x^{n-1}$, a word of positive probability, the letter $X_n$ has the law $P(x_{n-1}, \cdot)$. This depends only on the last letter $x_{n-1}$. By the definition of conditional entropy (@def:entr-conditional), $H(X_n \mid X^{n-1})$ is the mean of $H(P(X_{n-1}, \cdot))$. Since $X_{n-1}$ has the law $\pi$, this is the sum in @eq:aepr-markov-rate, for each $n \ge 2$. So the limit is this number too, by @thm:aepr-rate-exists. The last claim is @thm:stationary-exists-unique.
:::

::: example ex:aepr-chain (Two states)
Let the rows of $P$ be $(0.9, 0.1)$ and $(0.4, 0.6)$. The stationary law satisfies $\pi(0) \cdot 0.1 = \pi(1) \cdot 0.4$, so $\pi = (0.8, 0.2)$. The rate is
$$ \overline H = 0.8 \cdot h(0.1) + 0.2 \cdot h(0.4) = 0.8 \cdot 0.4690 + 0.2 \cdot 0.9710 = 0.569 . $$
A source of independent letters with the same chances $0.8$ and $0.2$ has the entropy $h(0.2) = 0.722$. So the memory saves $0.153$ bits for each letter. A block of $n$ letters has $H(X^n) = 0.722 + (n - 1) \cdot 0.569$, and the mean for each letter exceeds the rate by $\frac{0.153}n$.
:::

## The property for chains

Now we follow one path. By @eq:aepr-chain-word the logarithm of its probability is again a sum, but its terms belong to pairs of letters:
$$ \log \frac1{p(X^n)} = \log \frac1{\mu(X_1)} + \sum_{i=1}^{n-1} \log \frac1{P(X_i, X_{i+1})} . $$ {#eq:aepr-pair-sum}
So we need a law of large numbers for the pairs. The pairs themselves form a chain. @fig:aepr-chain shows it for the two states: from the pair $01$ the next pair is $10$ or $11$, because the letter in the middle is shared.

::: figure fig:aepr-chain {fig=p5-aepr-chain width=1.0 panels=2}
Left: the chain of @ex:aepr-chain with its transition chances. Right: the chain of the pairs $(X_i, X_{i+1})$. An arrow goes from $xy$ to $yz$ and has the chance $P(y, z)$.
:::

::: theorem thm:aepr-markov-aep (Equipartition for Markov chains) {lean="none: not in Mathlib"}
Let $X_1, X_2, \ldots$ be an irreducible Markov chain on the finite set $\mathcal{X}$ with the transition matrix $P$ and any law $\mu$ of $X_1$, for example a fixed first letter. Let $\overline H$ be the number in @eq:aepr-markov-rate with the stationary law $\pi$. Then, with probability one,
$$ \frac1n \log \frac1{p(X^n)} \to \overline H \qquad (n \to \infty) . $$ {#eq:aepr-markov-aep}
The chain may have a period.
:::

::: proof
Let $E$ be the set of the pairs $(x, y)$ with $P(x, y) > 0$. With probability one all pairs $Z_i = (X_i, X_{i+1})$ lie in $E$, and $\mu(X_1) > 0$.

*The pairs form an irreducible chain on $E$.* By @eq:aepr-chain-word the probability of $Z_1 = (x_1, x_2), \ldots, Z_n = (x_n, x_{n+1})$ is $\mu(x_1) P(x_1, x_2)$ times $\prod_{i=2}^n P(x_i, x_{i+1})$. This is the form of a Markov chain that goes from $(x, y)$ to $(y, z)$ with the chance $P(y, z)$, and to all other pairs with the chance $0$. Let $(x, y)$ and $(u, v)$ be in $E$. The chain $X$ is irreducible, so there is a path $y \to \cdots \to u$ of steps with positive chances. It has no step if $y = u$. Continue it with the step $u \to v$. The pairs along $x \to y \to \cdots \to u \to v$ lead from $(x, y)$ to $(u, v)$ with a positive probability.

*Its stationary law.* Let $\pi_2(x, y) = \pi(x) P(x, y)$ for $(x, y) \in E$. This is a law on $E$. The probability to be at $(y, z)$ after one step is $\sum_x \pi(x) P(x, y) P(y, z) = \pi(y) P(y, z)$. So $\pi_2$ is stationary, and by @thm:stationary-exists-unique it is the only stationary law.

*The limit.* The function $f(x, y) = \log \frac1{P(x, y)}$ is finite on $E$. By the ergodic theorem for Markov chains (@thm:markov-ergodic), with probability one,
$$ \frac1{n - 1} \sum_{i=1}^{n-1} f(X_i, X_{i+1}) \to \sum_{(x, y) \in E} \pi(x) P(x, y) \log \frac1{P(x, y)} = \sum_x \pi(x) H(P(x, \cdot)) = \overline H . $$
In @eq:aepr-pair-sum the first term is a fixed finite number, so divided by $n$ it tends to $0$. And $\frac{n-1}n \to 1$.
:::

The proof of @thm:markov-ergodic in P1 uses in one step the general strong law of large numbers, which P1 states without proof. For a finite chain this law is not needed: the lengths of the excursions are independent with one law, and by @lem:markov-geometric-tail they have a finite fourth moment, so @thm:strong-law-fourth-moment is enough.

Convergence with probability one implies convergence in probability. So @rem:aepr-transfer applies to the chain. There are about $2^{n \overline H}$ typical words, and $\frac1n \log N_n(\delta) \to \overline H$ for each $\delta$ in $(0, 1)$. For the chain of @ex:aepr-chain and $n = 1000$ this means about $2^{569}$ words, where independent letters with the same chances need about $2^{722}$.

## A noisy view of a chain

Often we do not see the state of the chain. We see only a function $Y_i = f(X_i)$ of it. An example is a chain with two states that we read through a channel with noise. The state $S_i$ follows @ex:aepr-chain, and $Y_i$ is $S_i$ after a flip with the chance $0.1$. The flips are independent of each other and of the states. Let $N_i$ be the bit that says whether the flip occurs. Then $X_i = (S_i, N_i)$ is a chain with four states, and $Y_i = S_i + N_i$ modulo $2$ is a function of $X_i$.

The letters $Y_1, Y_2, \ldots$ are in general not a Markov chain, and the formula @eq:aepr-markov-rate does not apply to them. But there are bounds from both sides, and they meet. The upper bound is the uncertainty of the next letter. For the lower bound somebody tells us the state at the start.

::: proposition prop:aepr-hidden (Entropy rate of a function of a chain) {lean="none: not in Mathlib"}
Let $X_1, X_2, \ldots$ be a stationary Markov chain on a finite set $\mathcal{X}$, let $f : \mathcal{X} \to \mathcal{Y}$ be a function, and $Y_i = f(X_i)$. The source $Y_1, Y_2, \ldots$ is stationary. Let $\overline H$ be its entropy rate. For all $n \ge 1$
$$ H(Y_n \mid Y^{n-1}, X_1) \le \overline H \le H(Y_n \mid Y^{n-1}) . $$ {#eq:aepr-hidden}
The left side does not decrease with $n$, the right side does not increase, and their difference is at most $\frac1n H(X_1)$.
:::

::: proof
Words of $Y$ are functions of words of $X$, so $Y$ is stationary. The upper bound is part 2 of @thm:aepr-rate-exists. Write $u_n$ for the right side and $l_n$ for the left side.

*The left side does not decrease.* By the Markov property, given $X_2$ the pair $(X_1, Y_1)$ is independent of $X_3, X_4, \ldots$, and so of $Y_3, \ldots, Y_{n+1}$. Given $X_2$, the letter $Y_2$ is known. So for $n \ge 2$ we can add $X_1$ and $Y_1$ to the condition or leave them out:
$$ l_n = H(Y_{n+1} \mid Y_2^n, X_2) = H(Y_{n+1} \mid Y_1^n, X_1, X_2) \le H(Y_{n+1} \mid Y_1^n, X_1) = l_{n+1} . $$ {#eq:aepr-lower-grows}
The first step is the shift by one place, and the inequality is @thm:entr-conditioning. For $n = 1$ we have $l_1 = H(f(X_1) \mid X_1) = 0 \le l_2$.

*The left side is a lower bound.* Let $m \ge 1$. In the same way, with a shift by $m$ places,
$$ l_n = H(Y_{m+n} \mid Y_{m+1}^{m+n-1}, X_{m+1}) = H(Y_{m+n} \mid Y_1^{m+n-1}, X_1^{m+1}) \le H(Y_{m+n} \mid Y_1^{m+n-1}) = u_{m+n} . $$
For $m \to \infty$ the right side tends to $\overline H$.

*The difference.* By the chain rule, once without and once with the condition $X_1$,
$$ \sum_{k=1}^n (u_k - l_k) = H(Y^n) - H(Y^n \mid X_1) = H(X_1) - H(X_1 \mid Y^n) \le H(X_1) . $$ {#eq:aepr-gap}
The terms $u_k - l_k$ are at least $0$ and do not increase with $k$. So $n(u_n - l_n) \le H(X_1)$.
:::

For the noisy view of the two states the program adds over all words $y^n$ and gives this table.

| $n$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| --- | --- | --- | --- | --- | --- | --- |
| $H(Y_n \mid Y^{n-1})$ | $0.8267$ | $0.7789$ | $0.7750$ | $0.7748$ | $0.7748$ | $0.7748$ |
| $H(Y_n \mid Y^{n-1}, X_1)$ | $0.0000$ | $0.7404$ | $0.7725$ | $0.7746$ | $0.7748$ | $0.7748$ |
| difference | $0.8267$ | $0.0386$ | $0.0025$ | $0.0002$ | $1.2 \cdot 10^{-5}$ | $7.6 \cdot 10^{-7}$ |

So $\overline H = 0.7748$ to four places. The noise makes the source less predictable: the clean chain has the rate $0.569$. The difference falls much faster than the bound $\frac{1.191}n$ from @eq:aepr-gap, by a factor between $14$ and $22$ in each step. @exr:aepr-exponential proves such a speed for each chain with positive transition chances.

::: check chk:aepr-markov
1. A chain with three states goes round $1 \to 2 \to 3 \to 1$ with the chance $0.75$ in each step, and stays with the chance $0.25$. Find its entropy rate.
2. For which chains is $\overline H = 0$?
3. In @prop:aepr-hidden let $f$ be injective. What are the two sides of @eq:aepr-hidden for $n = 2$?
:::
