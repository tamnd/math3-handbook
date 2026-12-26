---
title: Exercises
---

::: exercise exr:dcsn-half {level=1}
Compute the risk of the constant estimate $\frac12$ of a proportion $p$ for the squared loss. For which $p$ is it smaller than the risk of $X/n$?
:::

::: exercise exr:dcsn-weighted {level=1}
Let $X$ be binomial with $n$ trials and the chance $p \in (0, 1)$, let $A = [0, 1]$, and let the loss be $\frac{(p - a)^2}{p(1 - p)}$. Show that $X/n$ is the Bayes rule for the uniform prior. Treat $X = 0$ and $X = n$ separately.
:::

::: exercise exr:dcsn-plus-one {level=1}
Let $X$ have the law $N(\theta, 1)$. Find a rule that is better than $X + 1$ for the squared loss, and compare the risks.
:::

::: exercise exr:dcsn-risk-set {level=1}
Draw the risk set for the two laws $(\frac12, \frac12, 0)$ and $(0, \frac12, \frac12)$ on three points and the loss $0$ or $1$. Find the value, a minimax rule and a least favorable prior.
:::

::: exercise exr:dcsn-weighted-minimax {level=2}
Show that $X/n$ is minimax in @exr:dcsn-weighted.
:::

::: exercise exr:dcsn-constant-risk {level=2}
Show that an admissible rule with a constant finite risk is minimax.
:::

::: exercise exr:dcsn-uniform-prior {level=2}
Compute the Bayes risks of $X/n$ and of the minimax rule $\delta_n$ for the squared loss and the uniform prior of $p$. Show that $X/n$ has the smaller one exactly for $n \ge 20$. Which rule is best for this prior?
:::

::: exercise exr:dcsn-linex {level=2}
Let $X$ have the law $N(\theta, 1)$, and let the loss be $e^{a - \theta} - (a - \theta) - 1$. Show that $X - \frac12$ is the generalized Bayes rule for Lebesgue measure, with the risk $0.5$. Compute the risk of $X$. Is $X$ admissible?
:::

::: exercise exr:dcsn-affine {level=2}
Let $X$ have the law $N(\theta, 1)$. Show that $aX + b$ is not admissible for the squared loss if $a > 1$ or $a < 0$. For $a < 0$ compare with a constant.
:::

::: exercise exr:dcsn-quantile {level=2}
Let $0 < \alpha < 1$, and let the loss for a real parameter be $\alpha (\theta - a)$ for $\theta \ge a$ and $(1 - \alpha)(a - \theta)$ for $\theta < a$. Show that each $\alpha$-quantile of the posterior law minimizes the posterior loss, if this law has a mean.
:::

::: exercise exr:dcsn-common-mean {level=3}
Let $X$ have the law $N(\theta, \mathbf{1}_d)$ with $d \ge 4$, let $\bar X$ be the mean of the coordinates, and let $Y = X - \bar X \mathbf{1}$. Show that $\bar X \mathbf{1} + \big( 1 - \frac{d - 3}{\lvert Y \rvert^2} \big) Y$ has the risk $d - (d - 3)^2 E_\theta \lvert Y \rvert^{-2} < d$. Hint: rotate $\mathbf{1}$ to an axis.
:::

::: exercise exr:dcsn-exponential {level=3}
Let $X_i = \theta + \varepsilon_i$ with independent $\varepsilon_i$ of the density $e^{-t}$, $t > 0$. Find the Pitman estimator and its risk. Compare with $\bar X - 1$.
:::

::: exercise exr:dcsn-not-closed {level=3}
Find a decision problem with two parameters that has no minimax rule and no admissible rule. Hint: let the set of actions be $(0, 1]$, and let the data tell nothing.
:::

::: exercise exr:dcsn-plane {level=4 source=brown1971a}
Let $X$ have the law $N(\theta, \mathbf{1}_2)$ with $\theta \in \mathbb{R}^2$. Show with @thm:dcsn-blyth that $X$ is admissible for the squared loss.

1. Let $\pi$ have the density $h^2$, where $h \ge 0$ is Lipschitz and $0$ outside a disk, and let $m(x) = \int \varphi(x - \theta) h(\theta)^2 \, d\theta$, with the density $\varphi$ of $N(0, \mathbf{1}_2)$. Show that $r(\pi, X) - r(\pi) = \int \lvert \nabla m \rvert^2/m \, dx \le 4 \int \lvert \nabla h \rvert^2 \, d\theta$.
2. Use $h_j(\theta) = 1$ for $\lvert \theta \rvert \le 1$, $1 - \frac{\ln \lvert \theta \rvert}{\ln j}$ for $1 \le \lvert \theta \rvert \le j$, and $0$ elsewhere.
:::

::: exercise exr:dcsn-three-points {level=2 compute=true}
Let $X$ have the law $N(\theta, 1)$ with $\lvert \theta \rvert \le 1.5$. With the package `examples/P7/risk`, find a prior with the masses $w$ at $0$ and $\frac{1 - w}{2}$ at $\pm 1.5$ whose Bayes rule has equal risks at $0$ and $1.5$. Check on a grid that the risk is nowhere larger. What follows?
:::

::: exercise exr:dcsn-lean {level=2 lean=true}
Prove in Lean that a Bayes rule with constant risk is minimax, for a finite $\Theta$. Here `R t d` is the risk of the rule `d` at `t`, and `p` is the prior. Useful names are `le_ciSup` and `Finset.sum_le_sum`.

```lean
example {Θ D : Type*} [Fintype Θ] [Nonempty Θ] (R : Θ → D → ℝ) (p : Θ → ℝ)
    (hp : ∀ t, 0 ≤ p t) (hsum : ∑ t, p t = 1) (d : D) (c : ℝ) (hc : ∀ t, R t d = c)
    (hd : ∀ e, ∑ t, p t * R t d ≤ ∑ t, p t * R t e) (e : D) :
    ⨆ t, R t d ≤ ⨆ t, R t e := by
  sorry
```
:::

## Talk about it

- **Teach a classmate.** Explain with @fig:dcsn-risk-set why a minimax rule may need a random draw.
- **Discuss.** A hospital has $20$ departments and one error rate for each. Who gains and who can lose if the rates are shrunk to the common mean?
- **Project.** Take the results of the teams of a league after five games. Shrink them as in @ex:dcsn-players, and compare with the end of the season.
