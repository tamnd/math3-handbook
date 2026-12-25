---
title: Two factors
---

Minh tests two irrigation plans and three rice varieties on twelve plots. Each of the six pairs of plan and variety gets two plots. He wants three answers: does the plan matter, does the variety matter, and does the best variety depend on the plan?

## The model

::: definition def:anova-two-way-model (Two-way model)
Factor $A$ has $a$ levels and factor $B$ has $b$ levels. Cell $(i, j)$ holds $n$ units, with the responses
$$ Y_{ijl} = \mu + \alpha_i + \beta_j + \gamma_{ij} + \varepsilon_{ijl} , \qquad l = 1, \ldots, n , $$
where the $\varepsilon_{ijl}$ are independent $\mathcal{N}(0, \sigma^2)$ and $\sum_i \alpha_i = \sum_j \beta_j = 0$, $\sum_i \gamma_{ij} = 0$ for each $j$, $\sum_j \gamma_{ij} = 0$ for each $i$. The analysis of this model is **two-way analysis of variance**. A design with the same number of units in every cell is **balanced**.
:::

::: lean def:anova-two-way-model
:::

The $\alpha_i$ and $\beta_j$ are the main effects. The cell mean is $\mu_{ij} = \mu + \alpha_i + \beta_j + \gamma_{ij}$.

::: definition def:anova-interaction (Interaction)
The **interaction** of the cell $(i, j)$ is $\gamma_{ij} = \mu_{ij} - \overline{\mu}_{i\cdot} - \overline{\mu}_{\cdot j} + \overline{\mu}_{\cdot\cdot}$, where a dot is a mean over that index. The factors interact when some $\gamma_{ij} \ne 0$.
:::

::: lean def:anova-interaction
:::

Without interaction, the effect of a change of variety is the same under each plan, and the lines of cell means against $j$ are parallel (@fig:anova-interaction).

::: figure fig:anova-interaction {fig=p2-anova-interaction width=1}
Cell means of a two-factor design against the level of $B$, one line for each level of $A$. Left: no interaction, the lines are parallel. Right: interaction, the gap between the lines changes with $B$.
:::

## The decomposition

Write $\overline{Y}_{ij\cdot}$ for a cell mean, $\overline{Y}_{i\cdot\cdot}$ and $\overline{Y}_{\cdot j\cdot}$ for the row and column means and $\overline{Y}$ for the grand mean. Define
$$ \operatorname{SSA} = bn\sum_i (\overline{Y}_{i\cdot\cdot} - \overline{Y})^2 , \qquad \operatorname{SSB} = an\sum_j (\overline{Y}_{\cdot j\cdot} - \overline{Y})^2 , $$
$$ \operatorname{SSAB} = n\sum_{i,j} (\overline{Y}_{ij\cdot} - \overline{Y}_{i\cdot\cdot} - \overline{Y}_{\cdot j\cdot} + \overline{Y})^2 , \qquad \operatorname{SSE} = \sum_{i,j,l} (Y_{ijl} - \overline{Y}_{ij\cdot})^2 . $$

::: theorem thm:anova-two-way-decomposition (Two-way decomposition)
In a balanced design, $\operatorname{SST} = \operatorname{SSA} + \operatorname{SSB} + \operatorname{SSAB} + \operatorname{SSE}$. If all the $\alpha_i$ are 0, then $\frac{\operatorname{SSA}/(a - 1)}{\operatorname{SSE}/(ab(n - 1))} \sim F(a - 1, ab(n - 1))$. The same holds for $B$ with $b - 1$ and for the interaction with $(a - 1)(b - 1)$ degrees of freedom.
:::

::: proof
Write $Y_{ijl} - \overline{Y} = r_i + c_j + g_{ij} + e_{ijl}$ with $r_i = \overline{Y}_{i\cdot\cdot} - \overline{Y}$, $c_j = \overline{Y}_{\cdot j\cdot} - \overline{Y}$, $g_{ij} = \overline{Y}_{ij\cdot} - \overline{Y}_{i\cdot\cdot} - \overline{Y}_{\cdot j\cdot} + \overline{Y}$ and $e_{ijl} = Y_{ijl} - \overline{Y}_{ij\cdot}$. As vectors of $\mathbb{R}^{abn}$ these four parts are orthogonal. For example, $\sum_{i,j,l} r_ic_j = n(\sum_i r_i)(\sum_j c_j) = 0$, because the design is balanced and $\sum_i r_i = 0$. Also $\sum_{i,j,l} r_ig_{ij} = n\sum_i r_i\sum_j g_{ij} = 0$, because each row of $g$ adds to 0. The part $e$ adds to 0 in each cell, and the other three are constant on the cells. The squared lengths are the four sums of squares, and Pythagoras gives the sum.

The four parts are the projections of $\mathbf{Y}$ onto four orthogonal subspaces. Their dimensions are $a - 1$, $b - 1$, $(a - 1)(b - 1)$ and $ab(n - 1)$, from the number of free values under the sum conditions. If all $\alpha_i = 0$, the mean vector has a zero projection onto the row space. Then @thm:sdist-projection-chi-squared, applied to $\frac{\mathbf{Y} - \mathbb{E}\mathbf{Y}}{\sigma}$, makes $\frac{\operatorname{SSA}}{\sigma^2}$ and $\frac{\operatorname{SSE}}{\sigma^2}$ independent $\chi^2(a - 1)$ and $\chi^2(ab(n - 1))$. The ratio has the law of @def:sdist-f. The cases of $B$ and of the interaction are the same.
:::

::: lean thm:anova-two-way-decomposition
:::

::: algorithm alg:anova-two-way (Two-way table)
1. Compute the cell, row, column and grand means.
2. Compute $\operatorname{SSA}$, $\operatorname{SSB}$, $\operatorname{SSAB}$ and $\operatorname{SSE}$ as above, and $\operatorname{SST}$ as a check.
3. Divide each by its degrees of freedom to get the mean squares.
4. Divide the mean squares of $A$, $B$ and $AB$ by $\operatorname{MSE}$ and find the upper tail of the $F$ law.
:::

```go file=examples/P2/anova/anova.go region=twoway
var ssa, ssb, ssab, sse, sst float64
for i := range y {
    ssa += float64(b*n) * (row[i] - grand) * (row[i] - grand)
    for j := range y[i] {
        g := cell[i][j] - row[i] - col[j] + grand
        ssab += float64(n) * g * g
        for _, v := range y[i][j] {
            sse += (v - cell[i][j]) * (v - cell[i][j])
            sst += (v - grand) * (v - grand)
        }
    }
}
for j := range col {
    ssb += float64(a*n) * (col[j] - grand) * (col[j] - grand)
}
```

::: example ex:anova-minh (Irrigation and variety)
Minh's yields, in tonnes per hectare, are $(6, 8)$, $(9, 11)$, $(7, 9)$ under plan 1 and $(10, 12)$, $(14, 12)$, $(15, 17)$ under plan 2, for the varieties 1, 2, 3. The cell means are $7, 10, 8$ and $11, 13, 16$. The plan means are 8.33 and 13.33, the variety means are 9, 11.5 and 12, and $\overline{Y} = 10.83$.

| source | SS | df | MS | F | p |
|---|---|---|---|---|---|
| plan | 75 | 1 | 75 | 37.5 | 0.0009 |
| variety | 20.67 | 2 | 10.33 | 5.17 | 0.050 |
| interaction | 14 | 2 | 7 | 3.5 | 0.098 |
| error | 12 | 6 | 2 | | |
| total | 121.67 | 11 | | | |

Plan 2 is better by 5 tonnes. The interaction estimates are $\pm 0.5$, $\pm 1$ and $\mp 1.5$: variety 3 is worst under plan 1 and best under plan 2. With two plots per cell the $F$ test of the interaction has little power, and $p = 0.098$ does not show that the lines are parallel.
:::

@fig:anova-two-way-table shows a larger table, where the interaction is the part of each cell mean that the row and the column do not explain.

::: figure fig:anova-two-way-table {fig=p2-anova-two-way-table width=0.8}
A $3 \times 4$ table of cell means split into the grand mean, the row effects, the column effects and the interactions. Each cell mean is the sum of the four parts in its place. The interactions add to 0 along every row and every column.
:::

If the interaction is present, a main effect is an average over the levels of the other factor and can hide opposite effects. Then compare the cell means, or the levels of one factor at each level of the other.

::: example ex:anova-minh-simple (The plans variety by variety)
For Minh, compare the two plans within each variety. A difference of two cell means has the standard error $\sqrt{2\operatorname{MSE}/n} = \sqrt{2 \cdot 2/2} = 1.41$ on 6 degrees of freedom, and $t_{6,0.025} = 2.447$. The differences, plan 2 minus plan 1, are 4, 3 and 8 tonnes, with $t = 2.83$, $2.12$ and $5.66$. Plan 2 is much better for variety 3, and for variety 2 the data do not show a difference at 5 percent. The main effect of 5 tonnes is the mean of 4, 3 and 8 and hides their spread. Three such tests at once need a correction of @sec:anova-contrasts.
:::

::: pitfall pit:anova-unbalanced (Unbalanced designs)
The proof needs equal cell sizes. With unequal sizes the parts $r$ and $c$ are not orthogonal, and $\operatorname{SSA}$ depends on whether $B$ is fitted first. Software then prints sequential or adjusted sums of squares that do not add to $\operatorname{SST}$. Use the comparison of nested models of @sec:anova-regression.
:::

## More factors

The same plan works for three or more factors in a balanced design. Take factors $A$, $B$ and $C$ at $a$, $b$ and $c$ levels, with $n$ units a cell. The total sum of squares splits into seven parts and the error: three main effects, three interactions of two factors, and one interaction of all three. The degrees of freedom of each part are the product of the $(\text{levels} - 1)$ of its factors, such as $(a - 1)(b - 1)(c - 1)$ for $ABC$. Each part is the squared length of a projection onto its own subspace, as in @thm:anova-two-way-decomposition, and each $F$ divides its mean square by $\operatorname{MSE}$. For example, three factors at two levels with $n = 2$ give 16 units: seven parts of one degree of freedom each and 8 for the error. Interactions of three or more factors are often hard to explain, and a large one suggests a look at the cell means.

::: check chk:anova-two-way
1. A $3 \times 4$ design has $n = 2$ units per cell. Give the degrees of freedom of the four sums of squares.
2. The cell means of a $2 \times 2$ table are $\mu_{11} = 5$, $\mu_{12} = 7$, $\mu_{21} = 6$, $\mu_{22} = 8$. Find $\gamma_{11}$.
3. Why can the interaction not be tested when $n = 1$?
:::
