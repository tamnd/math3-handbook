---
title: Exercises
---

::: exercise exr:mltp-by-hand {level=1}
Six p-values are $0.002$, $0.011$, $0.012$, $0.021$, $0.030$ and $0.6$. How many hypotheses do the rules of Bonferroni, Holm, Hochberg, Benjamini-Hochberg and Benjamini-Yekutieli reject with the level $0.05$?
:::

::: exercise exr:mltp-many-true {level=1}
All hypotheses are true, the tests are independent, and each has an error of the chance $\alpha'$.

1. Let $\alpha' = 0.05$. From how many tests on is the chance of a false result above $0.9$?
2. For $100$ tests, which $\alpha'$ makes this chance exactly $0.05$? Compare with Bonferroni's.
:::

::: exercise exr:mltp-all-true {level=1}
Show that the false discovery rate and the family-wise error rate of a rule are equal if all hypotheses are true.
:::

::: exercise exr:mltp-coin {level=1}
A rule does not look at the data. It rejects all $m$ hypotheses with the chance $q$, and otherwise nothing. Compute its false discovery rate and its family-wise error rate. What does this say about the two rates?
:::

::: exercise exr:mltp-closure-simes {level=2}
Let $p_1 \le p_2 \le p_3$, and let $\phi_I$ be the test of Simes for the p-values in $I$. Which hypotheses does the closure reject? Compare with Hochberg's procedure.
:::

::: exercise exr:mltp-opposite {level=2}
Two hypotheses are true, $p_1$ is uniform and $p_2 = 1 - p_1$. Compute the false discovery rate of @alg:mltp-bh for every $q \in (0, 1]$. Compare its largest excess with @prop:mltp-simes-worst.
:::

::: exercise exr:mltp-two-tests {level=2}
Let $Z \sim N(0, 1)$, $T_1 = Z$ and $T_2 = Z + \mu$ with $\mu \ge 0$, and $p_i = 1 - \Phi(T_i)$. The hypotheses say that the means are at most $0$. Find the law of the false discovery proportion of @alg:mltp-bh for $\mu = 0$ and for $\mu > 0$.
:::

::: exercise exr:mltp-storey-bias {level=2}
Let the true p-values be valid. Show that $E \hat\pi > \frac{m_0}{m}$ in @eq:mltp-share. How large is the difference if the true ones are uniform and $P(p_i > \lambda) = \varepsilon$ for all others?
:::

::: exercise exr:mltp-largest {level=2}
Let $T_1, \ldots, T_{20}$ be independent, $T_i \sim N(\theta_i, 1)$. A report gives an interval only for the parameter with the largest estimate. Let all $\theta_i = 0$. With which chance does the interval $T_i \pm 1.96$ contain the parameter? Which interval does @thm:mltp-fcr give for $q = 0.05$, and what is its chance?
:::

::: exercise exr:mltp-window {level=2}
Of $10{,}000$ statistics, $48$ lie in the interval $[2.9, 3.1]$. A true hypothesis gives $N(0, 1)$. Estimate the local rate at $3$ without a model for the effects. Why is the estimate cautious? Compare it with the model of @ex:mltp-two-groups.
:::

::: exercise exr:mltp-normal-simes {level=3}
Let $X \sim N(\mu, \Sigma)$ in $\mathbb{R}^m$ with $\Sigma_{ii} = 1$ and all $\Sigma_{ij} \ge 0$, let $H_i$ say $\mu_i \le 0$, and $p_i = 1 - \Phi(X_i)$. Show that Hochberg's procedure controls the family-wise error rate. Show also that this can fail for $m = 2$ and a negative $\Sigma_{12}$.
:::

::: exercise exr:mltp-best-cut {level=3}
In the two-groups model let $f_0$ and $f_1$ be the densities of $N(0, 1)$ and $N(\mu, 1)$ with $\mu > 0$, let $p_i = 1 - \Phi(T_i)$, and let $0 < q < 1$.

1. Show that the cut $\frac{q}{m} \max(R, 1)$ of @alg:mltp-bh converges almost surely to a number $t^* \in (0, 1)$ as $m \to \infty$.
2. Show that the rule "reject if $p_i \le t^*$" has the marginal rate $\pi_0 q$, and that it finds the most effects among all rules with $E V \le \pi_0 q \, E R$.
:::

::: exercise exr:mltp-dense {level=3}
Let $X_1, \ldots, X_m$ be independent, $X_i \sim N(a_m, 1)$, with $a_m = 0$ under $H_0$ and $a_m = \sqrt c \, m^{-1/4}$ under $H_1$, $c > 0$. Let $0 < \alpha < 1$ and $m \to \infty$.

1. Show that the power of the test on the maximum goes to $\alpha$.
2. Show that the test that rejects for $\sum X_i^2 > m + z_\alpha \sqrt{2m}$ has a size that goes to $\alpha$ and a power that goes to $\Phi \big( \frac{c}{\sqrt 2} - z_\alpha \big)$.
:::

::: exercise exr:mltp-criticism {level=4 source=donohojin2004}
In the setting of @thm:mltp-boundary let $r > \rho(\beta)$ and $p_i = 1 - \Phi(X_i)$. Consider the test that rejects $H_0$ if $\mathrm{HC}^* > \ln m$. Show that both chances of an error go to $0$. Hint: under $H_0$ the process $\frac{N(t) - m t}{1 - t}$ is a martingale, where $N(t)$ is the number of p-values up to $t$. Under $H_1$ study one cut $\sqrt{2 s \ln m}$ with $s = \min(4r, 1)$.
:::

::: exercise exr:mltp-factor {level=2 compute=true}
Let $Z, \varepsilon_1, \ldots, \varepsilon_m$ be independent and $N(0, 1)$, and let $T_i = \mu_i + b_i Z + \sqrt{1 - b_i^2} \, \varepsilon_i$ with a two-sided test of $\mu_i = 0$. For $96$ percent of the tests $(\mu_i, b_i) = (0, 0.3)$, for $1$ percent $(2.4, -0.3)$, and for $3$ percent $(4.4, -0.72)$. This is the example of [@dobriban2026]. With `examples/P7/manytests` compute the false discovery rate of @alg:mltp-bh for $q = 0.01$, in the limit $m \to \infty$ and by simulation for $m = 1000$. Give the standard error. Is the excess visible?
:::

::: exercise exr:mltp-lean {level=2 lean=true}
Prove @thm:mltp-closed in Lean for a finite family. The set `φ I` is the event that the test of `I` rejects. Useful names are `Finset.eq_empty_or_nonempty` and `MeasureTheory.measure_mono`.

```lean
example {Ω ι : Type*} [MeasurableSpace Ω] (P : MeasureTheory.Measure Ω)
    (α : ENNReal) (I₀ : Finset ι) (φ : Finset ι → Set Ω)
    (h : I₀.Nonempty → P (φ I₀) ≤ α) :
    P {ω | ∃ i ∈ I₀, ∀ I : Finset ι, i ∈ I → ω ∈ φ I} ≤ α := by
  sorry
```
:::

## Talk about it

- **Teach a classmate.** Explain with @fig:mltp-process why the rule of Benjamini and Hochberg starts at the largest p-value.
- **Discuss.** A journal accepts only papers with p-values below $0.05$. What is the family of tests here?
- **Project.** Find a paper with a table of at least ten p-values. Apply three rules of this chapter to it. Which results remain?
