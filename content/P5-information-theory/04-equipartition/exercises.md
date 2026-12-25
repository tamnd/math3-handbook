---
title: Exercises
---

::: exercise exr:aepr-four-tosses {level=1}
A coin shows $1$ with the chance $\frac14$, and $n = 4$. List the typical sets $T_{0.1}^4$ and $T_{0.4}^4$. How many words do they have, and which probability? Does the most likely word belong to them?
:::

::: exercise exr:aepr-count-types {level=1}
1. How many types are there for two letters and the length $n$?
2. Compute $\lvert T(P) \rvert$ and $2^{nH(P)}$ for $n = 10$ and the types $(\frac12, \frac12)$ and $(\frac15, \frac45)$.
:::

::: exercise exr:aepr-triangle {level=1}
A walker on the corners of a triangle goes to the next corner clockwise with the chance $a$, and counterclockwise with the chance $1 - a$, where $0 \le a \le 1$. Find the entropy rate of the stationary walk. For which $a$ is it largest, and for which $a$ is it $0$?
:::

::: exercise exr:aepr-uniform-variance {level=1}
Compute the varentropy of the uniform law on $k$ letters, and of the law $(\frac12, \frac14, \frac14)$. Which correction $\sqrt{nV} \, Q^{-1}(0.01)$ does the second law have for $n = 400$?
:::

::: exercise exr:aepr-graph-walk {level=2}
Let $G$ be a finite connected graph with $m \ge 1$ edges. The walk goes from each vertex to a neighbour that is chosen uniformly, and it starts with its stationary law (@ex:markov-graph-walk).

1. Show that its entropy rate is $\frac1{2m} \sum_v \deg(v) \log \deg(v)$.
2. Find the rate for a star with $m$ leaves and for a path with $m \ge 2$ edges.
:::

::: exercise exr:aepr-mean-falls {level=2}
Let $X_1, X_2, \ldots$ be a stationary source. Show that $\frac1{n+1} H(X^{n+1}) \le \frac1n H(X^n)$ for all $n \ge 1$. When does equality hold?
:::

::: exercise exr:aepr-hoeffding {level=2}
Let $p$ be a law on $\mathcal{X}$ with the largest value $p_{\max}$ and the smallest positive value $p_{\min} < p_{\max}$.

1. Show with @thm:hoeffding that the probability outside $T_\varepsilon^n$ is at most $2 \exp(-2 n \varepsilon^2/\Delta^2)$ with $\Delta = \log \frac{p_{\max}}{p_{\min}}$.
2. For the coin with the chance $0.1$ and $\varepsilon = 0.05$, compare this with @eq:aepr-chebyshev for $n = 1000$, $5000$ and $10{,}000$.
:::

::: exercise exr:aepr-random-box {level=2}
A box in $n$ dimensions has independent side lengths $X_1, \ldots, X_n$, uniform on $(0, 1)$. Let $W_n = X_1 \cdots X_n$ be its volume. A cube with the same volume has the side $W_n^{1/n}$. Show that this side tends to $\frac1e$ with probability one. Compare it with the side of a cube that has the volume $\mathbb{E} W_n$, and explain the difference.
:::

::: exercise exr:aepr-function-rate {level=2}
Let $X_1, X_2, \ldots$ be a stationary source and $Y_i = f(X_i)$ for a function $f$.

1. Show that the entropy rate of $Y$ is at most the entropy rate of $X$.
2. Give an example with $H(Y_1) < H(X_1)$ in which both rates are equal and positive.
:::

::: exercise exr:aepr-golden {level=2}
A chain on $\{0, 1\}$ goes from $0$ to $1$ with the chance $a$, where $0 < a \le 1$, and from $1$ always to $0$. So the word $11$ never occurs. Find the entropy rate, and show that its largest value is $\log \frac{1 + \sqrt5}2 = 0.694$. Which $a$ gives it?
:::

::: exercise exr:aepr-exact-type {level=2}
Let $0 < a < 1$ be rational, and let $n$ run through the numbers for which $an$ is whole.

1. Show with @thm:stirling that $\log \binom n{an} = n h(a) - \frac12 \log(2 \pi n a (1 - a)) + r_n$ with $r_n \to 0$. Test it for $n = 1000$ and $a = 0.1$.
2. A word of $n$ bits is stored in two parts: first the number of its ones, then its number in a list of the words with this many ones. Compare the length with $n h(\frac kn)$, where $k$ is the number of ones.
:::

::: exercise exr:aepr-rate-zero {level=2}
Choose a random number $M \ge 1$ with $\mathbb{P}(M = m) = 2^{-m}$, and then $U$ uniform on $\{0, 1, \ldots, M - 1\}$. Let $X_i = 1$ if $i - U$ is a multiple of $M$, and $X_i = 0$ otherwise. Show that this source is stationary with the entropy rate $0$, but $H(X_n \mid X^{n-1}) > 0$ for all $n$.
:::

::: exercise exr:aepr-graph-rate {level=3}
Let $S$ be the vertex set of a finite directed graph with a path from each vertex to each vertex. Let $A(x, y) = 1$ if there is an edge from $x$ to $y$, and $A(x, y) = 0$ otherwise. By a theorem of Perron and Frobenius, which you can use, there are $\lambda > 0$ and $v : S \to (0, \infty)$ with $\sum_y A(x, y) v(y) = \lambda v(x)$ for all $x$, if the graph has an edge.

1. Show that $Q(x, y) = \frac{A(x, y) v(y)}{\lambda v(x)}$ is the transition matrix of an irreducible chain, and that its rate is $\log \lambda$.
2. Show that each stationary chain that moves along edges of the graph has a rate of at most $\log \lambda$.
3. Show that each eigenvalue $\mu$ of $A$ has $\lvert \mu \rvert \le \lambda$. Check part 2 with @exr:aepr-golden.
:::

::: exercise exr:aepr-universal-exponent {level=3}
Let $p(a) > 0$ for all $a \in \mathcal{X}$, and $H(p) < R < \log \lvert \mathcal{X} \rvert$. Show that the exponent $E$ in @thm:aepr-universal is exact: $-\frac1n \log p^n(A_n^c) \to E$.
:::

::: exercise exr:aepr-zero-variance {level=3}
1. Let $p$ be uniform on a support of $k \ge 2$ letters. Show that $\log N_n(\delta) - nH(p) \to \log(1 - \delta)$ for each $\delta$ in $(0, 1)$.
2. Now let $p$ be any law, and suppose that $\log N_n(\delta) - nH(p)$ is bounded for one $\delta \ne \frac12$. Show that $p$ is uniform on its support.
3. Why does part 2 exclude $\delta = \frac12$?
:::

::: exercise exr:aepr-exponential {level=4 source=birch1962}
In @prop:aepr-hidden let all transition chances be positive, with the least value $m$ and the largest value $M$. Let $\theta = \frac mM$. Show that the two bounds meet at an exponential speed: $H(Y_n \mid Y^{n-1}) - H(Y_n \mid Y^{n-1}, X_1) \le (1 - \theta)^{n-1} H(X_1)$.

1. Fix a word $y^{n-1}$ of positive probability. Show that given $Y^{n-1} = y^{n-1}$ the variables $X_1, \ldots, X_n$ form a Markov chain, with transition chances $K_i(x, x')$ that depend on $i$.
2. Find a law $\nu_i$ with $K_i(x, x') \ge \theta \nu_i(x')$ for all $x, x'$. So with the chance $\theta$ the next state does not depend on the state before it.
3. Deduce $I(X_1; X_{i+1}) \le (1 - \theta) I(X_1; X_i)$ under this condition, with @exr:mutu-erasure and @thm:mutu-data-processing. Then finish the proof.
:::

::: exercise exr:aepr-least-table {level=2 compute=true}
For the coin with the chance $0.1$ compute $\log N_n(\delta)$ exactly for $n = 100, 200, 500, 1000, 2000, 5000$ and $\delta = 0.01, 0.1, 0.5$. Compare it with $nH$ and with $nH + \sqrt{nV} \, Q^{-1}(\delta)$. How does the error of the second approximation grow with $n$? Guess a third term.
:::

::: exercise exr:aepr-lean-choose {level=2 lean=true}
Prove in Lean that at most $2^{n h(k/n)}$ words of $n$ bits have $k$ ones. Mathlib measures the binary entropy in nats, so the bound is $e^{n h(k/n)}$ there. Use that one term of the binomial sum $(p + (1 - p))^n$ is at most $1$.

```lean
import Mathlib.Analysis.SpecialFunctions.BinaryEntropy
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Tactic

theorem choose_le_exp_binEntropy {n k : ℕ} (hk : 0 < k) (hkn : k < n) :
    (n.choose k : ℝ) ≤ Real.exp (n * Real.binEntropy (k / n)) := by
  sorry
```
:::

## Talk about it

- **Teach a classmate.** Explain why nobody expects the most likely word of $1000$ biased tosses. Use a table with the number of words and the probability of one word.
- **Discuss.** A friend says: "All typical words have the same probability." In which sense is this right, and in which sense is it wrong by a factor of $2^{95}$?
- **Project.** Repeat Shannon's experiment. Hide a text, let somebody guess each sign, and count the guesses. How does the part of the right first guesses change when $0$, $5$ or $50$ signs before it are known?
