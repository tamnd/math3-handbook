---
title: Thue's theorem
---

We now put the four steps together.

::: theorem thm:dsie-thue (Thue) {lean="none: Mathlib has no approximation theorem for algebraic numbers beyond Liouville's"}
Let $\alpha$ be a real algebraic number of degree $n \geq 3$, and let $\varepsilon > 0$. Then only finitely many fractions $p/q$ satisfy
$$ \left\lvert\alpha - \frac pq\right\rvert < \frac1{q^{\frac n2 + 1 + \varepsilon}} . $$ {#eq:dsie-thue}
:::

This is **Thue's theorem on approximation**. For $n = 2$ Liouville's bound is better. First we bound $P$ and its derivatives near $(\alpha, \alpha)$.

::: lemma lem:dsie-upper (The value is small) {lean="none: rests on the auxiliary polynomial of this chapter"}
Let $P$ and $c$ be as in @prop:dsie-thue-polynomial, and put
$$ C = c\,(2 + \lvert\alpha\rvert)^{2n} . $$ {#eq:dsie-big-c}
For real $x, y$ with $\lvert x - \alpha\rvert \leq 1$ and for $0 \leq j \leq m$ we have
$$ \lvert\partial_{j0}P(x, y)\rvert \leq C^m\bigl(\lvert x - \alpha\rvert^{m-j} + \lvert y - \alpha\rvert\bigr) . $$ {#eq:dsie-upper}
:::

::: proof
Let $R(x) = P(x, \alpha) = \sum_lr_lx^l$, so $\lvert r_l\rvert \leq c^m(1 + \lvert\alpha\rvert)$, and let $B = 2 + \lvert\alpha\rvert$. By @eq:dsie-split
$$ \partial_{j0}P(x, y) = \partial_{j0}R(x) - (y - \alpha)\,\partial_{j0}P_1(x) . $$
*The first part.* The Taylor coefficient of $R$ at $\alpha$ of order $i$ is $\sum_l\binom lir_l\alpha^{l-i}$, and it is $0$ for $i < m$. So
$$ \partial_{j0}R(x) = \sum_{i \geq m}\binom ij(x - \alpha)^{i-j}\sum_{l \geq i}\binom lir_l\alpha^{l-i} . $$
Use $\lvert x - \alpha\rvert^{i-j} \leq \lvert x - \alpha\rvert^{m-j}$, $\binom ij \leq 2^i$ and $\sum_i\binom li2^i\lvert\alpha\rvert^{l-i} = B^l$. As $B \geq 2$, we get the bound $\lvert x - \alpha\rvert^{m-j}c^m(1 + \lvert\alpha\rvert)\sum_{l \leq k}B^l \leq \lvert x - \alpha\rvert^{m-j}c^mB^{k+2}$.

*The second part.* Since $\lvert x\rvert \leq 1 + \lvert\alpha\rvert$, we have $\lvert\partial_{j0}P_1(x)\rvert \leq c^m\sum_{l \leq k}(1 + \lvert x\rvert)^l \leq c^mB^{k+1}$.

Finally $k + 2 \leq nm + 1 \leq 2nm$, so both factors are at most $c^mB^{2nm} = C^m$.
:::

## The order of the choices

Let $\tau = \frac n2 + 1 + \varepsilon$. It is enough to treat $\varepsilon \leq 1$, since a smaller $\varepsilon$ gives a weaker condition on $p/q$. The numbers are chosen in this order.

1. $\varepsilon$ is given. Put $\delta = \frac\varepsilon{2n}$, so $0 < \delta < 1$.
2. The constants $c = (8H)^{n/\delta}$ and $C = c\,(2 + \lvert\alpha\rvert)^{2n}$ depend on $\alpha$ and $\varepsilon$. So do the numbers $Q_0$ and $m_0$ with
$$ \log Q_0 = \frac4\varepsilon\bigl(3(\tau - 1)\log c + \log(2C)\bigr), \qquad m_0 = \Bigl\lfloor\frac{2\tau}\varepsilon\Bigr\rfloor + 1 . $$ {#eq:dsie-q-zero}
3. $p_1/q_1$ is a solution with $q_1 \geq Q_0$.
4. $p_2/q_2$ is a solution with $q_2 \geq q_1^{m_0}$.
5. $m$ is the integer with $q_1^m \leq q_2 < q_1^{m+1}$. So $m \geq m_0$.
6. $P$ is Thue's polynomial for this $m$, and $j$ comes from @lem:dsie-nonvanishing.

The polynomial comes last, since $m$ depends on both fractions. This works because $c$ does not depend on $m$. @fig:dsie-two-solutions shows the point at which we take the value.

::: figure fig:dsie-two-solutions {fig=t8-dsie-two-solutions width=0.8}
The point $(p_1/q_1, p_2/q_2) = (\frac54, \frac{63}{50})$ near $(\alpha, \alpha)$ for $\alpha = \sqrt[3]{2}$. The box is the set $\lvert x - \alpha\rvert \leq q_1^{-2.4}$, $\lvert y - \alpha\rvert \leq q_2^{-2.4}$. The vertical scale is enlarged $100$ times. The curve $P = 0$ for $P = 2x^3 + 2 - 3x^2y$ goes through the point.
:::

The next proposition is Thue's theorem in a precise form.

::: proposition prop:dsie-two-solutions (Two solutions exclude each other) {lean="none: rests on the auxiliary polynomial of this chapter"}
Let $\alpha$ be a real algebraic number of degree $n \geq 3$, let $0 < \varepsilon \leq 1$ and $\tau = \frac n2 + 1 + \varepsilon$. Let $Q_0$ and $m_0$ be the numbers in @eq:dsie-q-zero. If $p_1/q_1$ is a solution of @eq:dsie-thue with $q_1 \geq Q_0$, then every solution $p_2/q_2$ has $q_2 < q_1^{m_0}$.
:::

::: proof
Suppose that there are solutions with $q_1 \geq Q_0$ and $q_2 \geq q_1^{m_0}$, both in lowest terms. Choose $m$ and $P$ as in the list. Let $\theta = \frac{3\log c}{\log q_1}$ and $\gamma = \frac{\log(2C)}{\log q_1}$. By @eq:dsie-q-zero
$$ (\tau - 1)\theta + \gamma \leq \frac\varepsilon4 . $$ {#eq:dsie-small-parameters}
@lem:dsie-nonvanishing gives an integer $j \leq 1 + \theta m$ with $u = \partial_{j0}P(p_1/q_1, p_2/q_2) \neq 0$. We have $\tau - 1 \geq \frac32$, so $\theta \leq \frac16$. Since $m \geq m_0 \geq 2$, it follows that $j \leq m$.

*Lower bound.* The polynomial $\partial_{j0}P$ has integer coefficients, degree at most $k - j$ in $x$ and degree at most $1$ in $y$. So $q_1^{k-j}q_2u$ is an integer. It is not zero, and $\lvert u\rvert \geq q_1^{-(k-j)}q_2^{-1}$.

*Upper bound.* The first solution gives $\lvert p_1/q_1 - \alpha\rvert^{m-j} \leq q_1^{-\tau(m-j)}$. The second one gives $\lvert p_2/q_2 - \alpha\rvert < q_2^{-\tau} \leq q_1^{-\tau m} \leq q_1^{-\tau(m-j)}$. By @lem:dsie-upper we get $\lvert u\rvert \leq 2C^mq_1^{-\tau(m-j)}$.

*Together.* We use $q_2 < q_1^{m+1}$ and $2C^m \leq (2C)^m = q_1^{\gamma m}$. The two bounds give
$$ 1 \leq q_1^{k-j}\,q_2\,\lvert u\rvert < q_1^E, \qquad E = k - j + (m + 1) + \gamma m - \tau(m - j) . $$
Now insert $k \leq \frac n2(1 + \delta)m$, $j \leq 1 + \theta m$ and $\tau = \frac n2 + 1 + \varepsilon$:
$$ \begin{aligned} E &= k + m + 1 - \tau m + (\tau - 1)j + \gamma m \\ &\leq \Bigl(\frac n2(1 + \delta) + 1 - \tau + (\tau - 1)\theta + \gamma\Bigr)m + \tau \\ &= \Bigl(\frac{n\delta}2 - \varepsilon + (\tau - 1)\theta + \gamma\Bigr)m + \tau \\ &\leq \Bigl(\frac\varepsilon4 - \varepsilon + \frac\varepsilon4\Bigr)m + \tau = \tau - \frac\varepsilon2m < 0 , \end{aligned} $$ {#eq:dsie-chain}
because $m \geq m_0 > 2\tau/\varepsilon$. So $1 < q_1^E < 1$, a contradiction.
:::

::: proof (Proof of @thm:dsie-thue)
Let $\varepsilon \leq 1$. For each $q$ there are finitely many $p$ with @eq:dsie-thue. So it is enough to bound the denominators. If all solutions have $q < Q_0$, this is done. Otherwise take one solution $p_1/q_1$ with $q_1 \geq Q_0$. By @prop:dsie-two-solutions all others have $q < q_1^{m_0}$.
:::

The main terms of $E$ are $\frac n2m$ for the denominator in $x$, $m$ for $q_2$, and $-\tau m$ for the size. This is where $\frac n2 + 1$ comes from. The parameters $\delta$, $\theta$ and $\gamma$ make an error below $\varepsilon$.

::: example ex:dsie-constants (The size of the constants)
Let $\alpha = \sqrt[3]{2}$ and $\varepsilon = \frac1{10}$, so $\tau = 2.6$. Then $\delta = \frac1{60}$ and $c = 16^{180}$. We get $\log c = 499.06\ldots$, $\log C = 506.15\ldots$ and $m_0 = 53$. The number $Q_0$ is about $10^{50419}$. For $q_1 = Q_0$ and $m = 53$ the exact exponent $E$ is at most $-1.968$ for all allowed $j$, so the chain has little to spare.
:::

::: check chk:dsie-thue
1. Which of the numbers $\delta$, $c$, $Q_0$, $m$ depend on $p_1/q_1$ or on $p_2/q_2$?
2. In @eq:dsie-chain, what goes wrong for $\tau = \frac n2 + 1$?
3. Compute $m_0$ for $n = 4$ and $\varepsilon = \frac12$.
:::
