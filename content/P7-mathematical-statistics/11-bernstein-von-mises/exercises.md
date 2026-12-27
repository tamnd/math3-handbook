---
title: Exercises
---

::: exercise exr:brvm-poisson {level=1}
Ten Poisson counts with the mean $\theta$ have the sum $30$. The prior density is $\theta e^{-\theta}$ on $(0, \infty)$. Find the posterior law, its mean and its standard deviation. Which normal law does @eq:brvm-main give?
:::

::: exercise exr:brvm-three-of-twenty {level=1}
A coin shows $3$ heads in $20$ tosses, and the prior is uniform. The interval between the posterior quantiles $0.025$ and $0.975$ is $(0.054, 0.363)$. Compute the interval of the normal law in @eq:brvm-main. Which of the two would you report, and why?
:::

::: exercise exr:brvm-shrink {level=1}
Let $P_\theta = N(\theta, 1)$ with the prior $N(0, 1)$, $n = 4$ and $\bar X = 1$. Find the posterior law and the normal law of the theorem with $T_n = \bar X$. For which $n$ do the two centers differ by less than $\frac1{10}$ of the posterior standard deviation, if $\bar X = 1$?
:::

::: exercise exr:brvm-stirling {level=1}
Write $n! = \int_0^\infty x^n e^{-x} \, dx$ with $x = nu$, and use Laplace's method at $u = 1$. Prove $n! = \sqrt{2 \pi n} \, (n/e)^n \, (1 + o(1))$.
:::

::: exercise exr:brvm-two-normals {level=2}
Let $\Sigma$ be positive definite. Show that $d_{TV} \big( N(a, \Sigma), N(b, \Sigma) \big) = 2 \Phi \big( \frac12 \lvert \Sigma^{-1/2} (a - b) \rvert \big) - 1$. How large is the distance if the center is wrong by a tenth of a standard deviation? What does this say about the condition on $T_n$ in part 2 of @thm:brvm-main?
:::

::: exercise exr:brvm-no-mean {level=2}
A coin has the chance $g(\theta) = \frac12 + \frac{\theta}{4 (1 + \lvert \theta \rvert)}$ of heads, $\theta \in \mathbb{R}$, and the prior is the Cauchy law.

1. Show that the posterior mean does not exist for any $n$ and any data.
2. Show that the conditions of @thm:brvm-main hold at each $\theta_0$. Which estimator has the normal limit law?
3. Show that for $P_\theta = N(\theta, 1)$ and the same prior the posterior mean exists for all $n \ge 1$.
:::

::: exercise exr:brvm-point {level=2}
Let $P_\theta = N(\theta, 1)$, and let $Z = \sqrt n \, \bar X$. Compare $M_0 \colon \theta = 0$ with $M_1 \colon \theta \sim N(0, 1)$.

1. Show that $B_{01} = \sqrt{1 + n} \, \exp \big( {-\frac{n Z^2}{2 (n + 1)}} \big)$. For $Z = 1.96$, prior chances $\frac12$ and $n = 10$, $1000$ and $10^6$, find the posterior chance of $M_0$.
2. Let the truth be $\theta = h/\sqrt n$. Show that $B_{01} \to \infty$ in probability for each $h$. What can the test do that the Bayes factor cannot?
:::

::: exercise exr:brvm-price-one {level=2}
Take the model with the largest $\hat\ell_j - c_n k_j$. Let $M_1$ be $N(\theta, 1)$ with $\theta \in \mathbb{R}$, and let $M_0$ be the law with $\theta = 0$. Show that for $c_n = 1$ the rule takes $M_1$ with the chance $0.157$ under $M_0$, for each $n$. For which sequences $c_n$ is the chance of the right model going to $1$ under every law of $M_1$?
:::

::: exercise exr:brvm-finite {level=2}
Let $\Theta = \{ \theta_0, \ldots, \theta_m \}$ with $m + 1$ different laws, and let each point have a positive prior chance $\pi_j$. Show without tests that $\frac1n \ln \Pi_n \{ \theta_j \} \to -D(P_{\theta_0} \Vert P_{\theta_j})$ for $j \ge 1$ with the chance $1$ under $P_{\theta_0}$, if this number is finite. What holds if it is infinite?
:::

::: exercise exr:brvm-jeffreys {level=2}
Let the prior density be $\frac1C \sqrt{\det I(\theta)}$ with a finite constant $C$, and let $I(\theta)$ be continuous and invertible.

1. Which formula does @eq:brvm-laplace give for the evidence? What is special in it?
2. Find it for $36$ heads in $100$ tosses, and compare $\ln B_{10}$ against a fair coin with the exact value $1.4419$.
3. Does this prior change the limit law of @thm:brvm-main?
:::

::: exercise exr:brvm-start {level=3}
Let $P_\theta$ have the density $e^{-(x - \theta)}$ for $x > \theta$, $\theta \in \mathbb{R}$, and let $m_n = \min(X_1, \ldots, X_n)$. The prior is as in @prop:brvm-uniform.

1. Show that the law of $n (m_n - \theta)$ under $\Pi_n$ goes to the exponential law with the mean $1$ in total variation, with the chance $1$.
2. Find intervals $[m_n - c/n, m_n]$ with the exact coverage $1 - \alpha$, and the limit of their posterior mass.
3. For the prior density $1$ on $\mathbb{R}$ compare the mean squared errors of $m_n$, of the posterior mean and of the posterior median.
:::

::: exercise exr:brvm-boundary {level=3}
Let $P_\theta = N(\theta, 1)$, $\Theta = [0, \infty)$ and $\theta_0 = 0$. Let the prior have near $0$ a density that is continuous and positive on $[0, \varrho]$. Put $Z = \sqrt n \, \bar X$, and let $Q_z$ be the law $N(z, 1)$ restricted to $[0, \infty)$ and normalized.

1. Show that under $P_{\theta_0}$ the distance of the law of $\sqrt n \, \theta$ under $\Pi_n$ and $Q_Z$ goes to $0$ in probability.
2. Show that an interval between two posterior quantiles with levels in $(0, 1)$ never contains $\theta_0$.
3. Take the prior density $1$ on $[0, \infty)$. Show that the interval of highest posterior density with the mass $1 - \alpha$ contains $\theta_0$ with the chance $\frac{1}{1 + \alpha}$, for each $n$.
:::

::: exercise exr:brvm-regression {level=3}
The model is $Y = \theta x + e$ with $e \sim N(0, 1)$, and the prior density is $1$ on $\mathbb{R}$. In truth $Y = \theta_0 x + \sigma(x) e$. Here $x = 1$ has the chance $0.9$ and $\sigma(1) = 1$, and $x = 3$ has the chance $0.1$ and $\sigma(3) = 2$. Find the posterior law from $n$ independent pairs, and the limit coverage of its interval with the mass $0.95$ and equal tails. Which power $\eta$ of the likelihood repairs it?
:::

::: exercise exr:brvm-sequence {level=4 source=freedman1999}
Let $X_i = \theta_i + n^{-1/2} e_i$, $i \ge 1$, with independent $e_i \sim N(0, 1)$. The prior makes the $\theta_i$ independent with the laws $N(0, i^{-2a - 1})$, and the truth is $\theta_{0, i} = i^{-b - 1/2}$ with $0 < b < a$. Let $\hat\theta$ be the posterior mean, and let $r_n$ be the radius for which the ball $\{ \sum_i (\theta_i - \hat\theta_i)^2 \le r_n^2 \}$ has the posterior mass $0.95$.

1. Find the posterior law, and show that $r_n^2 \le C n^{-2a/(2a + 1)}$ for a constant $C$.
2. Show that the squared bias $\sum_i (E \hat\theta_i - \theta_{0, i})^2$ is at least $c \, n^{-2b/(2a + 1)}$ with $c > 0$.
3. Conclude that the ball contains the truth with a chance that goes to $0$.
:::

::: exercise exr:brvm-rare {level=2 compute=true}
A proportion $\theta$ is near $0$, and $n = 50$. Compute the exact coverage of the interval between the posterior quantiles $0.025$ and $0.975$ for the priors $\operatorname{Beta}(1, 1)$, $\operatorname{Beta}(\frac12, \frac12)$ and $\operatorname{Beta}(1, 19)$, and of the interval of Bob in Section 11.1, for $\theta = 0.005, 0.01, 0.02, 0.03, 0.05$. Why does the coverage jump as a function of $\theta$?
:::

::: exercise exr:brvm-lean {level=2 lean=true}
Prove in Lean the inequality @eq:brvm-weights for a finite set $\Theta$, with sums in place of integrals. Useful names are `Finset.sum_div`, `Finset.abs_sum_le_sum_abs` and `abs_add_le`.

```lean
example {Θ : Type*} [Fintype Θ] (w v : Θ → ℝ) (hw : ∀ t, 0 ≤ w t)
    (hW : 0 < ∑ t, w t) (hV : 0 < ∑ t, v t) :
    (∑ t, |w t / (∑ s, w s) - v t / (∑ s, v s)|) / 2 ≤
      (∑ t, |w t - v t|) / ∑ s, v s := by
  sorry
```
:::

## Talk about it

- **Teach a classmate.** Explain with @fig:brvm-one-likelihood why the prior is lost for large $n$ and not for small $n$.
- **Discuss.** Ann and Bob report nearly the same interval. Do they say the same thing?
- **Project.** Take a proportion from your own life, and write down your prior before you count. How many data did you need until two different priors gave nearly the same interval?
