---
title: Three kinds of convergence
---

A sequence of numbers $a_n$ converges to $a$ when $|a_n - a|$ becomes small and stays small. A sequence of random variables $X_n$ is a sequence of functions on $\Omega$, and for each outcome $\omega$ we get a sequence of numbers $X_n(\omega)$. We could ask that $X_n(\omega) \to X(\omega)$ for each $\omega$. For coin tossing this asks too much. The outcome "all tails" is in $\Omega$, and for it the fraction of heads is 0 for each $n$. So the fraction of heads does not converge to $\frac12$ at each outcome. It converges at most outcomes, in a sense that we must make precise. Probability theory uses three kinds of convergence, and this section defines them.

## Convergence in probability

The first kind asks that a large error be improbable for each large $n$.

::: definition def:convergence-in-probability (Convergence in probability)
Let $X, X_1, X_2, \ldots$ be random variables on one probability space. The sequence **converges in probability** to $X$ when for each $\varepsilon > 0$,
$$ \mathbb{P}(|X_n - X| > \varepsilon) \to 0 \quad \text{as } n \to \infty . $$
We write $X_n \xrightarrow{\mathbb{P}} X$.
:::

::: lean def:convergence-in-probability
:::

Let $X_n$ be uniform on $[0, \frac1n]$. Then $\mathbb{P}(|X_n - 0| > \varepsilon) = 0$ as soon as $\frac1n \le \varepsilon$, so $X_n \xrightarrow{\mathbb{P}} 0$. Let $X_n$ be $n$ with the probability $\frac1n$ and 0 otherwise. Then $\mathbb{P}(|X_n| > \varepsilon) \le \frac1n$, so again $X_n \xrightarrow{\mathbb{P}} 0$, although $\mathbb{E}[X_n] = 1$ for each $n$. Convergence in probability says nothing about the means: a large value with a small probability does not disturb it.

## Almost sure convergence

The second kind looks at the whole sequence $X_1(\omega), X_2(\omega), \ldots$ for one outcome.

::: definition def:almost-sure-convergence (Almost sure convergence)
Let $X, X_1, X_2, \ldots$ be random variables on one probability space. The sequence **converges almost surely** to $X$ when
$$ \mathbb{P}\big(\{\omega : X_n(\omega) \to X(\omega)\}\big) = 1 . $$
We write $X_n \to X$ a.s., or $X_n \xrightarrow{\text{a.s.}} X$.
:::

::: lean def:almost-sure-convergence
:::

The set in the definition is an event. By the definition of a limit, $X_n(\omega) \to X(\omega)$ when for each $k \ge 1$ there is an $N$ such that $|X_n(\omega) - X(\omega)| \le \frac1k$ for all $n \ge N$. So
$$ \{X_n \to X\} = \bigcap_{k \ge 1} \bigcup_{N \ge 1} \bigcap_{n \ge N} \Big\{ |X_n - X| \le \tfrac1k \Big\} , $$
and countable unions and intersections of events are events (@def:sigma-algebra). Its complement is the event that the sequence fails to converge to $X$.

For coin tossing, the strong law of @sec:lln-strong-law says that the fraction of heads converges to $\frac12$ almost surely. The outcome "all tails" is in the exceptional set, and so are many other outcomes, for example all sequences with a head at the places $1, 4, 9, 16, \ldots$ only. But the exceptional set has the probability 0.

## Convergence in distribution

The third kind compares only the distributions. It does not need the variables on one probability space.

::: definition def:convergence-in-distribution (Convergence in distribution)
Let $X, X_1, X_2, \ldots$ be random variables with the distribution functions $F, F_1, F_2, \ldots$. The sequence **converges in distribution** to $X$ when
$$ F_n(x) \to F(x) \quad \text{for each } x \text{ at which } F \text{ is continuous.} $$
We write $X_n \xrightarrow{d} X$.
:::

::: lean def:convergence-in-distribution
:::

Why only at the points of continuity? Let $X_n = \frac1n$ and $X = 0$, as constants. Each sensible notion of convergence should give $X_n \to X$. But $F_n(0) = \mathbb{P}(\frac1n \le 0) = 0$ for each $n$, while $F(0) = 1$. The point 0 is a jump of $F$, and the definition ignores it. At each $x \ne 0$ we have $F_n(x) \to F(x)$. Chapter 11 studies convergence in distribution in depth, because the central limit theorem is a statement of this kind.

## How the three are related

::: proposition prop:as-implies-probability (Almost surely implies in probability)
If $X_n \to X$ almost surely, then $X_n \xrightarrow{\mathbb{P}} X$.
:::

::: proof
Fix $\varepsilon > 0$ and let $A_N = \bigcup_{n \ge N} \{|X_n - X| > \varepsilon\}$, the event that some error after time $N$ is larger than $\varepsilon$. The events $A_N$ decrease. If $\omega$ is in each $A_N$, then $|X_n(\omega) - X(\omega)| > \varepsilon$ for infinitely many $n$, and $X_n(\omega) \not\to X(\omega)$. So $\bigcap_N A_N \subseteq \{X_n \not\to X\}$, an event with the probability 0. By the continuity of probability from above (@thm:continuity-of-probability), $\mathbb{P}(A_N) \to \mathbb{P}(\bigcap_N A_N) = 0$. Since $\{|X_N - X| > \varepsilon\} \subseteq A_N$, also $\mathbb{P}(|X_N - X| > \varepsilon) \to 0$.
:::

::: lean prop:as-implies-probability
:::

::: proposition prop:lln-probability-implies-distribution (In probability implies in distribution)
If $X_n \xrightarrow{\mathbb{P}} X$, then $X_n \xrightarrow{d} X$.
:::

::: proof
Let $F_n$ and $F$ be the distribution functions, let $x$ be a point of continuity of $F$, and let $\varepsilon > 0$. If $X_n \le x$, then $X \le x + \varepsilon$ or $|X_n - X| > \varepsilon$. So
$$ F_n(x) \le F(x + \varepsilon) + \mathbb{P}(|X_n - X| > \varepsilon) . $$
In the same way, if $X \le x - \varepsilon$, then $X_n \le x$ or $|X_n - X| > \varepsilon$, so $F(x - \varepsilon) \le F_n(x) + \mathbb{P}(|X_n - X| > \varepsilon)$. Let $n \to \infty$. The probabilities of a large error tend to 0, and
$$ F(x - \varepsilon) \le \liminf_n F_n(x) \le \limsup_n F_n(x) \le F(x + \varepsilon) . $$
Now let $\varepsilon \to 0$. Since $F$ is continuous at $x$, both ends tend to $F(x)$, and so $F_n(x) \to F(x)$.
:::

::: lean prop:lln-probability-implies-distribution
:::

The converses are false. @fig:lln-modes shows the implications and the examples that block the way back.

::: figure fig:lln-modes {fig=p1-modes-of-convergence width=0.9}
The three kinds of convergence. A solid arrow is an implication. A crossed arrow is an implication that fails, with the example that shows it. The dashed arrow holds under the extra condition on its label, which @lem:lln-fast-convergence proves.
:::

::: example ex:lln-typewriter (The typewriter: in probability but not almost surely)
Let $\Omega = [0, 1]$ with the uniform probability. Cut $[0, 1]$ into 2 halves, then into 4 quarters, then into 8 eighths, and so on, and list the pieces in this order: $[0, \frac12], [\frac12, 1], [0, \frac14], [\frac14, \frac12], \ldots$. Let $X_n$ be the indicator of piece number $n$. @fig:lln-typewriter shows the first pieces. Piece number $n$ has the length $2^{-k}$, where $2^k \le n + 1 < 2^{k+1}$. So $\mathbb{P}(X_n > \varepsilon) \le 2^{-k} \to 0$ for each $\varepsilon \in (0, 1)$, and $X_n \xrightarrow{\mathbb{P}} 0$.

But each $\omega \in [0, 1]$ lies in at least one piece of each generation. So $X_n(\omega) = 1$ for infinitely many $n$, and $X_n(\omega) = 0$ for infinitely many $n$, since each generation from the second one on has pieces that miss $\omega$. The sequence $X_n(\omega)$ converges for no $\omega$. A block of small length sweeps over the interval again and again, like the head of a typewriter, and it hits each point at each pass.
:::

::: figure fig:lln-typewriter {fig=p1-typewriter width=1}
The typewriter sequence. Each row is one $X_n$: the accent bar is the set where $X_n = 1$. The bars become shorter, so $\mathbb{P}(X_n = 1) \to 0$. But each generation sweeps across all of $[0, 1]$, so the grey vertical line at $\omega = 0.6$ meets a bar in each generation, and $X_n(0.6)$ does not converge.
:::

::: example ex:lln-flip (In distribution but not in probability)
Let $X$ be 0 or 1 with the probability $\frac12$ each, and let $X_n = 1 - X$ for each $n$. Then $X_n$ has the same distribution as $X$, so $F_n = F$ and $X_n \xrightarrow{d} X$. But $|X_n - X| = 1$ at each outcome, so $X_n$ does not converge to $X$ in probability. Convergence in distribution sees the distributions only, not the values at each outcome.
:::

There is one way back from convergence in probability. If the probabilities of a large error tend to 0 fast enough that their sum is finite, the convergence is almost sure. This is the tool for the strong law.

::: lemma lem:lln-fast-convergence (Fast convergence in probability)
Let $X, X_1, X_2, \ldots$ be random variables on one probability space. If $\sum_n \mathbb{P}(|X_n - X| > \varepsilon) < \infty$ for each $\varepsilon > 0$, then $X_n \to X$ almost surely.
:::

::: proof
Fix $k \ge 1$, and let $B_k$ be the event that $|X_n - X| > \frac1k$ for infinitely many $n$. By the first lemma of Borel and Cantelli (@thm:borel-cantelli-first), $\mathbb{P}(B_k) = 0$. Let $B = \bigcup_k B_k$. By the union bound (@thm:union-bound), $\mathbb{P}(B) \le \sum_k \mathbb{P}(B_k) = 0$. If $\omega \notin B$, then for each $k$ only finitely many $n$ have $|X_n(\omega) - X(\omega)| > \frac1k$. So $X_n(\omega) \to X(\omega)$, and this holds outside an event with the probability 0.
:::

::: lean lem:lln-fast-convergence
:::

::: pitfall pit:lln-same-space (Two variables on one space)
Convergence in probability and almost sure convergence compare the values $X_n(\omega)$ and $X(\omega)$ at the same outcome, so all the variables must live on one probability space. Convergence in distribution compares only distribution functions. "The number of heads in $n$ tosses, standardized, converges in distribution to a normal variable" makes sense. "It converges in probability to a normal variable" does not, until we say which normal variable, on which space.
:::

::: check chk:lln-modes
1. Let $X_n$ be uniform on $[-\frac1n, \frac1n]$. Does $X_n$ converge in probability? To which limit?
2. Let $X_n = X + \frac{1}{n}$ for a random variable $X$. Show that $X_n \to X$ almost surely.
3. In @ex:lln-typewriter, find all $n$ with $X_n(0.6) = 1$ among the first 14 variables.
:::
