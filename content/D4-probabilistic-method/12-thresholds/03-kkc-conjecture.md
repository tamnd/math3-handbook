---
title: The conjecture and its fractional form
---

@thm:kkc-q-le-pc gives $q(\mathcal{F}) \le p_c(\mathcal{F})$, and @prop:kkc-log-gap shows that $p_c$ can be larger than $q$ by a factor of order $\ln \ell$. Kahn and Kalai guessed that a logarithmic factor is the worst case.

::: remark rem:kkc-conjecture (The conjecture of Kahn and Kalai, strong form)
In 2007 Kahn and Kalai conjectured that $p_c(\mathcal{F}) \le K \, q(\mathcal{F}) \, \ln |X|$ for a constant $K$, when $|X| \ge 2$ [@kahnkalai2007]. The form in use today has the smaller quantity $\ell(\mathcal{F})$ in place of $|X|$. It says that there is a constant $K$ with the following property. For each finite set $X$ and each nontrivial up-set $\mathcal{F}$ of subsets of $X$ with $\ell(\mathcal{F}) \ge 2$,
$$ p_c(\mathcal{F}) \le K \, q(\mathcal{F}) \, \ln \ell(\mathcal{F}) . $$
The constant does not depend on $X$ or on $\mathcal{F}$.
:::

The condition $\ell \ge 2$ only avoids $\ln 1 = 0$. If $\ell = 1$, the minimal elements are the points of a set $A$ with $a$ points, and $\mathcal{F}$ is the family of the sets that meet $A$. Then $q = 1/(2a)$ and $p_c = 1 - 2^{-1/a} \le (\ln 2)/a = 2 \ln 2 \cdot q$. Both cases fit the form $p_c \le K q \big( \lfloor \log_2 \ell \rfloor + 1 \big)$ of @sec:kkc-park-pham.

The conjecture is strong because $q$ is often easy to find up to a constant factor. For the perfect matchings of the opening, the triples at one vertex form a cover, so $q \ge 1/\big((n - 1)(n - 2)\big)$, and @sec:kkc-consequences shows that $q$ is at most of order $n^{-2}$. So the conjecture gives at once a bound of order $\ln n / n^2$ for $p_c$, the result of Johansson, Kahn and Vu. The hard part is an upper bound for $p_c$ with no knowledge of the structure of $\mathcal{F}$.

## Weak covers

M. Talagrand proposed a form of the conjecture with a larger quantity in place of $q$ [@talagrand2010]. A cover uses each set once. A weak cover may use a set with a fractional weight.

::: definition def:kkc-fractional (Weak cover, fractional expectation threshold)
Let $\mathcal{F}$ be a nontrivial up-set with the family $\mathcal{H}$ of minimal elements. A *weak cover* of $\mathcal{F}$ is a function $g$ from the subsets of $X$ to $[0, \infty)$ with
$$ \sum_{T \subseteq S} g(T) \ge 1 \quad \text{for each } S \in \mathcal{H} . $$
Its cost at $p$ is $\sum_{T \subseteq X} g(T) \, p^{|T|}$. The up-set is *weakly $p$-small* when it has a weak cover of cost at most $1/2$ at $p$. The **fractional expectation threshold** $q_f(\mathcal{F})$ is the supremum of the $p \in [0, 1]$ at which $\mathcal{F}$ is weakly $p$-small.
:::

::: lean def:kkc-fractional
:::

The cost of a fixed weak cover does not decrease in $p$. So if $\mathcal{F}$ is weakly $p$-small, it is weakly $p'$-small for each $p' \le p$. The indicator of a cover $\mathcal{G}$, the function that is $1$ on $\mathcal{G}$ and $0$ elsewhere, is a weak cover with the same cost. So each $p$-small up-set is weakly $p$-small.

::: proposition prop:kkc-fractional (The fractional threshold lies between) {lean="none: `q_f ≤ p_c` needs a duality argument; the proof is long"}
For each nontrivial up-set $\mathcal{F}$, $q(\mathcal{F}) \le q_f(\mathcal{F}) \le p_c(\mathcal{F})$.
:::

::: proof
The up-set is $q$-small at $q = q(\mathcal{F})$, so it is weakly $q$-small, and $q \le q_f$ by the definition of the supremum.

For the second bound, let $g$ be a weak cover of cost at most $1/2$ at $p$, and let $Y = \sum_{T \subseteq X_p} g(T)$. If $X_p \in \mathcal{F}$, then $X_p$ contains some $S \in \mathcal{H}$, and $Y \ge \sum_{T \subseteq S} g(T) \ge 1$, since $g \ge 0$. By Markov's inequality (@thm:markov-inequality),
$$ \mu_p(\mathcal{F}) \le \mathbb{P}(Y \ge 1) \le \mathbb{E}[Y] = \sum_{T \subseteq X} g(T) \, \mathbb{P}(T \subseteq X_p) = \sum_{T \subseteq X} g(T) \, p^{|T|} \le \frac{1}{2} . $$
So $p \le p_c(\mathcal{F})$, since $\mu_p(\mathcal{F})$ is strictly increasing. This holds for each $p$ at which $\mathcal{F}$ is weakly $p$-small, so the supremum $q_f(\mathcal{F})$ is at most $p_c(\mathcal{F})$.
:::

Talagrand conjectured the bound $p_c \le K q_f \ln \ell$. Since $q \le q_f$, this is weaker than the conjecture of Kahn and Kalai. It was proved first, in 2019, by K. Frankston, J. Kahn, B. Narayanan and J. Park [@frankston2021]. In @sec:kkc-park-pham it is a corollary of the stronger theorem.

## Spread measures

An upper bound for $q_f$, and so for $q$, comes from a random minimal element that does not favor any small set. The proof of @prop:kkc-log-gap used the uniform random transversal in this way.

::: definition def:kkc-spread (Spread measure)
Let $\mathcal{H}$ be a nonempty family of subsets of $X$, and let $\tau > 0$. A probability measure $\nu$ on $\mathcal{H}$ is a **spread measure** with parameter $\tau$, or $\tau$-spread, when
$$ \nu \big( \{ S \in \mathcal{H} : T \subseteq S \} \big) \le \tau^{|T|} \quad \text{for each } T \subseteq X . $$
The family $\mathcal{H}$ is $\tau$-spread when the uniform measure on $\mathcal{H}$ is $\tau$-spread.
:::

::: lean def:kkc-spread
:::

For $T = \emptyset$ the condition reads $1 \le 1$. For a single point $x$ it says that a random member holds $x$ with probability at most $\tau$. For larger $T$ the bound falls with $|T|$, as it would for a set whose points were chosen independently with probability $\tau$.

::: proposition prop:kkc-spread-bound (A spread measure bounds the thresholds) {lean="none: a double count with the spread measure; the proof is long"}
Let $\mathcal{F}$ be a nontrivial up-set whose family $\mathcal{H}$ of minimal elements carries a $\tau$-spread measure. Then every weak cover of $\mathcal{F}$ has cost at least $1$ at each $p \ge \tau$. In particular $q_f(\mathcal{F}) \le \tau$ and $q(\mathcal{F}) < \tau$.
:::

::: proof
Let $\nu$ be the measure, let $S$ be a random member of $\mathcal{H}$ with law $\nu$, and let $g$ be a weak cover. Each value of $S$ satisfies $\sum_{T \subseteq S} g(T) \ge 1$. Take the mean over $S$:
$$ 1 \le \mathbb{E} \Big[ \sum_{T \subseteq S} g(T) \Big] = \sum_{T \subseteq X} g(T) \, \nu \big( \{ S : T \subseteq S \} \big) \le \sum_{T \subseteq X} g(T) \, \tau^{|T|} . $$
So the cost at $\tau$ is at least $1$, and the cost at $p \ge \tau$ is at least as large. Hence $\mathcal{F}$ is not weakly $p$-small for $p \ge \tau$, and $q_f(\mathcal{F}) \le \tau$. A cover gives a weak cover with the same cost, so the least cost $c(p)$ of @sec:kkc-expectation satisfies $c(\tau) \ge 1 > 1/2$. Since $\mathcal{F}$ is $q$-small at $q = q(\mathcal{F})$, we get $q(\mathcal{F}) \ne \tau$, and so $q(\mathcal{F}) < \tau$.
:::

The converse also holds up to a factor of $2$. By the duality of linear programs, if $\mathcal{F}$ is not weakly $p$-small, then some probability measure $\nu$ on $\mathcal{H}$ has $\nu(\{ S : T \subseteq S \}) \le 2 p^{|T|}$ for each $T$. So $q_f$ measures how spread the best measure on the minimal elements can be. We do not use this fact.

::: example ex:kkc-pm-spread (The perfect matchings of $K_n$ are spread)
Let $n$ be even and let $M$ be a uniform random perfect matching of $K_n$. A set $T$ of edges that is not a matching lies in no perfect matching. If $T$ is a matching with $t$ edges, the perfect matchings that contain $T$ are the perfect matchings of the other $n - 2t$ vertices, so
$$ \mathbb{P}(T \subseteq M) = \frac{(n - 2t - 1)!!}{(n - 1)!!} = \frac{1}{(n - 1)(n - 3) \cdots (n - 2t + 1)} . $$
The denominator is the product of the $t$ largest of the $n/2$ factors of $(n - 1)!!$. Their geometric mean is at least the geometric mean of all $n/2$ factors, which is $\big( (n - 1)!! \big)^{2/n}$. So $\mathbb{P}(T \subseteq M) \le \tau^t$ with $\tau = \big( (n - 1)!! \big)^{-2/n}$, and the uniform measure is $\tau$-spread. By @prop:kkc-spread-bound, $q(\mathcal{F}) < \tau$ for the up-set $\mathcal{F}$ of the graphs with a perfect matching. With @eq:kkc-pm-q-low this gives the band of @fig:kkc-gap, and @fig:kkc-spread shows the roots for small $n$.
:::

::: figure fig:kkc-spread {fig=d4-kkc-spread width=1}
The uniform measure on the perfect matchings of $K_n$ is spread. For $n = 6$, $8$, $10$ and $12$ and a matching $T$ of $t$ edges, the dots show the $t$-th root of $\mathbb{P}(T \subseteq M)$, and the dashed line of the same color is $\tau = \big( (n - 1)!! \big)^{-2/n}$. For $n = 6$ the roots are $0.2$, $0.2582$ and $0.4055 = \tau$. Each curve reaches its line at $t = n/2$, where $T$ is a whole matching.
:::

A family is well spread when no small set lies in a large share of its members. In @sec:kkc-consequences a small $\tau$ gives thresholds through the theorem of the next section.

::: check chk:kkc-conjecture
1. Let $\mathcal{H}$ be the family of the $\binom{m}{k}$ subsets of size $k$ of a set of $m$ points. Find the least $\tau$ for which $\mathcal{H}$ is $\tau$-spread when $k = 2$ and $m = 4$.
2. Give a weak cover of the up-set $\mathcal{F}_3$ of @ex:kkc-three-families that is not the indicator of a cover.
3. Let $\mathcal{H} = \{ S \}$ for one set $S$ with $s \ge 1$ points. Find the least $\tau$ for which $\mathcal{H}$ is $\tau$-spread. What does @prop:kkc-spread-bound give for the up-set of the sets that contain $S$?
:::
