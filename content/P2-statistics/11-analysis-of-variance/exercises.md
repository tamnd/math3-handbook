---
title: Exercises
---

::: exercise exr:anova-table-from-summaries {level=1}
Three classes take the same test. The sizes are 8, 10 and 12, the means are 62, 70 and 66, and the sample variances are 50, 40 and 45. Fill the ANOVA table and find the $F$ statistic.
:::

::: exercise exr:anova-f-point {level=1}
Use the tables (@sec:p2-tables) to find $F_{3,16,0.05}$ and $F_{2,27,0.01}$. Does the $F$ of @exr:anova-table-from-summaries reject at the level 0.05?
:::

::: exercise exr:anova-two-way-df {level=1}
A $4 \times 3$ design has $n = 3$ units in each cell. Give the degrees of freedom of $A$, $B$, $AB$, error and total, and check that they add up.
:::

::: exercise exr:anova-decomposition-hand {level=2}
Two groups have the data $1, 3$ and $4, 6, 8$. Compute $\operatorname{SST}$, $\operatorname{SSB}$ and $\operatorname{SSW}$ from their definitions, and check @thm:anova-decomposition.
:::

::: exercise exr:anova-f-equals-t2 {level=2}
For the data of @exr:anova-decomposition-hand, compute the pooled two-sample $t$ statistic and the $F$ statistic, and check that $F = t^2$.
:::

::: exercise exr:anova-ems {level=2}
Four groups of $n = 6$ have the effects $\alpha = (-2, 0, 0, 2)$ and $\sigma = 3$. Find $\mathbb{E}[\operatorname{MSB}]$, $\mathbb{E}[\operatorname{MSW}]$ and their ratio.
:::

::: exercise exr:anova-contrast-interval {level=2}
For Lan's data, give a 95 percent interval for the contrast $\mu_D - \frac13(\mu_A + \mu_B + \mu_C)$ by @prop:anova-contrast-interval, and then by Scheffé's method.
:::

::: exercise exr:anova-paired-block {level=2}
Five students take a test before and after a course, with the scores $(12, 15)$, $(10, 14)$, $(14, 15)$, $(9, 13)$ and $(11, 12)$. Compute the paired $t$ statistic, then the block table, and check @prop:anova-paired-as-block.
:::

::: exercise exr:anova-unbalanced {level=2}
A $2 \times 2$ design has the cell data $(2, 2, 2)$, $(4)$ in row 1 and $(4)$, $(6, 6, 6)$ in row 2. Show that $\operatorname{SSA} + \operatorname{SSB} + \operatorname{SSAB} + \operatorname{SSE}$, with the formulas of @sec:anova-two-way, is not $\operatorname{SST}$.
:::

::: exercise exr:anova-f-null-direct {level=3}
Prove @thm:anova-f-null without projections. Show that the vector $\big(\frac{\sqrt{n_i}(\overline{Y}_{i\cdot} - \mu)}{\sigma}\big)_i$ is $\mathcal{N}(\mathbf{0}, I_k)$ under $H_0$, that $\frac{\operatorname{SSB}}{\sigma^2}$ is its squared distance to a line, and use @thm:sdist-normal-sample in each group for $\operatorname{SSW}$.
:::

::: exercise exr:anova-scheffe-f {level=3}
From the proof of @thm:anova-scheffe, show that the $F$ test at the level $\alpha$ rejects $H_0$ exactly when some contrast has a Scheffé interval that does not contain 0. Which contrast is it?
:::

::: exercise exr:anova-two-way-proof {level=3}
Complete the proof of @thm:anova-two-way-decomposition. Check all six orthogonality relations of the four parts, and find the dimension of each of the four subspaces.
:::

::: exercise exr:anova-contrast-f {level=3}
Let $c^{(1)}, \ldots, c^{(k-1)}$ be pairwise orthogonal contrasts. Show that under $H_0$ the $\frac{\operatorname{SS}_l}{\sigma^2}$ are independent $\chi^2(1)$, and that $\frac{\operatorname{SS}_l}{\operatorname{MSW}} \sim F(1, N - k)$. Give such a set for $k = 3$ groups of equal size.
:::

::: exercise exr:anova-fisher-z {level=4 source=fisher1925}
Fisher's book of 1925 tabled the statistic $z = \frac12\log F$ in place of $F$. Show that the upper $\alpha$ point of $z$ is $\frac12\log F_{m,n,\alpha}$. Compute $z$ for Lan's data and the point of $z$ for $(3, 16)$ and $\alpha = 0.05$. Why might Fisher have preferred $z$ for a printed table?
:::

::: exercise exr:anova-scheffe-tukey {level=4 source=scheffe1953}
Scheffé compared his method with Tukey's for the differences of pairs. For $k = 2$ show that both give the interval of the two-sample $t$. For $k = 4$, $\nu = 16$ and $\alpha = 0.05$, compare the half widths $\frac{q}{\sqrt2}$ and $\sqrt{3F}$ for a difference of two means, with $q_{4,16,0.05} = 4.046$.
:::

::: exercise exr:anova-tukey-gaps {level=4 source=tukey1949}
In 1949 Tukey split ordered means into groups by the gaps between neighbours. Order Lan's means and find the gaps. Is any gap larger than the Tukey half width $3.13$ of @ex:anova-lan-pairs? Which pairs differ by more than $3.13$, and which sets of fertilizers show no difference inside them?
:::

::: exercise exr:anova-compute {level=2 compute=true}
With `PowerSim` of `examples/P2/anova`, estimate the power of the 5 percent $F$ test for $k = 4$ groups, the effect size $f = 0.25$ and $n = 10, 20, 30, 50$ per group, with 4000 runs each. Find the smallest $n$ in this list with power at least 0.8, and compare with @fig:anova-power.
:::

## Talk about it

- A paper reports twenty $t$ tests between pairs of diets and finds one with $p = 0.03$. What would you ask the authors?
- The test of the interaction in @ex:anova-minh has $p = 0.098$. Is it right to drop the interaction and test the main effects in the additive model?
- Lan could not randomize: the old fertilizer must go on the plots near the road. What can the analysis of variance still say?
