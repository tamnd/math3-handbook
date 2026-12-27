---
title: Exercises
---

::: exercise exr:cpty-random-bit {level=1}
A channel adds a fair random bit. The input is $x \in \{0, 1, 2\}$, and the output is $x + Z$ with $Z = 0$ or $Z = 1$, each with the chance $\frac12$.

1. Write the matrix.
2. Show that $C = 1$, and find all best input laws.
:::

::: exercise exr:cpty-row-distance {level=1}
Show that $C \le \max_{x, x'} D(W_x \,\Vert\, W_{x'})$ for each channel. What does this say if all rows are equal? Give a channel where the right side is $\infty$ and $C$ is not.
:::

::: exercise exr:cpty-erasure {level=1}
An erasure channel with $m \ge 2$ input letters sends each letter unchanged with the chance $1 - \alpha$ and turns it into ? with the chance $\alpha$, where $0 \le \alpha < 1$. Check the condition @eq:cpty-kkt for the uniform law, and find $C$. Is there another best law?
:::

::: exercise exr:cpty-27-keys {level=1}
The typewriter now has 27 keys. Each key prints its own letter or the next one in the circle with equal chances.

1. Find $C$.
2. How many keys can you choose so that no two can be confused?
3. Is every second key still a best law?
:::

::: exercise exr:cpty-z-channel {level=2}
Let the Z-channel have the error $\alpha$ with $0 < \alpha < 1$.

1. Show that $C = \log \big( 1 + 2^{-h(\alpha)/(1 - \alpha)} \big) = \log \big( 1 + (1 - \alpha) \alpha^{\alpha/(1 - \alpha)} \big)$, and find the best chance $s$ of the noisy letter.
2. What is the limit of $s$ for $\alpha \to 1$?
:::

::: exercise exr:cpty-in-a-row {level=2}
A bit goes through $k$ binary symmetric channels with the noise $\varepsilon$, one after the other. Find the capacity of the whole line. Show that it is at most $(1 - 2 \varepsilon)^{2k}$.
:::

::: exercise exr:cpty-processing {level=2}
Let $W$ be a channel from $\mathcal{X}$ to $\mathcal{Y}$ and $V$ a channel from $\mathcal{Y}$ to $\mathcal{Z}$. Let $WV$ be the channel with $(WV)(z \mid x) = \sum_y W(y \mid x) V(z \mid y)$.

1. Show that $C(WV) \le \min(C(W), C(V))$.
2. Find $W$ and $V$ with $C(W) = C(V) = 1$ and $C(WV) = 0$.
:::

::: exercise exr:cpty-mean-row {level=2}
Let $z$ be an input letter of the channel $W$ whose row is a mean of other rows: $W_z = \sum_x a(x) W_x$ for a law $a$ on $\mathcal{X}$ with $a(z) = 0$.

1. Let $p$ be a law with $p(z) > 0$. Move the weight of $z$ to the other letters: $p'(x) = p(x) + p(z) \, a(x)$ for $x \ne z$, and $p'(z) = 0$. Show that $I(p', W) = I(p, W) + p(z) \, I(a, W)$. So the capacity stays the same if the letter $z$ is removed.
2. Let $a$ give positive weight to two letters with different rows. Show that no best law uses $z$.
3. In the second channel of @ex:cpty-three-rows replace the third row by $(0.4, 0.49, 0.11)$. Show that this row is not a mean of the other two, and that no best law uses its letter.
:::

::: exercise exr:cpty-modulo {level=2}
Let $m \ge 3$, and let the channel add noise modulo $m$: the output is $X + Z \bmod m$, where $Z$ is independent of $X$ and has a fixed law on $\{0, \ldots, m - 1\}$.

1. Show that $C = \log m - H(Z)$.
2. Let $Z$ be 0 or 1 with equal chances. Find all best input laws, for odd and for even $m$.
:::

::: exercise exr:cpty-errors-erasures {level=2}
A channel loses a bit with the chance $\alpha$, flips it with the chance $\varepsilon$, and sends it unchanged with the chance $1 - \alpha - \varepsilon$. The reader sees a lost bit as ?. Let $\alpha < 1$ and $\alpha + \varepsilon \le 1$. Show that
$$ C = (1 - \alpha) \Big( 1 - h\Big( \frac{\varepsilon}{1 - \alpha} \Big) \Big) . $$
:::

::: exercise exr:cpty-all-best {level=2}
Let $q^*$ be the output law of the best laws of the channel $W$.

1. Show that a law $p$ is best exactly if $pW = q^*$ and $p(x) = 0$ for each $x$ with $D(W_x \,\Vert\, q^*) < C$.
2. Find all best laws of the channel with the rows $(0.9, 0.1)$, $(0.9, 0.1)$ and $(0.1, 0.9)$.
:::

::: exercise exr:cpty-cost {level=2}
Each use of the letter $x$ costs $b(x) \ge 0$. The mean cost of a law $p$ is $\sum_x p(x) b(x)$.

1. Let $p$ be a law with the output law $q$, and let $s \ge 0$ and $K$ be numbers with $D(W_x \,\Vert\, q) - s \, b(x) \le K$ for each $x$, and with equality if $p(x) > 0$. Show that no law with at most the mean cost of $p$ has a larger information than $p$.
2. A telegraph without noise sends a dot in 1 second and a dash in 2 seconds. Find the largest value of $I(p, W)$ divided by the mean time.
:::

::: exercise exr:cpty-two-typewriters {level=2}
A desk has two typewriters like the one of @sec:cpty-opening, one with 26 keys and one with 10 keys and other letters. In each second the writer presses one key on one of them.

1. Find the capacity and the chance of the large typewriter under a best law.
2. The writer may also press nothing, and the reader sees this. Find the capacity now.
:::

::: exercise exr:cpty-fixed-factor {level=3}
Let the rows of $W$ be linearly independent, and let a best law $p^*$ have $p^*(x) > 0$ for each $x$. Show that $p^*$ is the only best law, and that the laws of the algorithm of @sec:cpty-blahut satisfy $C - I(p_t, W) \le c \, \varrho^t$ for all $t \ge 1$, with constants $c$ and $\varrho < 1$ that do not depend on $t$. You may use Pinsker's inequality (@thm:mutu-pinsker).
:::

::: exercise exr:cpty-convex {level=3}
Let $W$ and $V$ be channels from $\mathcal{X}$ to $\mathcal{Y}$ and $0 \le \lambda \le 1$. In each use nature chooses $W$ with the chance $\lambda$ and $V$ with the chance $1 - \lambda$, independently of everything else. Let $C_1$ be the capacity if nobody sees the choice, and $C_2$ the capacity if the reader sees it together with the output.

1. Show that $C_1 \le C_2 \le \lambda C(W) + (1 - \lambda) C(V)$. So the capacity is a convex function of the channel.
2. Let $W$ be the Z-channel with the error $\frac12$, and let $V$ be the same channel with the roles of 0 and 1 exchanged, for the input and for the output. Compute the three numbers for $\lambda = \frac12$.
:::

::: exercise exr:cpty-few-letters {level=3}
Show that each channel from $\mathcal{X}$ to $\mathcal{Y}$ has a best input law that gives positive weight to at most $|\mathcal{Y}|$ letters.
:::

::: exercise exr:cpty-most-sources {level=4 source=merhavfeder1998}
In @thm:cpty-redundancy the price $R = R(\Theta)$ is the cost for the worst source. A coder could hope to find a law $r$ that is far cheaper for most sources. Let $w$ be a best law on the sources, let $r$ be any law on $\mathcal{X}$, and let $0 < \varepsilon \le 1$. Let $B$ be the set of all $\theta$ with $D(p_\theta \,\Vert\, r) \le (1 - \varepsilon) R$. Show that
$$ w(B) \le e \cdot 2^{-\varepsilon R} . $$
What does this say for a family with a large price $R$?
:::

::: exercise exr:cpty-random-channels {level=2 compute=true}
Make 100 random channels with 4 inputs and 4 outputs. Each entry is an exponential random number, and each row is divided by its sum.

1. Run the algorithm for each channel until the two bounds of @eq:cpty-stop differ by at most $10^{-6}$. How many steps do you need? Report the least, the middle and the largest number, and say which generator and seed you use.
2. How many of the channels have a best law that uses all four letters? Which channels need the most steps, and why?
:::

::: exercise exr:cpty-lean-half {level=2 lean=true}
Mathlib has the binary entropy with the natural logarithm as `Real.binEntropy`. So the capacity of the binary symmetric channel with the noise $p$ is `1 - Real.binEntropy p / Real.log 2`. Prove in Lean that it is 0 only for the noise $\frac12$, and that it falls strictly up to there.

```lean
import Mathlib.Analysis.SpecialFunctions.BinaryEntropy
import Mathlib.Tactic

theorem bsc_capacity_eq_zero (p : ℝ) :
    1 - Real.binEntropy p / Real.log 2 = 0 ↔ p = 1 / 2 := by
  sorry

theorem bsc_capacity_lt {p q : ℝ} (hp : 0 ≤ p) (hpq : p < q)
    (hq : q ≤ 1 / 2) :
    1 - Real.binEntropy q / Real.log 2 <
      1 - Real.binEntropy p / Real.log 2 := by
  sorry
```
:::

## Talk about it

- **Teach a classmate.** Explain with the bad typewriter why pressing all 26 keys brings no more than pressing every second key. Then let your classmate find the best law for a typewriter with 4 keys.
- **Discuss.** A lost bit costs less than a flipped bit. Which kinds of noise in daily life are losses that you notice, and which are errors that you do not notice? What would you do to turn one kind into the other?
- **Project.** Ask friends to read letters that you write quickly, and count which letter they read for which. Make a matrix from the counts and compute its capacity. Which letters does the best law avoid?
