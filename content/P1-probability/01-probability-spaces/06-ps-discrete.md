---
title: Discrete probability spaces
---

The coin tossed until the first head gave the weights $2^{-n}$ on $\Omega = \{1, 2, 3, \ldots\}$, and we computed the chance of an even toss as a sum of weights. The infinite tosses and the dart did not fit this recipe, because their sample spaces are uncountable. On a countable sample space the recipe works, and this section proves it. It is the setting of most of the discrete mathematics course, with "finite" replaced by "countable".

## Sums over countable sets

A countable set has no natural order in general, so a sum over it is not a series with a given order. We must first say what $\sum_{\omega \in A} p(\omega)$ means when $A$ is infinite. For nonnegative terms, the order does not matter, and we can use finite sums.

For $p : \Omega \to [0, \infty)$ and $A \subseteq \Omega$, define
$$ \sum_{\omega \in A} p(\omega) = \sup \left\{ \sum_{\omega \in E} p(\omega) : E \subseteq A, \ E \text{ finite} \right\} , $$
a number in $[0, \infty]$. If $A = \{a_1, a_2, a_3, \ldots\}$ is listed without repetition, this is the sum of the [[series]] $\sum_k p(a_k)$. Indeed each partial sum is a sum over a finite set $E$, so the series is at most the supremum. And each finite $E \subseteq A$ lies in $\{a_1, \ldots, a_K\}$ for some $K$, so its sum is at most a partial sum. In particular the series has the same sum for every order of listing, as @prop:ser-rearrange-absolute says.

::: definition def:discrete-probability-space (Discrete probability space)
Let $\Omega$ be a countable set, and let $p : \Omega \to [0, \infty)$ be weights with $\sum_{\omega \in \Omega} p(\omega) = 1$. For each $A \subseteq \Omega$ put
$$ \mathbb{P}(A) = \sum_{\omega \in A} p(\omega) . $$
The triple $(\Omega, \mathcal{P}(\Omega), \mathbb{P})$ is a **discrete probability space**, and $p$ is its weight function.
:::

::: lean def:discrete-probability-space
:::

The definition calls the triple a probability space. The next proposition shows that it deserves the name.

::: proposition prop:ps-discrete-is-space (Weights give a probability)
The triple of @def:discrete-probability-space is a probability space, and $\mathbb{P}(\{\omega\}) = p(\omega)$ for each $\omega \in \Omega$.
:::

::: proof
$\mathcal{P}(\Omega)$ is a σ-algebra. For each $A$, every finite sum over $E \subseteq A$ is also a finite sum over a subset of $\Omega$, so $0 \le \mathbb{P}(A) \le \mathbb{P}(\Omega) = 1$. For a single outcome the only finite subsets are $\varnothing$ and $\{\omega\}$, so $\mathbb{P}(\{\omega\}) = p(\omega)$.

Let $A_1, A_2, \ldots$ be pairwise disjoint, with union $A$. We prove two inequalities.

First, $\mathbb{P}(A) \le \sum_n \mathbb{P}(A_n)$. Let $E \subseteq A$ be finite. Since the sets $A_n$ are disjoint, $E$ splits into the disjoint finite sets $E \cap A_n$, and only finitely many of them, say for $n \le N$, are not empty. So
$$ \sum_{\omega \in E} p(\omega) = \sum_{n=1}^{N} \sum_{\omega \in E \cap A_n} p(\omega) \le \sum_{n=1}^{N} \mathbb{P}(A_n) \le \sum_{n=1}^{\infty} \mathbb{P}(A_n) . $$
This holds for each finite $E \subseteq A$, so it holds for the supremum $\mathbb{P}(A)$.

Second, $\sum_n \mathbb{P}(A_n) \le \mathbb{P}(A)$. Fix $N$ and $\varepsilon > 0$. For each $n \le N$ choose a finite $E_n \subseteq A_n$ with $\sum_{E_n} p > \mathbb{P}(A_n) - \varepsilon / N$, by the definition of a supremum. The sets $E_1, \ldots, E_N$ are disjoint and lie in $A$, so their union $E$ is a finite subset of $A$, and
$$ \sum_{n=1}^{N} \mathbb{P}(A_n) - \varepsilon < \sum_{n=1}^{N} \sum_{\omega \in E_n} p(\omega) = \sum_{\omega \in E} p(\omega) \le \mathbb{P}(A) . $$
Since $\varepsilon > 0$ is arbitrary, each partial sum $\sum_{n \le N} \mathbb{P}(A_n)$ is at most $\mathbb{P}(A)$, and so is their limit.
:::

::: lean prop:ps-discrete-is-space
:::

So a probability on a countable set is the same as a weight function. Conversely, each probability measure $\mathbb{P}$ on $(\Omega, \mathcal{P}(\Omega))$ with $\Omega$ countable comes from the weights $p(\omega) = \mathbb{P}(\{\omega\})$: each $A$ is the countable disjoint union of its points, so countable additivity gives $\mathbb{P}(A) = \sum_{\omega \in A} p(\omega)$.

## Examples

::: example ex:ps-discrete-examples (Discrete probability spaces)
1. Every finite space of @prop:finite-space-is-probability-space is discrete.
2. The first head: $\Omega = \{1, 2, \ldots\}$ with $p(n) = 2^{-n}$. More generally, for a coin with the head probability $q \in (0, 1]$, $p(n) = (1 - q)^{n-1} q$. These weights sum to $q \cdot \frac{1}{1 - (1 - q)} = 1$ by the geometric series.
3. Rare events: $\Omega = \{0, 1, 2, \ldots\}$ with $p(n) = e^{-\lambda} \lambda^n / n!$ for a number $\lambda > 0$. These weights sum to $e^{-\lambda} e^{\lambda} = 1$, by the series of the exponential function. Chapter 5 shows where they come from.
4. A sure outcome: fix $a \in \Omega$ and put $p(a) = 1$ and $p(\omega) = 0$ for $\omega \ne a$. Then $\mathbb{P}(A) = 1$ when $a \in A$ and $\mathbb{P}(A) = 0$ otherwise. This is the point mass at $a$.
:::

::: example ex:ps-discrete-worked (A worked example with weights)
On $\Omega = \{1, 2, 3, \ldots\}$, let $p(n) = c / (n(n + 1))$. Find $c$, and find the probability of the event $\{n \ge 10\}$.

The terms telescope: $\frac{1}{n(n + 1)} = \frac1n - \frac{1}{n + 1}$, so the partial sums are $1 - \frac{1}{N + 1}$, and the full sum is 1. So $c = 1$. In the same way,
$$ \mathbb{P}(\{n \ge 10\}) = \sum_{n=10}^{\infty} \left(\frac1n - \frac{1}{n + 1}\right) = \frac{1}{10} . $$
:::

A non-example: there is no fair choice of a natural number. Suppose that $\mathbb{P}$ is a probability on $\mathbb{N} = \{0, 1, 2, \ldots\}$ with the same weight $c$ for each number. If $c = 0$, then $\mathbb{P}(\mathbb{N}) = 0 + 0 + \cdots = 0$. If $c > 0$, then $\mathbb{P}(\{0, \ldots, n\}) = (n + 1) c > 1$ for large $n$. Both cases contradict $\mathbb{P}(\mathbb{N}) = 1$. A phrase such as "pick a natural number at random" has no meaning until someone gives the weights.

::: pitfall pit:ps-weights-not-density (Weights need not be equal)
On a finite set we often take equal weights. On a countably infinite set, equal weights are impossible, as the non-example shows. So a discrete model on an infinite set always prefers some outcomes. When a problem speaks of "a random integer", ask which weights it means, or whether it means a limit of fair choices on $\{1, \ldots, n\}$.
:::

::: check chk:ps-discrete
1. On $\{1, 2, 3, \ldots\}$ with $p(n) = 2^{-n}$, find the probability that the first head comes at a toss divisible by 3.
2. For which $c$ is $p(n) = c \cdot 3^{-n}$, $n = 0, 1, 2, \ldots$, a weight function?
3. Why does @def:discrete-probability-space not work for the infinite coin tosses of @sec:ps-beyond-finite?
:::
