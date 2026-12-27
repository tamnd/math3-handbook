---
title: The inequality of Simes and Hochberg's rule
---

If all p-values of a family are fairly small, this is evidence against the family, even if the smallest one is not tiny. John Simes used this for a test of all hypotheses together [@simes1986].

## The test of Simes

Sort the p-values: $p_{(1)} \le \cdots \le p_{(m)}$. The test of Simes rejects the hypothesis that all $H_i$ are true if $p_{(k)} \le \frac{k \alpha}{m}$ for at least one $k$. The case $k = 1$ is the test of Bonferroni, so Simes rejects whenever Bonferroni does, and sometimes when Bonferroni does not (@fig:mltp-simes). By the **Simes inequality** its level is still $\alpha$ for independent p-values.

::: theorem thm:mltp-simes (Simes) {lean="none: not in Mathlib"}
Let $0 \le \alpha \le 1$, and let $p_1, \ldots, p_m$ be independent. If they are uniform on $[0, 1]$, then
$$ P \Big( p_{(k)} \le \frac{k \alpha}{m} \ \text{ for some } k \le m \Big) = \alpha . $$ {#eq:mltp-simes}
If each $p_i$ satisfies only $P(p_i \le t) \le t$ for all $t \in [0, 1]$, then the chance is at most $\alpha$.
:::

::: proof
*Uniform p-values.* We use induction on $m$, for all $\alpha$ together. For $m = 1$ the claim is $P(p_1 \le \alpha) = \alpha$, and for $\alpha = 0$ both sides are $0$. Let $m \ge 2$ and $\alpha > 0$.

The largest value is at most $\alpha$ with the chance $\alpha^m$, and then the event happens with $k = m$. Now let the largest value be $u > \alpha$. By symmetry we may suppose that it is $p_m$, and multiply by $m$ at the end. Given $p_m = u$, all other values are below $u$ with the chance $u^{m - 1}$, and then they are independent and uniform on $(0, u)$. The index $k = m$ does not count, since $u > \alpha$. So the event says that for some $k \le m - 1$
$$ \frac{p_{(k)}}{u} \le \frac{k \alpha'}{m - 1} , \qquad \alpha' = \frac{(m - 1) \, \alpha}{m u} < 1 . $$
The variables $\frac{p_i}{u}$, $i < m$, are independent and uniform on $(0, 1)$. So the claim for $m - 1$ gives the chance $\alpha'$. Together
$$ \begin{aligned} \alpha^m + m \int_\alpha^1 u^{m - 1} \, \frac{(m - 1) \, \alpha}{m u} \, du &= \alpha^m + \alpha \int_\alpha^1 (m - 1) \, u^{m - 2} \, du \\ &= \alpha^m + \alpha \, (1 - \alpha^{m - 1}) = \alpha . \end{aligned} $$

*The general case.* Let $F_i$ be the distribution function of $p_i$, and let $U_1, \ldots, U_m$ be independent and uniform on $(0, 1)$. By @prop:pspace-quantile-sample the variables $F_i^{-1}(U_i)$ have the joint law of the $p_i$. From $F_i(t) \le t$ for $t \in [0, 1]$ we get $F_i^{-1}(u) \ge u$. So we may suppose $p_i \ge U_i$ for all $i$. Then $p_{(k)} \ge U_{(k)}$ for all $k$, and the event for the $p_i$ is contained in the event for the $U_i$, which has the chance $\alpha$.
:::

::: figure fig:mltp-simes {fig=p7-mltp-simes width=0.6}
The test of Simes for two p-values and $\alpha = 0.4$. Bonferroni's test rejects in the light region, where the smaller value is at most $0.2$. Simes adds the dark square, where both values are at most $0.4$. The numbers are the areas: $0.36$ for the light region and $0.04$ for the dark square. The dashed diagonal is the line $p_1 = p_2$.
:::

## Rules that go up from the largest p-value

::: definition def:mltp-step-up (Step-up procedure)
Let $0 \le c_1 \le \cdots \le c_m$ be the critical numbers. The **step-up procedure** with these numbers finds the largest $k$ with $p_{(k)} \le c_k$ and rejects the hypotheses of the $k$ smallest p-values. If there is no such $k$, it rejects nothing.
:::

Holm's procedure begins with the smallest p-value and stops at the first failure; a step-up procedure begins with the largest. Equal p-values cause no trouble: if $R \ge 1$ is the largest $k$, then the rejected hypotheses are exactly those with
$$ p_i \le c_R . $$ {#eq:mltp-cut}
Indeed, if $k > R$ and $p_{(k)} \le c_R$, then $p_{(k)} \le c_k$, and $R$ would not be the largest index.

**Hochberg's procedure** is the step-up procedure with the critical numbers of Holm, $c_k = \frac{\alpha}{m - k + 1}$ [@hochberg1988]. It needs the inequality of Simes for the true p-values. Let $p^0_{(1)} \le \cdots \le p^0_{(m_0)}$ be the sorted true p-values. The condition is, for every $P \in \mathcal{P}$ with $m_0 \ge 1$,
$$ P \Big( p^0_{(j)} \le \frac{j \alpha}{m_0} \ \text{ for some } j \le m_0 \Big) \le \alpha . $$ {#eq:mltp-simes-true}
By @thm:mltp-simes this holds if the true p-values are valid and independent.

::: proposition prop:mltp-hochberg (Hochberg's rule) {lean="none: not in Mathlib"}
Suppose that the true p-values satisfy @eq:mltp-simes-true. Then Hochberg's procedure controls the family-wise error rate at the level $\alpha$. It rejects every hypothesis that Holm's procedure rejects.
:::

::: proof
Suppose that the procedure rejects at least one true hypothesis. Let $k$ be the number of rejections, $c = p_{(k)}$, and $j \ge 1$ the number of true p-values that are at most $c$. The other $m_0 - j$ true hypotheses are among the $m - k$ that are not rejected, so $m_0 - j \le m - k$. Hence
$$ p^0_{(j)} \le c \le \frac{\alpha}{m - k + 1} \le \frac{\alpha}{m_0 - j + 1} \le \frac{j \alpha}{m_0} . $$
The last inequality holds because $j (m_0 - j + 1) - m_0 = (j - 1)(m_0 - j) \ge 0$. So the event of @eq:mltp-simes-true happens, and its chance is at most $\alpha$.

If Holm's procedure rejects $j$ hypotheses, then $p_{(j)} \le \frac{\alpha}{m - j + 1}$. So the largest index of the step-up procedure is at least $j$.
:::

In @ex:mltp-closure Hochberg's rule sees $0.04 \le 0.05$ first and rejects all three hypotheses. For the fifteen p-values of @eq:mltp-fifteen both rules keep three. But Holm's rule is valid under every dependence (@prop:hyt-holm), and Hochberg's is not.

## The worst dependence

How wrong can the test of Simes be if the p-values depend on each other? Let $s_m = 1 + \frac12 + \cdots + \frac1m$.

::: proposition prop:mltp-simes-worst (Simes under any dependence) {lean="none: not in Mathlib"}
1. Let $0 \le \alpha \le 1$, and let $p_1, \ldots, p_m$ be random variables on one space with $P(p_i \le t) \le t$ for all $t \in [0, 1]$. Then $P(p_{(k)} \le \frac{k \alpha}{m} \text{ for some } k) \le \alpha s_m$.
2. If $\alpha s_m \le 1$, then some joint law of $m$ uniform variables gives equality.
:::

::: proof
For $\alpha = 0$ both sides are $0$. Let $\alpha > 0$.

*Part 1.* Cut $[0, \alpha]$ into $m$ cells of the length $\frac{\alpha}{m}$, and give the $k$-th cell the weight $\frac1k$:
$$ g(p) = \frac1k \ \text{ for } \frac{(k - 1) \alpha}{m} < p \le \frac{k \alpha}{m} , \qquad g(p) = 0 \ \text{ for } p > \alpha , $$ {#eq:mltp-weight}
and $g(0) = 1$. Since $\frac1k = \sum_{j = k}^{m - 1} \frac{1}{j (j + 1)} + \frac1m$, we have
$$ g(p) = \sum_{j = 1}^{m - 1} \frac{1}{j (j + 1)} \, \mathbf{1} \Big\{ p \le \frac{j \alpha}{m} \Big\} + \frac1m \, \mathbf{1} \{p \le \alpha\} . $$
All coefficients are positive, so
$$ E \, g(p_i) \le \sum_{j = 1}^{m - 1} \frac{\alpha}{m (j + 1)} + \frac{\alpha}{m} = \frac{\alpha s_m}{m} . $$ {#eq:mltp-weight-mean}
If $p_{(k)} \le \frac{k \alpha}{m}$, then at least $k$ of the p-values have $g(p_i) \ge \frac1k$, and $\sum_i g(p_i) \ge 1$. So the chance is at most $E \sum_i g(p_i) \le \alpha s_m$.

*Part 2.* For $m = 1$ take one uniform variable. Let $m \ge 2$, so that $\alpha < 1$. Choose a random number $K$ with $P(K = k) = \frac{\alpha}{k}$ for $1 \le k \le m$ and $P(K = 0) = 1 - \alpha s_m$. Given $K = k$, choose $k$ of the $m$ indices, each set with the same chance. Give them independent uniform values in $\big( \frac{(k - 1) \alpha}{m}, \frac{k \alpha}{m} \big]$, and give the other indices independent uniform values in $(\alpha, 1)$. For $K = k \ge 1$ exactly $k$ values are at most $\frac{k \alpha}{m}$, so the event happens. For $K = 0$ it does not. So the event has the chance $\alpha s_m$.

Each $p_i$ is uniform: it lies in the $k$-th cell with the chance $\frac{\alpha}{k} \cdot \frac{k}{m} = \frac{\alpha}{m}$, the length of the cell. So it lies in $(\alpha, 1)$ with the chance $1 - \alpha$. In each of these intervals its law is uniform.
:::

Hommel showed in 1988 that this bound can be attained [@hommel1988]. For $m = 15$ we have $s_{15} = 3.3182$. With $\alpha = 0.05$ the chance can be as large as $0.166$. The sum grows only like $\ln m$.

::: check chk:mltp-simes
1. Compute the area of the region in @fig:mltp-simes for a general $\alpha$ and compare it with @thm:mltp-simes.
2. Do the tests of Bonferroni and Simes with $\alpha = 0.05$ reject for the p-values $0.012$, $0.02$, $0.024$, $0.3$, $0.5$, $0.9$?
3. Two uniform p-values are always equal. What is the chance of the event of Simes?
:::
