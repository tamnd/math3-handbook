---
title: Exercises
---

::: exercise exr:sirm-r0-time {level=1}
An infection has the rate of infection $\beta = 0.4$ per day, and an infected person stays infectious for $5$ days on average. Find $\gamma$ and $R_0$. A treatment halves the infectious time. Which $\beta$ gives the same $R_0$ as before?
:::

::: exercise exr:sirm-iterate {level=1}
Let $R_0 = 1.2$, and let $z_0 = 1$ and $z_{k + 1} = 1 - e^{-R_0 z_k}$.

1. Show that the sequence decreases and tends to the positive root $z$ of @eq:sirm-final-size.
2. Compute $z_1$, $z_2$, $z_3$ and enough terms to find $z$ to three digits.
3. Explain the slow convergence with the derivative of $u \mapsto 1 - e^{-R_0 u}$ at $z$.
:::

::: exercise exr:sirm-efficacy {level=1}
A vaccine protects four of five vaccinated people fully and does nothing for the fifth. Find the coverage that stops the growth for $R_0 = 2.5$. For which $R_0$ does no coverage suffice?
:::

::: exercise exr:sirm-two-groups-ngm {level=1}
Two groups have the rates $\beta_{11} = 0.4$, $\beta_{12} = \beta_{21} = 0.1$ and $\beta_{22} = 0.2$ per day in @eq:sirm-groups, and $\gamma_1 = \gamma_2 = 0.2$ per day, and the groups have equal sizes. Find $K$, say what $K_{12}$ counts, and find $R_0 = \rho(K)$.
:::

::: exercise exr:sirm-large-r0 {level=2}
Let $z(R_0)$ be the positive root of @eq:sirm-final-size, and $s_\infty = 1 - z$. Show that $s_\infty e^{R_0} \to 1$ as $R_0 \to \infty$. Hint: $s_\infty e^{R_0} = e^{R_0 s_\infty}$, and $R_0 s_\infty < 1$ gives $z > 1/2$ for $R_0 \ge 2$.
:::

::: exercise exr:sirm-near-one {level=2}
Let $R_0 = 1 + \varepsilon$ with $\varepsilon > 0$, and let $z$ be the positive root of @eq:sirm-final-size. Show that $z / (2\varepsilon) \to 1$ as $\varepsilon \to 0$. Hint: first show $z \to 0$, then use $1 - u + u^2/2 - u^3/6 \le e^{-u} \le 1 - u + u^2/2$ for $u \ge 0$.
:::

::: exercise exr:sirm-seir {level=2}
In the SEIR model, infected people first pass a latent stage $e$ in which they do not infect:
$$ s' = -\beta s i , \qquad e' = \beta s i - \kappa e , \qquad i' = \kappa e - \gamma i . $$
Let a solution with $s, e, i > 0$ exist for all $t \ge 0$, with $s \to s_\infty > 0$ and $e, i \to 0$. Show that $\ln(s_0/s_\infty) = R_0 (s_0 + e_0 + i_0 - s_\infty)$ with $R_0 = \beta/\gamma$. So the latent stage does not change the final size.
:::

::: exercise exr:sirm-latent {level=2}
In the SEIR model of @exr:sirm-seir, a person is latent for an exponential time with the rate $\kappa$ and then infectious for an exponential time with the rate $\gamma$.

1. Show that $A(\tau) = \beta \int_0^\tau \kappa e^{-\kappa u} e^{-\gamma(\tau - u)} \, du$, and that @eq:sirm-wallinga gives $R_0 = (1 + r/\kappa)(1 + r/\gamma)$.
2. Check that $r$ is then the positive eigenvalue of the linear system for $(e, i)$ at $s = 1$.
3. Find $R_0$ for $r = 0.1$ per day, $1/\kappa = 3$ days and $1/\gamma = 4$ days, and compare it with the SIR model with $1/\gamma = 7$ days.
:::

::: exercise exr:sirm-mosquito {level=2}
Take the model of Ross in @ex:sirm-ross.

1. Compute $V_2^{-1}$ and $K_2 = F_2 V_2^{-1}$, and check that $V_2^{-1} \ge 0$.
2. Show that $\rho(K_2) = \rho(K)^2$ for every $n/N$.
3. For $n/N = 1$, which fraction of the mosquitoes must go to stop the growth?
:::

::: exercise exr:sirm-lockdown {level=2 compute=true}
Take the town of @sec:sirm-opening, with $R_0 = 2$, $\gamma = 1/7$ per day and $i_0 = 10^{-4}$. A measure halves $\beta$ for $30$ days, from the day $t_1$ on.

1. Compute the final size for $t_1 = 0$, for $t_1 = 40$ and without the measure.
2. Find the start $t_1$ that gives the smallest final size, to one day. Compare it with the day of the peak.
3. Do the same for a measure that sets $\beta = 0$ for $30$ days. Explain the results with the overshoot of @sec:sirm-final-size.
:::

::: exercise exr:sirm-sis {level=2}
In the SIS model, infected people become susceptible again: $i' = \beta i (1 - i) - \gamma i$ with $R_0 = \beta/\gamma$. Solve it, and show that every solution with $i(0) \in (0, 1]$ tends to $1 - 1/R_0$ if $R_0 > 1$, and to $0$ if $R_0 \le 1$.
:::

::: exercise exr:sirm-ngm-general {level=3}
Let $F \ge 0$, let $V$ have entries $\le 0$ off the diagonal, and let $V^{-1} \ge 0$. Do not assume irreducibility. Let $K = F V^{-1}$ and $A = F - V$.

1. Show that each matrix $P \ge 0$ has an eigenvector $x \ge 0$, $x \ne 0$, with $P x = \rho(P) x$. Hint: apply @thm:man-perron-frobenius to $P + \varepsilon E$, where $E$ has all entries $1$, and let $\varepsilon \to 0$. The eigenvalues depend continuously on the entries.
2. Let $B$ have entries $\ge 0$ off the diagonal and $s(B) < 0$. Show that $-B^{-1} = \int_0^\infty e^{tB} \, dt \ge 0$.
3. Show that $\rho(K) < 1$ implies $s(A) < 0$. Hint: $(V - F)^{-1} = (I - V^{-1} F)^{-1} V^{-1} \ge 0$; use part 1 for $A + cI$.
4. Show that $s(A) < 0$ implies $\rho(K) < 1$. Hint: take $x$ from part 1 for $K$ and put $u = V^{-1} x$.
5. Show that $\rho(K) > 1$ implies $s(A) > 0$. Hint: replace $V$ by $V + \delta I$.

So parts 2 and 3 of @thm:sirm-next-generation hold without irreducibility. Van den Driessche and Watmough prove this with M-matrices [@vandendriessche2002, Theorem 2].
:::

::: exercise exr:sirm-activity {level=3}
Let a population have $n$ groups with the fractions $\pi_i > 0$ and the activities $a_i > 0$, with $\sum_i \pi_i a_i = 1$. Let $X$ be the activity of a person chosen at random. A person of group $i$ has contacts at the rate $c a_i$, and each contact is with a person of group $j$ with the probability $\pi_j a_j$. A contact of a susceptible and an infected person transmits with the probability $q$. Infected people recover at the rate $\gamma$, and $\beta = c q$.

1. Show that the fractions solve @eq:sirm-groups with $\beta_{ij} = \beta a_i a_j \pi_j$, and that $R_0 = \rho(K) = (\beta/\gamma) \, \mathbb{E} X^2$.
2. Show that the final sizes are $z_i = 1 - e^{-a_i \theta}$, where $\theta > 0$ solves the single equation $\theta = (\beta/\gamma) \sum_j \pi_j a_j z_j$.
3. Two groups of equal size have the activities $1/2$ and $3/2$. Find $R_0$ in terms of $\beta/\gamma$.
:::

::: exercise exr:sirm-two-group-bounds {level=3}
Let $K \ge 0$ be irreducible, let $r_{\min}$ and $r_{\max}$ be its smallest and largest row sums, and let $z(R)$ be the largest root of $1 - z = e^{-R z}$ in $[0, 1)$. Use @thm:sirm-final-groups to show that $z(r_{\min}) \le z_i^* \le z(r_{\max})$ for each $i$ if $\rho(K) > 1$. Check this for @ex:sirm-two-groups.
:::

::: exercise exr:sirm-measles-period {level=3}
In the endemic model @eq:sirm-endemic with $R_0 > 1$, let $D = 1/(\gamma + \mu)$ be the mean infectious time and $L = 1/(\mu(R_0 - 1))$.

1. Show that a susceptible person at the endemic equilibrium is infected at the rate $1/L$. So $L$ is the mean age at infection if nobody dies before it.
2. Show that $T_0 = 2\pi\sqrt{L D}$ in @prop:sirm-period.
3. Use the numbers of @ex:sirm-measles to find $L$ in years and $T_0$.
:::

::: exercise exr:sirm-bbt {level=4}
This exercise follows the definition of the disease-induced herd immunity level $h_D$ by Britton, Ball and Trapman, with two groups in place of their three [@brittonballtrapman2020]. Take the groups of part 3 of @exr:sirm-activity, with $R_0 = 2.5$. Measures multiply $K$ by $\alpha \in (0, 1)$ during the first epidemic, and they end with it.

1. Show that after a first epidemic with the final sizes $z_i$, the next-generation matrix of the rest is $K_{ij}(1 - z_i)$, and that it has the spectral radius $(\beta/\gamma) \sum_i \pi_i a_i^2 (1 - z_i)$.
2. Show that $h_D = 1 - \frac12 (y + y^3)$, where $y = e^{-\theta/2}$ is the root in $(0, 1)$ of $y + 9 y^3 = 4$.
3. Find $y$, $h_D$ and $\alpha$, and compare $h_D$ with $1 - 1/R_0$ and with the row of activity levels in the table of @sec:sirm-heterogeneity.
:::

::: exercise exr:sirm-lean {level=2 lean=true}
Prove in Lean, with Mathlib, that for $R > 1$ the equation $1 - z = e^{-R z}$ has at most one solution $z > 0$. Use `strictConvexOn_exp`.
:::

## Talk about it

- The final size depends on $R_0$ only, but $R_0$ from the growth rate depends on the law of the generation interval. Which of the two numbers would you trust more in the first weeks of a new epidemic, and why?
- @pit:sirm-split shows two values of $R_0$ for one malaria model. Which one should a report give, and what should it say with it?
- Gomes and others found herd immunity thresholds far below $1 - 1/R_0$. What would a model need to show before such a number could guide a decision?
