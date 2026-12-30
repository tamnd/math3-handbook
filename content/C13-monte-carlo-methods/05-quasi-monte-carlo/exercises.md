---
title: Exercises
---

::: exercise exr:qmcd-radical-13 {level=1}
Compute $\varphi_2(13)$ and $\varphi_3(13)$. Then find the index $i < 16$ with $\varphi_2(i) = 5/16$.
:::

::: exercise exr:qmcd-equal-spacing {level=1}
Let $0 \le c < 1/n$, and let $x_i = c + i/n$ for $i = 0, \dots, n - 1$. Show that $D^*_n = \frac{1}{2n} + \lvert c - \frac{1}{2n} \rvert$. Which $c$ gives the smallest value?
:::

::: exercise exr:qmcd-koksma-exp {level=1}
Take the first 16 points of the van der Corput sequence in base 2 and $f(x) = e^x$. Find $D^*_{16}$, the bound of @thm:qmcd-koksma, and the true error $Q_{16}(f) - (e - 1)$ to six digits. By what factor is the bound too large?
:::

::: exercise exr:qmcd-fibonacci-13 {level=1}
Take the lattice rule with $n = 13$ and $z = (1, 8)$. List the points as pairs of integers $(k, 8k \bmod 13)$. Find a nonzero $h \in L^\perp$ with the smallest product $\max(1, \lvert h_1 \rvert) \max(1, \lvert h_2 \rvert)$. Compute $e_{13}^2(z)$ from (1) of @sec:qmcd-lattice with $\alpha = 1$ and $\gamma_1 = \gamma_2 = 1$.
:::

::: exercise exr:qmcd-lower-half {level=2}
Show that every list of $n$ points in $[0, 1)^d$ has $D^*_n \ge 1/(2n)$. Use boxes $[0, a)$ with $a = (t, 1, \dots, 1)$ and @prop:qmcd-one-dimension.
:::

::: exercise exr:qmcd-warnock-one-dim {level=2}
Let $d = 1$ and let $x_{(1)} \le \dots \le x_{(n)}$ be the points in increasing order. Use @prop:qmcd-l2-formula to show that

$$ D_2^2 = \frac{1}{12 n^2} + \frac{1}{n} \sum_{i=1}^n \Big( x_{(i)} - \frac{2i - 1}{2n} \Big)^2 . $$

Deduce that the midpoints $(2i - 1)/(2n)$ are the only best set, with $D_2 = 1/(\sqrt{12} \, n)$.
:::

::: exercise exr:qmcd-hk-variation {level=2}
Show that $V_{\mathrm{HK}}(f) = 3$ for $f(x) = x_1 x_2$ on $[0, 1]^2$. For a function $g$ that is not smooth, take a grid of $k \times k$ equal squares, and form the sum over the squares $[a_1, a_1 + \frac{1}{k}] \times [a_2, a_2 + \frac{1}{k}]$ of

$$ \Big\lvert g\big(a_1 + \tfrac{1}{k}, a_2 + \tfrac{1}{k}\big) - g\big(a_1 + \tfrac{1}{k}, a_2\big) - g\big(a_1, a_2 + \tfrac{1}{k}\big) + g(a_1, a_2) \Big\rvert . $$

The variation of Vitali is the supremum of such sums over all grids, and it is part of $V_{\mathrm{HK}}$. Let $g$ be the indicator of $\{x_1 + x_2 \le 1\}$. Show that the sum is at least $k$, so $g$ has infinite variation.
:::

::: exercise exr:qmcd-vdc-sequence {level=2}
Show that the van der Corput sequence in base $b$ is a $(0, 1)$-sequence in base $b$. Use the fact that $\varphi_b(i)$ and $i \bmod b^m$ determine the first $m$ digits of each other.
:::

::: exercise exr:qmcd-dual-lattice {level=2}
Let $L^\perp$ be the dual lattice of the rank-1 lattice rule with $n$ points and generating vector $z$. Show that $L^\perp$ is a subgroup of $\mathbb{Z}^d$ that contains $n \mathbb{Z}^d$. Show that $L^\perp$ has exactly $n^{d-1}$ points in $\{0, \dots, n - 1\}^d$ when $\gcd(z_1, n) = 1$.
:::

::: exercise exr:qmcd-trig-polynomial {level=2}
Take the rule of @exr:qmcd-fibonacci-13 and $f(x) = 1 + \cos(2 \pi (5 x_1 + x_2))$. Show that $Q_{13}(f) = 2$, while $\pi(f) = 1$. Show that the rule is exact for every trigonometric polynomial $\sum_h \hat{f}(h) e^{2 \pi i h \cdot x}$ whose frequencies satisfy $\max(1, \lvert h_1 \rvert) \max(1, \lvert h_2 \rvert) < 5$.
:::

::: exercise exr:qmcd-shift-structure {level=2}
Let $P$ be a rank-1 lattice and $\Delta \in [0, 1)^d$.

1. Show that $P + \Delta$ is a coset of the group $P$ in the torus $[0, 1)^d$.
2. Under the assumption of @prop:qmcd-lattice-error, show that the error of the shifted rule is $\sum_{h \in L^\perp \setminus \{0\}} \hat{f}(h) e^{2 \pi i h \cdot \Delta}$.
3. Show that a shift can change the star discrepancy: compare $\{0, \frac{1}{2}\}$ with its shift by $\frac{1}{4}$.
:::

::: exercise exr:qmcd-cbc-1021 {level=2 compute=true}
Use the function `CBC` of the package in `examples/C13/qmc`, or your own code, to run the construction for $n = 1021$, $d = 20$, $\alpha = 1$ and $\gamma_j = 1/j^2$. Report $z$, the worst-case error $e_n(z)$ and the bound of @thm:qmcd-cbc at $\lambda = 1$. Compare $e_n(z)$ with the errors of 100 random vectors with $z_1 = 1$.
:::

::: exercise exr:qmcd-halton-one-dim {level=3}
Let $d = 1$ and $b \ge 2$. Write $n = \sum_k a_k b^k$ in base $b$, and let $s_b(n) = \sum_k a_k$. Show that the first $n$ points of the van der Corput sequence in base $b$ have $n D^*_n \le s_b(n)$. Show that equality holds for $n = b^k$.
:::

::: exercise exr:qmcd-roth-two {level=3}
Let $n = 2$. Find $m$, the numbers $E_r$ and the bound (1) in the proof of @thm:qmcd-roth. Compute $D_2$ of the set $\{(\frac{1}{4}, \frac{3}{4}), (\frac{3}{4}, \frac{1}{4})\}$ by Warnock's formula, and compare both numbers with $c \sqrt{\log 2}/2$.
:::

::: exercise exr:qmcd-schmidt-sequence {level=3 source=schmidt1972b}
Let $x_0, x_1, \dots$ be a sequence in $[0, 1)$, and let $D^*_n$ belong to its first $n$ points. For $N \ge 2$ let $P_N$ be the $N$ points $(x_i, i/N)$, $i < N$, in $[0, 1)^2$.

1. Show that $N D^*_N(P_N) \le \max_{1 \le n \le N} n D^*_n + 1$.
2. Use Schmidt's theorem of @sec:qmcd-lower to show that $n D^*_n \ge c \log n - 1$ for infinitely many $n$.
:::

::: exercise exr:qmcd-lean-radical-inverse {level=2 lean=true}
Prove in Lean that the radical inverse lies in $[0, 1)$ and is injective on $\mathbb{N}$. The definition works on the list of digits, lowest digit first, as `Nat.digits` gives it.

```lean
/-- The value of a list of base `b` digits, lowest first, read after the point. -/
noncomputable def radInvList (b : ℕ) : List ℕ → ℝ
  | [] => 0
  | a :: l => ((a : ℝ) + radInvList b l) / b

/-- The radical inverse of `i` in base `b`. -/
noncomputable def radInv (b i : ℕ) : ℝ := radInvList b (Nat.digits b i)

example (b i : ℕ) (hb : 2 ≤ b) : radInv b i ∈ Set.Ico (0 : ℝ) 1 := by
  sorry

example (b : ℕ) (hb : 2 ≤ b) : Function.Injective (radInv b) := by
  sorry
```
:::

## Talk about it

- Tell a friend why a grid is a bad set of points in five dimensions, and why the Halton points are better. Use @fig:qmcd-opening and the table of @sec:qmcd-opening.
- For the Halton points in the bases 2 and 3 and $n = 1000$, the bound of @thm:qmcd-halton-bound is about 24 times the true $n D^*_n$. Why do people still use such bounds? What do they tell you, and what do they not tell you?
- A colleague reports a quasi-Monte Carlo estimate with "error $10^{-6}$". Which question do you ask? Which method of @sec:qmcd-randomized gives an honest answer?
- *Teach it.* Draw @fig:qmcd-nets at a blackboard. Show that each of the five families of boxes of area $1/16$ holds one point per box, and then shift the points by a small vector and count again.
- Project: For the stock integrand $g_d$ of @sec:qmcd-next, run a CBC lattice and the Halton points, each with ten random shifts, for $d = 5, 20, 50$. Plot the standard errors against $n$ and fit the slopes.
