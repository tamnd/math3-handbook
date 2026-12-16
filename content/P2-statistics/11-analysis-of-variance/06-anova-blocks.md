---
title: Blocks
---

Lan's twenty plots lie in five strips of the field, and the soil changes from strip to strip. If the four fertilizers fall unevenly on the strips, the soil adds to the within-group variance and can bias the comparison. She can do better: put each fertilizer once in each strip, and assign them to the four plots of a strip at random.

## The design

::: definition def:anova-block-design (Randomized block design)
In a **randomized block design** the units are split into $b$ blocks of $k$ similar units. Each of the $k$ treatments goes to one unit of each block, by a random order within the block. The model is
$$ Y_{ij} = \mu + \tau_i + \beta_j + \varepsilon_{ij} , \qquad \textstyle\sum_i \tau_i = \sum_j \beta_j = 0 , $$
with independent $\varepsilon_{ij} \sim \mathcal{N}(0, \sigma^2)$, for the treatment $i$ in the block $j$.
:::

This is the two-way model with $n = 1$ and no interaction. The sums of squares of treatments and blocks are $\operatorname{SS}_{\text{tr}} = b\sum_i (\overline{Y}_{i\cdot} - \overline{Y})^2$ and $\operatorname{SS}_{\text{bl}} = k\sum_j (\overline{Y}_{\cdot j} - \overline{Y})^2$. The error is the part that was the interaction:
$$ \operatorname{SSE} = \sum_{i,j} (Y_{ij} - \overline{Y}_{i\cdot} - \overline{Y}_{\cdot j} + \overline{Y})^2 , $$
with $(k - 1)(b - 1)$ degrees of freedom. The proof of @thm:anova-two-way-decomposition, with $n = 1$, gives $\operatorname{SST} = \operatorname{SS}_{\text{tr}} + \operatorname{SS}_{\text{bl}} + \operatorname{SSE}$. In this model the mean vector has no part in the interaction space, so $\frac{\operatorname{SSE}}{\sigma^2} \sim \chi^2((k - 1)(b - 1))$. If all $\tau_i = 0$, then $F = \frac{\operatorname{SS}_{\text{tr}}/(k - 1)}{\operatorname{SSE}/((k - 1)(b - 1))} \sim F(k - 1, (k - 1)(b - 1))$.

```go file=examples/P2/anova/anova.go region=blocks
var sstr, ssbl, sse, sst float64
for i := range y {
    sstr += float64(b) * (tr[i] - grand) * (tr[i] - grand)
    for j, v := range y[i] {
        e := v - tr[i] - bl[j] + grand
        sse += e * e
        sst += (v - grand) * (v - grand)
    }
}
for j := range bl {
    ssbl += float64(k) * (bl[j] - grand) * (bl[j] - grand)
}
```

The block effects leave the error. A one-way analysis of the same data puts $\operatorname{SS}_{\text{bl}} + \operatorname{SSE}$ in the within-group sum of squares. If the blocks differ, $\operatorname{MSE}$ is much smaller than that, and the test has more power. The cost is $b - 1$ degrees of freedom of the error.

## Pairs are blocks of two

::: proposition prop:anova-paired-as-block (The paired t test is a block analysis)
For $k = 2$ treatments in $b$ blocks, let $d_j = Y_{1j} - Y_{2j}$, with mean $\overline{d}$ and variance $s_d^2$. Then the block $F$ statistic is the square of the paired $t$ statistic of @prop:cint-paired:
$$ F = \Big(\frac{\overline{d}}{s_d/\sqrt b}\Big)^2 . $$
:::

::: proof
For $k = 2$, $\overline{Y}_{1\cdot} - \overline{Y} = \frac{\overline{d}}{2}$ and $\overline{Y}_{2\cdot} - \overline{Y} = -\frac{\overline{d}}{2}$, so $\operatorname{SS}_{\text{tr}} = 2b\frac{\overline{d}^2}{4} = \frac{b\overline{d}^2}{2}$. The residual of the unit $(1, j)$ is
$$ Y_{1j} - \tfrac12(Y_{1j} + Y_{2j}) - \overline{Y}_{1\cdot} + \overline{Y} = \tfrac12 d_j - \tfrac12\overline{d} , $$
and the residual of $(2, j)$ is its negative. So $\operatorname{SSE} = \frac12\sum_j (d_j - \overline{d})^2 = \frac{(b - 1)s_d^2}{2}$ with $b - 1$ degrees of freedom. Then $F = \frac{b\overline{d}^2/2}{s_d^2/2} = \frac{b\overline{d}^2}{s_d^2}$.
:::

::: example ex:anova-sleep-blocks (Student's sleep data)
The ten patients of @ex:desc-sleep-pairs each took two drugs. Each patient is a block of two.

| source | SS | df | MS | F | p |
|---|---|---|---|---|---|
| drugs | 12.48 | 1 | 12.48 | 16.50 | 0.003 |
| patients | 58.08 | 9 | 6.45 | 8.53 | |
| error | 6.81 | 9 | 0.76 | | |
| total | 77.37 | 19 | | | |

$F = 16.50 = 4.062^2$, the square of the paired $t$. A one-way analysis that ignores the patients has the within sum of squares $58.08 + 6.81 = 64.89$ on 18 degrees of freedom, and gives $F = 3.46$ with $p = 0.079$. The patients differ much more than the drugs, and the blocks remove that variation (@fig:anova-blocks).
:::

::: figure fig:anova-blocks {fig=p2-anova-blocks width=0.9}
Student's sleep data. Left: the extra hours of sleep under the two drugs as two groups; the groups overlap. Right: each patient's two values joined by a line; nine of the ten lines rise and one is flat.
:::

## Fisher's three principles

Fisher designed the field trials at Rothamsted around three principles [@fisher1935; @krishnan1997]. Replication puts each treatment on several units, so that $\sigma^2$ can be estimated. Randomization assigns the treatments to units by chance, so that no hidden cause follows a treatment and the model of independent errors is a fair description. Local control, or blocking, groups similar units, so that their differences leave the error. A randomized block design uses all three.

::: check chk:anova-blocks
1. A design has $k = 3$ treatments in $b = 6$ blocks. Give the degrees of freedom of treatments, blocks and error.
2. For the sleep data, compute $\frac{b\overline{d}^2}{s_d^2}$ with $b = 10$, $\overline{d} = 1.58$ and $s_d^2 = 1.513$.
3. When can a block design lose power against a one-way design of the same size?
:::
