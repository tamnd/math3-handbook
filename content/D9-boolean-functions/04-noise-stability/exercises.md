---
title: Exercises
---

::: exercise exr:nstb-and-two {level=1}
Use the expansion of $\mathrm{AND}_2$ in @ex:wcub-and-two to find $T_\rho \mathrm{AND}_2$ and $\operatorname{Stab}_\rho[\mathrm{AND}_2]$. Check the value of $T_\rho \mathrm{AND}_2$ at the point $(-1, -1)$ directly from @def:nstb-noise-operator. Then find $\operatorname{NS}_\delta[\mathrm{AND}_2]$ and its value at $\delta = \frac{1}{10}$.
:::

::: exercise exr:nstb-parity {level=1}
Let $|S| = k$. Show that $\operatorname{Stab}_\rho[\chi_S] = \rho^k$ in two ways: from @eq:nstb-stability, and from the independence of the pairs $(x_i, y_i)$. Find $\operatorname{NS}_\delta[\chi_S]$. For which $\delta$ is it equal to $\frac{1}{2}$?
:::

::: exercise exr:nstb-dictator {level=1}
Find $\operatorname{NS}_\delta[x_i]$ from @def:nstb-noise-operator, and check it with @eq:nstb-sensitivity. Show that $\operatorname{NS}_\delta[-f] = \operatorname{NS}_\delta[f]$ for every Boolean $f$.
:::

::: exercise exr:nstb-mean {level=1}
Show in two ways that $\mathbb{E}[T_\rho f] = \mathbb{E}[f]$ for every $f$ and every $\rho$: from @eq:nstb-noise-operator, and from the fact that the copy $y$ of a uniform $x$ is uniform. Show also that $T_\rho$ maps each constant function to itself.
:::

::: exercise exr:nstb-rankings {level=1}
Five voters have the rankings $a > b > c$, $b > a > c$, $c > b > a$, $a > c > b$ and $b > c > a$. Write down the pair votes $x$, $y$ and $z$ of @def:nstb-election. Let $\mathrm{Maj}_5$ decide each pair. Is the result rational? If it is, which voter has this ranking?
:::

::: exercise exr:nstb-increasing {level=2}
Show that the map $\rho \mapsto \operatorname{Stab}_\rho[f]$ is increasing on $[0, 1]$ for every $f$. Give a Boolean $f$ for which it is not increasing on $[-1, 1]$. Show that $\operatorname{NS}_\delta[f]$ is increasing in $\delta$ on $[0, \frac{1}{2}]$ for every Boolean $f$.
:::

::: exercise exr:nstb-tribes {level=2 compute=true}
Let $f = \mathrm{Tribes}_{3, 5}$ on $15$ bits. Compute $\operatorname{Stab}_{1/2}[f]$ exactly in two ways: by the fast transform of Chapter 1 and @eq:nstb-stability, and by the probabilities $P$ and $A$ of @ex:nstb-tribes. Then find $\mathbb{E}[f]$ and the covariance of $f(x)$ and $f(y)$, and compare it with the bound $4 s (q - p^2)$ of @ex:nstb-tribes.
:::

::: exercise exr:nstb-influence-bound {level=2}
Let $f$ be Boolean and $0 \le \delta \le 1$. Show that $\operatorname{NS}_\delta[f] \le \delta \, \mathbf{I}[f]$. For $\delta > 0$, show that equality holds exactly when $f$ is a constant, a dictator $x_i$ or its negation. Check the bound for $\mathrm{Maj}_9$ at $\delta = \frac{1}{10}$.
:::

::: exercise exr:nstb-contraction {level=2}
Let $1 \le p < \infty$ and $-1 \le \rho \le 1$, with the norms of @eq:wcub-inner. Show that $\lVert T_\rho f \rVert_p \le \lVert f \rVert_p$ for every $f$, with @thm:jensen for the mean over the copy $y$. Show also that $\lVert T_\rho f \rVert_\infty \le \lVert f \rVert_\infty$.
:::

::: exercise exr:nstb-dictator-rational {level=2}
Use the election of @def:nstb-election.

1. Let $f = g = h = x_1$. Show without @thm:nstb-kalai that the result is always the ranking of voter 1.
2. Let $f = g = h$ be the constant $1$. Find the result of each profile, and check it with @eq:nstb-kalai.
3. Let $n = 2$ and $f = g = h = \mathrm{AND}_2$. Find $\Pr[\text{rational}]$ with @eq:nstb-kalai and @exr:nstb-and-two.
4. Which conditions of @thm:nstb-arrow fail in part 2, and which fail in part 3?
:::

::: exercise exr:nstb-culture {level=2}
@thm:nstb-kalai assumes impartial culture. Here are two other laws for the ranking of a voter, with $f = g = h$ and independent voters.

1. Each voter has $a > b > c$ or its reverse $c > b > a$, each with probability $\frac{1}{2}$. Show that every odd rule $f$ gives a rational result for every such profile.
2. Each voter has one of $a > b > c$, $b > c > a$ and $c > a > b$, each with probability $\frac{1}{3}$. Show that $x_i$ is not uniform, but $\mathbb{E}[x_i y_i] = -\frac{1}{3}$ as before.
3. Under the law of part 2, let $n = 3$ and $f = \mathrm{Maj}_3$. Show that a circle comes with probability $\frac{2}{9}$, and compare with @ex:nstb-three-voters. Why does @thm:nstb-kalai not apply?
:::

::: exercise exr:nstb-recursive {level=2}
Let $R_h$ be the recursive majority of @ex:nstb-recursive, and let $t_h = \operatorname{Stab}_\rho[R_h]$ for some $\rho \in (0, 1)$.

1. Show that $t_h \le \rho \big( \frac{3 + \rho^2}{4} \big)^h$, so that $\operatorname{NS}_\delta[R_h] \to \frac{1}{2}$ for each $\delta \in (0, \frac{1}{2})$.
2. For $\delta = \frac{1}{10}$, find the least $h$ with $\operatorname{NS}_\delta[R_h] > 0.4$, and the number of bits of this $R_h$.
3. What happens for $\frac{1}{2} \le \delta < 1$?
:::

::: exercise exr:nstb-polynomial {level=2}
Fix $f$ and $x$. Show that $\rho \mapsto T_\rho f(x)$ is a polynomial of degree at most $n$, with the coefficient $f^{=k}(x) = \sum_{|S| = k} \hat{f}(S) \chi_S(x)$ at $\rho^k$. Then prove the same without @prop:nstb-noise-operator: show that
$$ T_\rho f(x) = \sum_{y} f(y) \prod_{i=1}^{n} \frac{1 + \rho x_i y_i}{2} , $$
and expand the product. Conclude that $\operatorname{Stab}_\rho[f]$, as a function of $\rho$, determines the weights $W^k[f]$.
:::

::: exercise exr:nstb-derivative {level=3}
Let $f$ be Boolean.

1. Show that the derivative of $\rho \mapsto \operatorname{Stab}_\rho[f]$ at $\rho = 1$ is $\mathbf{I}[f]$. Check it for $\mathrm{Maj}_3$.
2. Conclude that $\operatorname{NS}_\delta[f] = \delta \, \mathbf{I}[f] + O(\delta^2)$ as $\delta \to 0$, for fixed $n$.
3. Prove part 2 again without Fourier coefficients. Split the event $f(x) \ne f(y)$ by the number of coordinates that the noise changes, and bound the probability that it changes two or more.
:::

::: exercise exr:nstb-odd-negative {level=3}
Let $-1 < \rho < 0$.

1. Show that every odd $f$ has $\operatorname{Stab}_\rho[f] = -\operatorname{Stab}_{-\rho}[f]$.
2. Show that every odd Boolean $f$ has $\operatorname{Stab}_\rho[f] \ge \rho$, with equality only for $f = \pm x_i$. So among the odd Boolean functions the dictators are the least stable.
3. Show that the same bound holds for every Boolean $f$, odd or not, with the same case of equality.
4. What happens at $\rho = -1$?
5. Give Step 2 of the proof of @thm:nstb-arrow with part 3 in place of the fact that $f$ is odd. What does the proof still need Step 1 for?
:::

::: exercise exr:nstb-three-rules {level=3}
Let $f$, $g$ and $h$ be any three Boolean functions on $n$ bits.

1. Show that under impartial culture
$$ \Pr[\text{rational}] = \frac{3}{4} - \frac{1}{4} \sum_{S} \Big( -\frac{1}{3} \Big)^{|S|} \big( \hat{f}\hat{g} + \hat{g}\hat{h} + \hat{h}\hat{f} \big)(S) , $$
where $(\hat{f}\hat{g})(S) = \hat{f}(S) \hat{g}(S)$.
2. Let $n = 2$, $f = g = x_1$ and $h = x_2$. Find $\Pr[\text{rational}]$ from part 1, and check it by a count of the $36$ profiles.
3. Let $n = 3$, $f = x_1$, $g = x_2$ and $h = x_3$. Find $\Pr[\text{rational}]$, and explain the value without Fourier coefficients.
:::

::: exercise exr:nstb-decisive-arrow {level=4}
This exercise proves @cor:nstb-arrow-many again, without Fourier coefficients. There are $m \ge 3$ candidates, each voter ranks them without ties, and the rules $f_{uw}$ respect unanimous votes and give a ranking for every profile. Say that society puts $u$ above $w$ when the rule of the pair gives this result. Fix a candidate $b$.

1. Let each voter put $b$ at the top or at the bottom of the ranking. Show that society also puts $b$ at the top or at the bottom. Hint: if society has $a$ above $b$ and $b$ above $c$, move $c$ to the place directly above $a$ in every ranking.
2. Start with a profile in which every voter puts $b$ at the bottom. Move $b$ to the top, first for voter 1, then for voter 2, and so on. Show that there is a first voter $i$ whose move puts $b$ at the top for society. So voter $i$ is a pivotal coordinate for the rule of each pair $\{a, b\}$ at this point.
3. Show that voter $i$ decides every pair $\{a, c\}$ that does not contain $b$: $f_{ac} = x_i$. Hint: let voter $i$ put $b$ between $a$ and $c$.
4. Show that voter $i$ also decides the pairs that contain $b$. Hint: use a third candidate and part 3 for it.
:::

::: exercise exr:nstb-lean-one-bit {level=2 lean=true}
On one bit, write `true` for $-1$. The noise operator on one bit is $T_\rho f(b) = \frac{1 + \rho}{2} f(b) + \frac{1 - \rho}{2} f(\lnot b)$. Prove in Lean that $T_\rho T_\sigma f = T_{\rho \sigma} f$, part 2 of @prop:nstb-noise-operator for $n = 1$.

```lean
import Mathlib.Tactic

noncomputable def T (ρ : ℝ) (f : Bool → ℝ) (b : Bool) : ℝ := (1 + ρ) / 2 * f b + (1 - ρ) / 2 * f (!b)

theorem T_comp (ρ σ : ℝ) (f : Bool → ℝ) (b : Bool) : T ρ (T σ f) b = T (ρ * σ) f b := by
  sorry
```
:::

## Talk about it

- A friend says that the majority is the safest rule, because it treats every voter alike. Use the table of @sec:nstb-opening and @prop:nstb-stability to explain what the dictator does better, and what it does worse.
- The formula of Kalai assumes that each voter chooses a ranking at random. Real voters do not. Is $0.91226$ still a useful number? What does @exr:nstb-culture say about it?
- *Teach it.* Explain the proof of @thm:nstb-arrow at a blackboard in ten minutes. First show why the profile with the votes $x$, $-x$ and $\mathbf{1}$ exists, and then why the weight at level 1 must be $1$.
- Project: compute $\operatorname{Stab}_\rho$ for all halfspaces on $5$ bits with small integer weights, and find for which $\rho$ some halfspace is less stable than $\mathrm{Maj}_5$. Compare your result with @rem:nstb-least-stable.
