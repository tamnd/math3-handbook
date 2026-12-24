---
title: Six standard deviations
---

@thm:dsc-partial-coloring colors a tenth of the points and keeps every sum of order $\sqrt{n}$ when $m = n$. We apply it again to the points that remain, and again. The rounds shrink fast, so the bounds of the rounds have a finite sum of order $\sqrt{n}$.

::: theorem thm:dsc-spencer (Spencer) {lean="none: rests on thm:dsc-partial-coloring"}
Let $m \ge n \ge 1$, and let $\mathcal{S}$ be a system of $m$ sets on $[n]$. Then
$$ \operatorname{disc}(\mathcal{S}) < 120 \sqrt{n} + 78 \sqrt{n \ln(m/n)} . $$ {#eq:dsc-spencer-bound}
In particular, $n$ sets on $n$ points have discrepancy less than $120 \sqrt{n}$.
:::

::: proof
We color the points in rounds $j = 0, 1, 2, \dots$. Let $P_0 = [n]$, and let $P_j$ be the set of points that have no color before round $j$, with $n_j = \lvert P_j \rvert$. If $n_j = 0$, we stop. Otherwise the sets $S_i \cap P_j$ form a system of $m$ sets on $n_j$ points, and $m \ge n \ge n_j$. By @thm:dsc-partial-coloring, $P_j$ has a partial coloring $y_j$ with at least $n_j/10$ colored points and
$$ \lvert y_j(S_i \cap P_j) \rvert < 4 \sqrt{n_j \ln(2m/n_j)} \quad \text{for each } i . $$
We give the colored points of $y_j$ their colors for good, and $P_{j+1}$ is the set of the points with $y_j = 0$. Then $n_{j+1} \le 0.9 \, n_j$, and $n_{j+1} < n_j$ since $y_j$ colors at least one point. So the rounds stop, and $n_j \le 0.9^j n$ for each round. The final coloring $\chi$ agrees with $y_j$ on the colored points of $y_j$, so
$$ \lvert \chi(S_i) \rvert = \Bigl\lvert \sum_j y_j(S_i \cap P_j) \Bigr\rvert < \sum_j 4 \sqrt{n_j \ln(2m/n_j)} . $$ {#eq:dsc-rounds}

We bound each term. Write $n_j \ln(2m/n_j) = n \, \varphi(t_j) + n_j \ln(m/n)$, with $t_j = n_j/n$ and $\varphi(t) = t \ln(2/t)$. The derivative $\varphi'(t) = \ln(2/t) - 1$ is positive for $t < 2/e$. So $\varphi$ increases on $(0, 2/e]$, and its largest value on $(0, 1]$ is $\varphi(2/e) = 2/e$. Let $g_j = 2/e$ for $j \le 2$ and $g_j = 0.9^j \ln(2/0.9^j)$ for $j \ge 3$. For $j \ge 3$ we have $t_j \le 0.9^j \le 0.729 < 2/e$, so $\varphi(t_j) \le g_j$ for every $j$. With $\sqrt{a + b} \le \sqrt{a} + \sqrt{b}$ and $n_j \le 0.9^j n$,
$$ 4 \sqrt{n_j \ln(2m/n_j)} \le 4 \sqrt{g_j} \, \sqrt{n} + 4 \cdot 0.9^{j/2} \sqrt{n \ln(m/n)} . $$
The series $\sum_j \sqrt{g_j}$ converges, since $g_j \le (1 + j) \, 0.9^j$ for $j \ge 3$, and a computer sum gives $29.8856$ to four places. So the first parts of @eq:dsc-rounds add up to less than $4 \cdot 29.886 \sqrt{n} < 120 \sqrt{n}$. The second parts add up to at most $4 \sqrt{n \ln(m/n)} / (1 - \sqrt{0.9}) < 78 \sqrt{n \ln(m/n)}$. For $m = n$ the second part is 0.
:::

@fig:dsc-iterate shows the terms $4 \sqrt{g_j}$ for $m = n$ and their running sum. The sum grows slowly, since the rounds shrink by a factor of $0.9$ only.

::: figure fig:dsc-iterate {fig=d4-dsc-iterate width=1}
The bounds of the rounds in the proof of @thm:dsc-spencer for $m = n$, in units of $\sqrt{n}$. Round $j$ leaves at most $0.9^j n$ points without a color and adds less than $4 \sqrt{g_j}$ to each sum. (a) The terms $4 \sqrt{g_j}$ for $j = 0, \dots, 60$, which start at $3.43$. (b) Their running sum, which reaches $110.15$ at $j = 60$. The dashed line is the full sum $119.54$.
:::

A partial coloring that colors a fifth of the points, with $\lambda$ chosen anew in each round, gives a constant below 40 (@exr:dsc-six).

::: remark rem:dsc-six (Spencer's constant)
Spencer proved in 1985 that $n$ sets on $n$ points have discrepancy at most $6 \sqrt{n}$ [@spencer1985]. His proof follows the same plan of rounds, with finer estimates of the number of colorings in a box. For $m \ge n$ sets he proved a bound of order $\sqrt{n \ln(2m/n)}$. Under a random coloring, the sum over a set of $n$ points has standard deviation $\sqrt{n}$. So $6 \sqrt{n}$ is six standard deviations, and this gives the theorem its name.
:::

The order $\sqrt{n}$ is best possible. By @thm:dsc-hadamard-lower the Hadamard sets of order $n$ have discrepancy at least $\sqrt{n}/2$, and by @prop:dsc-random-lower so do most random systems, with $\sqrt{n}/8$. So the best constant $K$ such that every system of $n$ sets on $n$ points, for every $n$, has $\operatorname{disc} \le K \sqrt{n}$ lies between 1 and 6, since one set of one point already needs $K \ge 1$.

::: pitfall pit:dsc-constants (Large constants)
The bound of @thm:dsc-random is $\sqrt{2 n \ln(2n)}$, and the bound of @thm:dsc-spencer is $120 \sqrt{n}$. For $n = 10^6$ these are about $5\,387$ and $120\,000$. The bound $120 \sqrt{n}$ is the smaller one only when $2 \ln(2n) > 14\,400$, and even $6 \sqrt{n}$ is smaller only for $n > e^{18}/2 > 3 \cdot 10^7$. The theorem is a statement about the order of growth.
:::

::: check chk:dsc-spencer
1. Why does each round of the proof have at least as many sets as points, so that @thm:dsc-partial-coloring applies?
2. For $n = 1000$ points, at most how many points are left without a color after 10 rounds? After how many rounds is the proof sure to stop?
3. For $m = 100 n$, compute the bound @eq:dsc-spencer-bound in units of $\sqrt{n}$, and compare it with the bound $\sqrt{2 \ln(2m)}$ of @thm:dsc-random in the same units for $n = 10^6$.
:::
