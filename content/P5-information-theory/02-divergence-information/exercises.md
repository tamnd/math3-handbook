---
title: Exercises
---

::: exercise exr:mutu-loaded-dice {level=1}
Two dice have the laws $p = (\frac14, \frac14, \frac18, \frac18, \frac18, \frac18)$ and $q = (\frac12, \frac14, \frac18, \frac1{16}, \frac1{32}, \frac1{32})$.

1. Compute $D(p \,\Vert\, q)$ and $D(q \,\Vert\, p)$ without a calculator.
2. The die $p$ is thrown, and a player asks $1, 2, 3, 4, 5, 5$ questions for the six faces. How many questions does he need on average, and how many are enough?
:::

::: exercise exr:mutu-three-bits-sum {level=1}
Let $X_1, X_2, X_3$ be independent fair bits and $S = X_1 + X_2 + X_3$. Compute $I(X_1; S)$, $I(X_1, X_2; S)$ and $I(X_1; S \mid X_2)$.
:::

::: exercise exr:mutu-infinite {level=1}
Let $p = (0.9, 0.1)$ and $q = (1, 0)$.

1. Compute both divergences.
2. We get $n$ samples and never want to say "$p$" when $q$ is true. For which $n$ is the error under $p$ at most $0.01$?
:::

::: exercise exr:mutu-self {level=1}
Show that $I(X; X) = H(X)$ and $I(X; g(X)) = H(g(X))$ for each function $g$. When is $I(X; Y) = H(X)$?
:::

::: exercise exr:mutu-markov-condition {level=2}
Let $X \to Y \to Z$ be a Markov triple.

1. Show that $I(X; Y \mid Z) = I(X; Y) - I(X; Z)$. So the condition cannot raise the information here.
2. Compute $I(X_0; X_1 \mid X_2)$ for the copies of @ex:mutu-ten-copies with $p = 0.1$.
:::

::: exercise exr:mutu-entropy-concave {level=2}
Prove with @lem:mutu-log-sum, and without @thm:entr-concave, that $H(\lambda p + (1 - \lambda) r) \ge \lambda H(p) + (1 - \lambda) H(r)$. When does equality hold for $0 < \lambda < 1$?
:::

::: exercise exr:mutu-sufficient {level=2}
Suppose that $\mathbb{P}(X = x \mid U = u) = g(T(x), u) \, k(x)$ for all $x$ and $u$, with nonnegative functions $g$ and $k$ and a statistic $T$.

1. Prove that $I(U; T(X)) = I(U; X)$ for each law of $U$.
2. A die with an unknown law $u$ is thrown $n$ times. Which statistic loses nothing?
:::

::: exercise exr:mutu-binomial {level=2}
Let $B_{n,a}$ be the law of the number of heads in $n$ tosses of a coin with the chance $a$.

1. Show that $D(B_{n,a} \,\Vert\, B_{n,b}) = n \, d(a \,\Vert\, b)$ for $0 < a, b < 1$.
2. Compute it for $n = 100$, $a = 0.5$ and $b = 0.6$.
:::

::: exercise exr:mutu-chi-square {level=2}
Let $q(x) > 0$ for all $x$, and $\chi^2(p, q) = \sum_x \frac{(p(x) - q(x))^2}{q(x)}$.

1. Show that $D(p \,\Vert\, q) \le \log(1 + \chi^2(p, q)) \le \frac1{\ln 2} \chi^2(p, q)$.
2. Let $q(x) \ge q_0 > 0$ for all $x$. Show that $D(p \,\Vert\, q) \le \frac2{q_0 \ln 2} d_{TV}(p, q)^2$.
3. For the coins $0.6$ and $0.5$, compare the bounds of part 1 with $D$ and with the bound of Pinsker.
:::

::: exercise exr:mutu-uniform-chain {level=2}
A chain on $m$ states has a matrix $W$ of transition probabilities whose [[stationary-distribution|stationary law]] is uniform. Show that the entropy $H(p_k)$ of the law after $k$ steps never decreases in $k$.
:::

::: exercise exr:mutu-stationary {level=2}
1. Let $\pi$ be a stationary law of the channel $W$ from $\mathcal{X}$ to $\mathcal{X}$. Show that $D(p_k \,\Vert\, \pi)$ never increases along the chain.
2. Take two states with the rows $(0.9, 0.1)$ and $(0.4, 0.6)$ and the start in the second state. Compute $D(p_k \,\Vert\, \pi)$ and $H(p_k)$ for $k = 0, 1, 2, 3$. What do you see for the entropy?
:::

::: exercise exr:mutu-erasure {level=2}
The erasure channel with the chance $\alpha$ replaces its input by a new letter $e$ with the probability $\alpha$, and otherwise sends the input as it is. The input $X$ has values in a finite set, and $U \to X \to Y$. Show that $I(U; Y) = (1 - \alpha) I(U; X)$.
:::

::: exercise exr:mutu-small-tilt {level=3}
Let $p$ be a law on $\mathcal{X}$, and let $g$ be a function with $\sum_x p(x) g(x) = 0$. For small $\varepsilon$ let $q_\varepsilon(x) = p(x)(1 + \varepsilon g(x))$.

1. Show that $D(p \,\Vert\, q_\varepsilon) = \frac{\varepsilon^2}{2 \ln 2} \sum_x p(x) g(x)^2 + O(\varepsilon^3)$.
2. Show the same for $D(q_\varepsilon \,\Vert\, p)$. So the divergence is nearly symmetric for laws that are close.
:::

::: exercise exr:mutu-chernoff {level=3}
Let $p \ne q$ be positive everywhere on $\mathcal{X}$, and $\varphi(\lambda) = \log \sum_x p(x)^\lambda q(x)^{1 - \lambda}$ for $0 \le \lambda \le 1$. Let $C = -\min \varphi$.

1. Show that $\varphi$ is strictly convex, and that it has its minimum at a point $\lambda^* \in (0, 1)$. For the law $r(x) = p(x)^{\lambda^*} q(x)^{1 - \lambda^*} 2^C$, show that $D(r \,\Vert\, p) = D(r \,\Vert\, q) = C$.
2. Find a test for which both errors are at most $2^{-nC}$.
3. Show that for each test the larger error is at least $2^{-nC - c \sqrt n - 2}$ with a constant $c$. Use @thm:mutu-stein for the pairs $(r, p)$ and $(r, q)$.
:::

::: exercise exr:mutu-best-constant {level=3}
Let $U$ and $X$ be fair bits with $\mathbb{P}(X = U) = \frac12 + \delta$, and let $Y$ be $X$ after the binary symmetric channel with the noise $p$. Find $I(U; Y)/I(U; X)$ in the limit $\delta \to 0$. Conclude that $(1 - 2p)^2$ in @thm:mutu-contraction cannot be replaced by a smaller number.
:::

::: exercise exr:mutu-tree {level=4 source=evansschulman1999}
Each node of a tree has $b$ children. The root has a fair bit $S$. Each other node has the bit of its parent, but flipped with the probability $p$, and all these noises are independent. Let $L_n$ be the word of all bits at depth $n$. How much does $L_n$ say about $S$?

1. Let $S'$ be the bit of one child of the root, and $L'$ the word of the bits at depth $n$ below this child. Show that $L' \to S' \to S$, that $S$ is a noisy copy of $S'$, and that $I(S; L') \le (1 - 2p)^2 I(S'; L')$.
2. Show that $I(S; L_n) \le (b (1 - 2p)^2)^n$. Why does @thm:mutu-contraction-many not give this?
3. Let $g$ be any function that guesses $S$ from $L_n$. Show that $\mathbb{P}(g(L_n) = S) \le \frac12 + \sqrt{\frac{\ln 2}2 I(S; L_n)}$. What happens for $n \to \infty$ if $b(1 - 2p)^2 < 1$?
:::

::: exercise exr:mutu-four-bits {level=2 compute=true}
Take $n = 4$ fair bits and all $2^{16} = 65{,}536$ functions $f$ to $\{0, 1\}$.

1. Compute $I(f(X^4); Y^4)$ for the noises $0.01$, $0.05$, $0.1$, $0.25$ and $0.4$. Which functions have the largest value?
2. Find the second largest value for each noise, and a function that attains it.
:::

::: exercise exr:mutu-lean-log-sum {level=2 lean=true}
Prove the log sum inequality for two terms in Lean. Bound each term with `Real.log_le_sub_one_of_pos`, with $t = (a_1 + a_2)/(b_1 + b_2)$.

```lean
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic

theorem log_sum_two {a₁ a₂ b₁ b₂ : ℝ} (ha₁ : 0 < a₁) (ha₂ : 0 < a₂)
    (hb₁ : 0 < b₁) (hb₂ : 0 < b₂) :
    (a₁ + a₂) * Real.log ((a₁ + a₂) / (b₁ + b₂)) ≤
      a₁ * Real.log (a₁ / b₁) + a₂ * Real.log (a₂ / b₂) := by
  sorry
```
:::

## Talk about it

- **Teach a classmate.** Explain with bets why the two costs $0.737$ and $0.531$ differ. Then explain the bits $X$, $Y$ and $X + Y$ modulo $2$ to somebody who draws three discs.
- **Discuss.** A news story passes through five websites, and each one rewrites the page before it. What does data processing say about a sixth page that has read all five?
- **Project.** Take letters of a long text. Estimate the mutual information between a letter and the letter $k$ places later, for $k = 1, \ldots, 10$. How do you see which part of the numbers is only an effect of the finite sample?
