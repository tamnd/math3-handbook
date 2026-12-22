---
title: Exercises
---

::: exercise exr:brp-one-quarter {level=1}
Let $p_0 = \frac14$ and $p_2 = \frac34$. Find the extinction probability $q$, and $\mathbb{P}(Z_n = 0)$ for $n = 1, 2, 3$.
:::

::: exercise exr:brp-moments {level=1}
Let $\sigma^2 < \infty$. Condition on $Z_n$ to show $\operatorname{Var}(Z_{n+1}) = \sigma^2 m^n + m^2 \operatorname{Var}(Z_n)$, and solve this recursion. For Lotka's law ($m = 1.1451$, $\sigma^2 = 2.5445$) compute the mean and the standard deviation of $Z_{10}$. Compare them with $\mathbb{P}(Z_{10} = 0) = 0.8465$.
:::

::: exercise exr:brp-lotka-mean {level=1}
Compute the mean of Lotka's law from the table of @sec:brp-opening. How many brothers has a boy on average, if he is picked at random from all the sons in a generation of many families?
:::

::: exercise exr:brp-gf-criticality {level=2}
Let $p_1 < 1$, and let $K \ge 1$.

1. Show that $f_n(s) \to q$ for each $s \in [0, 1)$.
2. Deduce $\mathbb{P}(1 \le Z_n \le K) \to 0$ from the generating functions.
3. Which part of @thm:brp-criticality does this prove, and which part is missing?
:::

::: exercise exr:brp-lotka-digits {level=2}
Find the extinction probability of Lotka's law to three digits, and prove that they are right. You may use a calculator, but only for finitely many values of $f$.
:::

::: exercise exr:brp-dwass-founders {level=2}
A process starts with $k$ founders. Extend the cycle lemma to integers $x_i \ge -1$ with the sum $-k$, and show that the total progeny $N$ satisfies $\mathbb{P}(N = n) = \frac kn \, \mathbb{P}(S_n = n - k)$ for $n \ge k$.
:::

::: exercise exr:brp-borel-dual {level=2}
Let the offspring be Poisson with the mean $m > 1$, and let $m' = mq$. Show that $m' < 1$, and that $N$ given $N < \infty$ has the Borel law with the parameter $m'$. For $m = 2$, how many members has a line on average if it dies out?
:::

::: exercise exr:brp-vaccination {level=2}
A disease has $R_0 = 2$ in the Reed-Frost model, and the town is large.

1. Find the probability of a large outbreak from one case and from three cases.
2. A fraction $v$ of the town is immune before the first case, chosen at random. For which $v$ is no large outbreak possible? Find this $v$ for a general $R_0 > 1$.
3. For $v = 0.3$, how likely is a large outbreak from one case?
:::

::: exercise exr:brp-two-schools {level=2}
In @ex:brp-two-types all contacts are reduced by a factor $c \in (0, 1)$, so that the mean matrix is $cM$. For which $c$ does the line die out for certain? Suppose that you can only reduce the contacts inside group 1, the entry $0.9$. To which value must it go?
:::

::: exercise exr:brp-infinite-variance {level=3}
Let $m = 1$, $p_1 < 1$ and $\sigma^2 = \infty$. Show that $n \, \mathbb{P}(Z_n > 0) \to 0$, and that $\mathbb{E}[Z_n \mid Z_n > 0] / n \to \infty$.
:::

::: exercise exr:brp-kolmogorov-rate {level=3}
Let $m = 1$, $\sigma^2 > 0$ and $\mathbb{E}[\xi^3] < \infty$. Sharpen @thm:brp-kolmogorov-critical to
$$ \frac{1}{\mathbb{P}(Z_n > 0)} = \frac{\sigma^2}{2} \, n + O(\log n) . $$
:::

::: exercise exr:brp-growth-rate {level=3}
Let $1 < m < \infty$, with no condition on $\mathbb{E}[\xi \log^+ \xi]$. Show that $\frac1n \log Z_n \to \log m$ almost surely on survival. For the lower bound, replace $\xi$ by $\min(\xi, K)$, and use that $Z_j \to \infty$ on survival.
:::

::: exercise exr:brp-general-epidemic {level=3}
In a different epidemic each person is infective for a random time $L$ with the exponential law of mean 1. Given $L$, the number of people that this person infects at the start is Poisson with the mean $R_0 L$. Find the offspring distribution, and the probability that the branching process survives. Compare it with the Reed-Frost model for $R_0 = 2$. Why does the same $R_0$ give a different risk?
:::

::: exercise exr:brp-progeny-gf {level=3}
Let $G(s) = \sum_{n \ge 1} \mathbb{P}(N = n) s^n$ for $0 \le s \le 1$.

1. Show that $G(s) = s f(G(s))$, and that $G(s)$ is the smallest root $x \in [0, 1]$ of $x = s f(x)$.
2. Let $m < 1$ and $\sigma^2 < \infty$. Show that $\operatorname{Var}(N) = \frac{\sigma^2}{(1 - m)^3}$.
:::

::: exercise exr:brp-watson {level=4 source=watson1875}
Watson reduced Galton's question to the equation $f(s) = s$, and he took the root 1 [@watson1875]. This exercise measures how much one can lose in this way when the mean is only a little above 1.

1. Let $m > 1$ and $\sigma^2 < \infty$. Show that $1 - q \ge \frac{2(m - 1)}{\mathbb{E}[\xi(\xi - 1)]}$.
2. Let the offspring be Poisson with the mean $1 + \varepsilon$. Show that $\frac{1 - q}{\varepsilon} \to 2$ as $\varepsilon \downarrow 0$.
3. Compare the bound of part 1 with the true $1 - q$ for Lotka's law.
:::

::: exercise exr:brp-dying-lines {level=4 source=kendall1966}
Kendall wrote a history of the subject since 1873 [@kendall1966]. Galton's question was about names that disappear. So look only at the lines that die out. Let $m > 1$, $p_0 > 0$, and let $q$ be the extinction probability.

1. Show that a line, given that it dies out, is a branching process with the offspring generating function $\hat f(s) = f(qs)/q$.
2. Show that this process is subcritical, and find its mean for Lotka's law.
3. How would the families in the records look if somebody studies only extinct names?
:::

::: exercise exr:brp-compute {level=2 compute=true}
Compute the extinction probability of Lotka's law by the iteration of @alg:brp-extinction. Then simulate $10^5$ lines with @alg:brp-simulate, and find the fraction that is extinct after 50 generations. Which number should this fraction be close to, and how close? Is the limit on the size of a generation harmless?
:::

::: exercise exr:brp-lean-chord {level=2 lean=true}
The generating function $f$ is convex on $[0, 1]$, so $f(s) \le p_0 + (1 - p_0) s$. Prove in Lean, with `ConvexOn`, that a convex function on $[0, 1]$ lies below its chord:

```lean
import Mathlib

theorem below_chord (f : ℝ → ℝ) (hf : ConvexOn ℝ (Set.Icc 0 1) f)
    {s : ℝ} (hs : s ∈ Set.Icc (0 : ℝ) 1) :
    f s ≤ (1 - s) * f 0 + s * f 1 := by
  sorry
```
:::
