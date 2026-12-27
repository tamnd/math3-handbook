---
title: Exercises
---

::: exercise exr:mbch-loud-adder {level=1}
Both senders of the adder send independent bits with $\mathbb{P}(1) = 0.9$. Find $a$, $b$, $c$ and the two upper corners. Does this pentagon add a point to the region?
:::

::: exercise exr:mbch-both-letters {level=1}
The output is the pair $Y = (X_1, X_2)$, with $|\mathcal{X}_1| = 4$ and $|\mathcal{X}_2| = 2$. Find the two upper corners for given input laws. What is the region?
:::

::: exercise exr:mbch-star {level=1}
1. Compute $0.1 * 0.1$, $0.05 * 0.2$ and $0.25 * 0.3$.
2. For which $q$ is $0.1 * q = 0.34$?
:::

::: exercise exr:mbch-erasure-degraded {level=1}
The channels to $Y$ and $Z$ are erasure channels with the noises 0.3 and 0.5. Is the pair degraded? If so, find $V$.
:::

::: exercise exr:mbch-xor {level=2}
Two senders with bits have the output $Y = X_1 \oplus X_2$. Find the capacity region. Is time sharing needed?
:::

::: exercise exr:mbch-equal-rates {level=2}
Take the two binary symmetric channels with the noises 0.05 and 0.2. Both receivers shall get the same rate. Which rate do turns give, and with which share of the time? Compare with a superposition code with $\beta = 0.064$.
:::

::: exercise exr:mbch-three-senders {level=2}
Three senders have the powers $P_1, P_2, P_3$ and one receiver with normal noise $N$. The receiver finds the messages one after the other, in the order 1, 2, 3.

1. Which three rates does it allow? Show that their sum is $C\big( \frac{P_1 + P_2 + P_3}N \big)$.
2. Compute the rates for $P_1 = P_2 = P_3 = 10$ and $N = 1$.
:::

::: exercise exr:mbch-many-senders {level=2}
Let $k$ senders have the power $P$ each, with normal noise $N$ at the receiver.

1. Show as in the proof of @thm:mbch-gaussian-mac that the sum of the rates is at most $C(\frac{kP}N)$. Show that turns reach this sum.
2. Compute the sum and the rate of one sender for $\frac PN = 10$ and $k = 10$ and 100. What happens for $k \to \infty$?
:::

::: exercise exr:mbch-erasure-receivers {level=2}
The channels to $Y$ and $Z$ are erasure channels with the noises $\alpha_1 \le \alpha_2 < 1$. Show that the capacity region is the triangle
$$ \frac{R_1}{1 - \alpha_1} + \frac{R_2}{1 - \alpha_2} \le 1 . $$
So here clouds do not beat turns.
:::

::: exercise exr:mbch-common-message {level=2}
In a degraded broadcast channel there is a third message $m_0$ of the rate $R_0$, which both receivers want. All three messages are independent and uniform. Let $R_0, R_1, R_2 > 0$. Show that $(R_0, R_1, R_2)$ lies in the closure of the achievable triples if and only if $(R_1, R_0 + R_2)$ lies in the capacity region of the channel.
:::

::: exercise exr:mbch-feedback-degraded {level=2}
Let the channel be physically degraded, and let the sender see $(Y_i, Z_i)$ after each step. So $x_i$ is a function of $m_1$, $m_2$ and the earlier outputs. Put $U_i = (m_2, Y^{i-1}, Z^{i-1})$.

1. Show that $I(m_1; Y^n, Z^n \mid m_2) \le \sum_i I(X_i; Y_i \mid U_i)$.
2. Show that $I(m_2; Z^n) \le \sum_i I(U_i; Z_i)$.
3. Conclude that feedback does not enlarge the region.
:::

::: exercise exr:mbch-adder-zero-error {level=2}
1. Show that for the adder a code with $n = 1$ and no error has $M_1 M_2 \le 2$.
2. Use the code of @sec:mbch-opening again and again. Which pair $(R_1, R_2)$ does it give for even $n$, without error? Where does this point lie in @fig:mbch-pentagon?
:::

::: exercise exr:mbch-power-target {level=2}
Let $P = 10$, $N_1 = 1$ and $N_2 = 5$ as in @ex:mbch-power-split. The far phone needs the rate $\frac12$. Which share $\alpha$ is left for the near phone, and which rate does it get? Compare with turns that use the power 10 in each step.
:::

::: exercise exr:mbch-slepian-wolf {level=3}
Let $(U_i, V_i)$ be independent pairs with the law $p(u, v)$ on finite sets. Anna sees $U^n$ and sends a number $f_1(U^n)$ from $\{1, \ldots, M_1\}$. Ben sees $V^n$ and sends $f_2(V^n)$ from $\{1, \ldots, M_2\}$. The receiver shall find $(U^n, V^n)$ from the two numbers. Let $M_j = \lceil 2^{n R_j} \rceil$.

1. Fix $v^n$. Show that at most $2^{n (H(U \mid V) + 2 \varepsilon)}$ words $u^n$ are jointly typical with $v^n$.
2. Draw all values of $f_1$ and $f_2$ independently and uniformly. Show that the error goes to 0 if $R_1 > H(U \mid V)$, $R_2 > H(V \mid U)$ and $R_1 + R_2 > H(U, V)$.
3. Show with Fano's inequality that errors that go to 0 need $R_1 \ge H(U \mid V)$, $R_2 \ge H(V \mid U)$ and $R_1 + R_2 \ge H(U, V)$.
4. Find the three bounds for the pair that is uniform on $(0, 0)$, $(0, 1)$, $(1, 1)$.
:::

::: exercise exr:mbch-source-pair {level=3}
Anna and Ben see the words $U^n$ and $V^n$ of the source in part 4 of @exr:mbch-slepian-wolf. They want to send them over the adder with $n$ steps.

1. Give a way without any error.
2. Show that a plan in two separate jobs fails: no pair $(R_1, R_2)$ is above the bounds of @exr:mbch-slepian-wolf and in the capacity region of the adder.
3. The plan of part 1 brings 1.585 bits in each step. Why does this not contradict @thm:mbch-mac-converse?
:::

::: exercise exr:mbch-gerber-words {level=4 source=wynerziv1973}
Let $U$ have finitely many values, and let $Y^n$ be a word of bits. Let $Z_i = Y_i \oplus B_i$, where the $B_i$ are independent bits with $\mathbb{P}(B_i = 1) = q \le \frac12$, and also independent of $(U, Y^n)$.

1. Show that $H(Z_i \mid Z^{i-1}, U) \ge H(Z_i \mid Y^{i-1}, U)$.
2. Show that $H(Z^n \mid U) \ge n \, f_q\big( \frac1n H(Y^n \mid U) \big)$.
3. Let $U$ be constant and $0 < q < \frac12$. Give words $Y^n$ with equality for each value of $\frac1n H(Y^n)$ in $[0, 1]$.
:::

::: exercise exr:mbch-z-search {level=3 compute=true}
The strong channel sends 0 to 0 always and 1 to 0 with the chance $e$. The weak channel is binary symmetric with the noise 0.1.

1. Show that the pair is degraded with this strong receiver if and only if $e \le \frac19$.
2. Let $e = 0.1$. Search over letters $U$ with two values and laws $p(x \mid u)$ on a grid. Compute the pairs of @eq:mbch-degraded-pairs and the convex hull of them.
3. Compare with turns for $R_2 = 0.1$, 0.2, 0.3 and 0.4. Is your result the capacity region?
:::

::: exercise exr:mbch-lean-star {level=2 lean=true}
Three noisy steps in a row give the same result whether the first two or the last two are joined first. For $0 \le a, b \le \frac12$ the number $a * b$ lies between $\max(a, b)$ and $\frac12$. Prove both facts in Lean:

```lean
import Mathlib.Basic.Real.Basic
import Mathlib.Tactic

def bstar (a b : ℝ) : ℝ := a * (1 - b) + (1 - a) * b

theorem bstar_assoc (a b p : ℝ) : bstar a (bstar b p) = bstar (bstar a b) p := by
  sorry

theorem bstar_bounds (a b : ℝ) (ha₀ : 0 ≤ a) (ha : a ≤ 1 / 2)
    (hb₀ : 0 ≤ b) (hb : b ≤ 1 / 2) :
    max a b ≤ bstar a b ∧ bstar a b ≤ 1 / 2 := by
  sorry
```
:::

## Talk about it

- **Teach a classmate.** Explain with two friends and the sum of fingers why two people can send more than one bit in each step. Which sums are not clear?
- **Discuss.** In a full room many pairs talk at the same time. Which channel of this chapter is closest to this? What do people do that our senders cannot do?
- **Project.** Write a message in large letters and fill the strokes with small writing. Find the distances from which one can read the large and the small text. Say what is the cloud and what is the word in it.
