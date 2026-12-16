---
title: Solutions
---

## Check yourself

::: answer chk:anova-one-way
1. $N = 20$, and the model has the four parameters $\mu_1$, $\mu_2$, $\mu_3$ and $\sigma^2$.
2. $\hat\mu = \frac{40 + 72 + 150}{20} = 13.1$ and $\hat\alpha = (-3.1, -1.1, 1.9)$. Check: $4(-3.1) + 6(-1.1) + 10(1.9) = 0$.
3. Without it, $\mu + c$ and $\alpha_i - c$ give the same group means for every $c$, so the parameters are not determined by the law of the data.
:::

::: answer chk:anova-sums-of-squares
1. The grand mean is 7, $\operatorname{SSB} = 4(4 + 0 + 4) = 32$ and $\operatorname{SSW} = 3(2 + 3 + 1) = 18$. Then $F = \frac{32/2}{18/9} = 8$.
2. Between 3, within 26, total 29.
3. Under the alternative, $\operatorname{MSB}$ tends to be larger than $\sigma^2$, so large $F$ is the evidence against $H_0$. A small $F$ agrees with $H_0$.
:::

::: answer chk:anova-expected
1. $\mathbb{E}[\operatorname{MSW}] = 9$ and $\mathbb{E}[\operatorname{MSB}] = 9 + \frac{6 \cdot 8}{2} = 33$.
2. $f = \frac{\sqrt{8/3}}{3} = 0.54$.
3. The theorem on expected mean squares needs only uncorrelated errors with mean 0 and variance $\sigma^2$. The null law of $F$ needs normal errors.
:::

::: answer chk:anova-contrasts
1. Yes, since $1 + 1 - 2 = 0$. Yes, since $1 \cdot 1 + 1 \cdot (-1) + (-2) \cdot 0 = 0$.
2. $s\sqrt{\frac14 + \frac14} = \sqrt{2 \cdot \frac12} = 1$.
3. Scheffé's $3.117$ is larger than Bonferroni's $3.008$ for six pairs.
:::

::: answer chk:anova-two-way
1. $A$: 2, $B$: 3, $AB$: 6, error: $12(2 - 1) = 12$, total: 23.
2. The grand mean is 6.5, the row means are 6 and 7, and the column means are 5.5 and 7.5. So $\gamma_{11} = 5 - 6 - 5.5 + 6.5 = 0$: no interaction.
3. With $n = 1$ the error has $ab(n - 1) = 0$ degrees of freedom, so nothing estimates $\sigma^2$ apart from the interaction itself.
:::

::: answer chk:anova-blocks
1. Treatments 2, blocks 5, error 10.
2. $\frac{10 \cdot 1.58^2}{1.513} = 16.50$.
3. When the blocks do not differ. Then the design loses $b - 1$ degrees of freedom of error and gains nothing.
:::

::: answer chk:anova-assumptions
1. Too liberal: the small group has the large variance, so $\operatorname{MSW}$ is too small.
2. Under $H_0$ the units are exchangeable, so given the data every relabelling is equally likely. The test uses this law, not a model of the errors.
3. Dependence between units, such as plots of one group that share a cause.
:::

::: answer chk:anova-regression
1. $p_0 = 1$, $p_1 = 5$, and $F$ has $4$ and $25$ degrees of freedom.
2. $\mu_2 - \mu_1$, the difference from the baseline group 1.
3. $F = \frac{10/2}{40/20} = 2.5$.
:::

## Exercises

::: solution exr:anova-table-from-summaries
The grand mean is $\frac{496 + 700 + 792}{30} = 66.27$. Then $\operatorname{SSB} = 8(4.27)^2 + 10(3.73)^2 + 12(0.27)^2 = 285.9$ on 2 degrees of freedom and $\operatorname{SSW} = 7 \cdot 50 + 9 \cdot 40 + 11 \cdot 45 = 1205$ on 27. The mean squares are $142.9$ and $44.63$, so $F = 3.20$. The total is $1490.9$ on 29.
:::

::: solution exr:anova-f-point
$F_{3,16,0.05} = 3.239$ and $F_{2,27,0.01} = 5.488$. Since $F_{2,27,0.05} = 3.354 > 3.20$, the test does not reject at 0.05 ($p = 0.056$).
:::

::: solution exr:anova-two-way-df
$A$: 3, $B$: 2, $AB$: 6, error: $12 \cdot 2 = 24$, total: 35. Indeed $3 + 2 + 6 + 24 = 35 = 36 - 1$.
:::

::: solution exr:anova-decomposition-hand
The grand mean is 4.4 and the group means are 2 and 6. $\operatorname{SST} = 3.4^2 + 1.4^2 + 0.4^2 + 1.6^2 + 3.6^2 = 29.2$, $\operatorname{SSB} = 2 \cdot 2.4^2 + 3 \cdot 1.6^2 = 19.2$ and $\operatorname{SSW} = 2 + 8 = 10$. Indeed $19.2 + 10 = 29.2$.
:::

::: solution exr:anova-f-equals-t2
$s_p^2 = \frac{10}{3}$, and the standard error of the difference is $\sqrt{\frac{10}{3}(\frac12 + \frac13)} = \frac53$. So $t = \frac{4}{5/3} = 2.4$. Also $F = \frac{19.2/1}{10/3} = 5.76 = 2.4^2$.
:::

::: solution exr:anova-ems
$\mathbb{E}[\operatorname{MSW}] = 9$ and $\mathbb{E}[\operatorname{MSB}] = 9 + \frac{6 \cdot 8}{3} = 25$. The ratio is 2.78.
:::

::: solution exr:anova-contrast-interval
$\hat\psi = 26 - \frac{68}{3} = 3.33$ and $\sum_i \frac{c_i^2}{n_i} = \frac{3 \cdot \frac19 + 1}{5} = \frac{4}{15}$, so the standard error is $\sqrt{3 \cdot \frac{4}{15}} = 0.894$. The $t$ interval is $3.33 \pm 2.120 \cdot 0.894 = (1.44, 5.23)$. Scheffé's interval is $3.33 \pm 3.117 \cdot 0.894 = (0.54, 6.12)$.
:::

::: solution exr:anova-paired-block
The differences are $3, 4, 1, 4, 1$, with $\overline{d} = 2.6$ and $s_d^2 = 2.3$. So $t = \frac{2.6}{\sqrt{2.3/5}} = 3.83$ and $t^2 = 14.70$. The block table has $\operatorname{SS}_{\text{tr}} = 16.9$, $\operatorname{SS}_{\text{bl}} = 17.0$, $\operatorname{SSE} = 4.6$ on 4 degrees of freedom and $\operatorname{SST} = 38.5$. Then $F = \frac{16.9}{4.6/4} = 14.70$.
:::

::: solution exr:anova-unbalanced
The grand mean is 4, the row means and the column means are 2.5 and 5.5, and the cell means are 2, 4, 4, 6. $\operatorname{SST} = 6 \cdot 4 = 24$. $\operatorname{SSA} = \operatorname{SSB} = 8 \cdot 1.5^2 = 18$. The interactions are 1, 0, 0, $-1$, so $\operatorname{SSAB} = 3 + 3 = 6$, and $\operatorname{SSE} = 0$. The parts add to $42 \ne 24$. Row 1 holds mostly units of column 1, so the row part and the column part are not orthogonal.
:::

::: solution exr:anova-f-null-direct
Under $H_0$ all $\mu_i = \mu$. The group means are independent, so the $W_i = \frac{\sqrt{n_i}(\overline{Y}_{i\cdot} - \mu)}{\sigma}$ are independent $\mathcal{N}(0, 1)$. Let $\mathbf{u} = (\sqrt{n_i/N})_i$, a unit vector. Since $\overline{Y} - \mu = \frac1N\sum_j n_j(\overline{Y}_{j\cdot} - \mu)$, we get $\frac{\sqrt{n_i}(\overline{Y} - \mu)}{\sigma} = u_i(\mathbf{u}^{\mathsf T}\mathbf{W})$. So $\frac{\operatorname{SSB}}{\sigma^2} = \lVert\mathbf{W} - (\mathbf{u}^{\mathsf T}\mathbf{W})\mathbf{u}\rVert^2$, the squared distance of $\mathbf{W}$ to the line of $\mathbf{u}$, which is $\chi^2(k - 1)$ by @thm:sdist-projection-chi-squared. In group $i$, @thm:sdist-normal-sample makes $\frac{(n_i - 1)S_i^2}{\sigma^2}$ a $\chi^2(n_i - 1)$ independent of $\overline{Y}_{i\cdot}$. The groups are independent, so $\frac{\operatorname{SSW}}{\sigma^2}$ is $\chi^2(N - k)$ and independent of all group means, so of $\operatorname{SSB}$. The ratio is $F(k - 1, N - k)$.
:::

::: solution exr:anova-scheffe-f
Apply the Cauchy-Schwarz step of the proof with $D_i = \overline{Y}_{i\cdot}$ in place of $\overline{Y}_{i\cdot} - \mu_i$. It gives
$$ \max_c \frac{\hat\psi_c^2}{s^2\sum_i c_i^2/n_i} = \frac{\operatorname{SSB}}{\operatorname{MSW}} = (k - 1)F . $$
The Scheffé interval of $c$ misses 0 exactly when $\hat\psi_c^2 > S^2 s^2\sum_i c_i^2/n_i$. So some interval misses 0 exactly when $(k - 1)F > (k - 1)F_{k-1,N-k,\alpha}$, which is the rejection of the $F$ test. The contrast is the maximizer $c_i = n_i(\overline{Y}_{i\cdot} - \overline{Y})$.
:::

::: solution exr:anova-two-way-proof
Each of $r$, $c$, $g$ is constant on the cells, and $e$ adds to 0 in each cell, so $e$ is orthogonal to the other three. Next, $r \cdot c = n(\sum_i r_i)(\sum_j c_j) = 0$, $r \cdot g = n\sum_i r_i\sum_j g_{ij} = 0$ and $c \cdot g = n\sum_j c_j\sum_i g_{ij} = 0$, since the rows and the columns of $g$ add to 0. The row space holds the vectors constant on the rows with the sum 0: dimension $a - 1$. The column space has dimension $b - 1$. The interaction space holds the $a \times b$ arrays with zero row and column sums: dimension $(a - 1)(b - 1)$. The within space holds the vectors with sum 0 in each cell: dimension $ab(n - 1)$. The four spaces are orthogonal to each other and to $\mathbf{1}$, and the dimensions add to $abn - 1$. So they span $\mathbf{1}^{\perp}$, and each part of $\mathbf{Y} - \overline{Y}\mathbf{1}$ is its projection onto its space.
:::

::: solution exr:anova-contrast-f
In the proof of @prop:anova-orthogonal-contrasts, $\operatorname{SS}_l$ is the squared length of the projection of $\mathbf{Y}$ onto the line of $\mathbf{v}_l$, and these lines are orthogonal and lie in $L \subset V_T$. Under $H_0$ the mean vector is a multiple of $\mathbf{1}$, orthogonal to them and to $V_T^{\perp}$. With $\mathbf{Z} = \frac{\mathbf{Y} - \boldsymbol\mu}{\sigma}$, @thm:sdist-projection-chi-squared makes the $\frac{\operatorname{SS}_l}{\sigma^2}$ independent $\chi^2(1)$, independent of $\frac{\operatorname{SSW}}{\sigma^2} \sim \chi^2(N - k)$. So $\frac{\operatorname{SS}_l}{\operatorname{MSW}} \sim F(1, N - k)$. For $k = 3$: $(1, -1, 0)$ and $(1, 1, -2)$.
:::

::: solution exr:anova-fisher-z
The map $F \mapsto \frac12\log F$ is increasing, so $\mathbb{P}(z > \frac12\log F_{m,n,\alpha}) = \mathbb{P}(F > F_{m,n,\alpha}) = \alpha$. For Lan, $z = \frac12\log 9.44 = 1.12$, and the point is $\frac12\log 3.239 = 0.59$. The law of $z$ is closer to normal than that of $F$, and its points change slowly with the degrees of freedom, so a short table with interpolation serves many cases [@fisher1925].
:::

::: solution exr:anova-scheffe-tukey
For $k = 2$, $\max - \min = |Z_1 - Z_2| = \sqrt2|Z|$ with $Z \sim \mathcal{N}(0, 1)$, so $\frac{q_{2,\nu,\alpha}}{\sqrt2} = t_{\nu,\alpha/2}$. Also $\sqrt{F_{1,\nu,\alpha}} = t_{\nu,\alpha/2}$, since $F(1, \nu)$ is the law of $T^2$. For $k = 4$: $\frac{4.046}{\sqrt2} = 2.861$ against $\sqrt{3 \cdot 3.239} = 3.117$, so Tukey's intervals are 8 percent shorter [@scheffe1953].
:::

::: solution exr:anova-tukey-gaps
The ordered means are A 21, C 22, B 25, D 26, with the gaps 1, 3 and 1. No gap exceeds 3.13. The pairs A and B, A and D, and C and D differ by more than 3.13. So A and C show no difference, C and B show none, and B and D show none: the sets overlap, and the gaps do not split the means into separate groups [@tukey1949].
:::

::: hint exr:anova-compute
Choose effects with $\sqrt{\frac1k\sum_i \alpha_i^2} = 0.25\sigma$, for example $\sigma = 1$ and $0.25\frac{(-1.5, -0.5, 0.5, 1.5)}{\sqrt{1.25}}$. Expect powers near 0.21, 0.42, 0.61 and 0.84, so $n = 50$ is the first. The first two lie between the points of @fig:anova-power at $f = 0.2$ and $f = 0.3$.
:::
