---
title: What the proof does not say
---

An **effective bound** is a bound that a proof gives as a number, computable from the data, here $\alpha$ and $\varepsilon$. The numbers $c(\alpha)$, $Q_0$ and $m_0$ are effective. But @prop:dsie-two-solutions bounds the other solutions by $q_1^{m_0}$, where $q_1$ is the denominator of one large solution. The proof does not say how large $q_1$ is, or whether it exists. So no step computes a number that is larger than all denominators.

## Good fractions are far apart

The number of solutions is another matter. Two different fractions with small denominators cannot be close to each other. This is the **gap principle**.

::: lemma lem:dsie-gap (Gap principle) {lean="none: a short computation that we state for this chapter only"}
Let $\alpha$ be real and $\tau > 2$. Let $\frac pq \neq \frac{p'}{q'}$ be two solutions of @eq:dsie-tau in lowest terms, with $q \leq q'$. Then
$$ q' > \tfrac12q^{\tau-1} . $$ {#eq:dsie-gap}
:::

::: proof
The integer $pq' - p'q$ is not $0$. So
$$ \frac1{qq'} \leq \left\lvert\frac pq - \frac{p'}{q'}\right\rvert < \frac1{q^\tau} + \frac1{q'^\tau} \leq \frac2{q^\tau} . $$
Multiply by $\frac12q^\tau q'$.
:::

Since $\tau - 1 > 1$, the numbers $\log q$ of the large solutions grow at least geometrically, so @fig:dsie-gaps uses the scale $\log\log q$.

::: figure fig:dsie-gaps {fig=t8-dsie-gaps width=0.85}
The denominators $2 \leq q \leq 10^{12}$ of the solutions for $\tau = 2.2$ and $\alpha = \sqrt[3]{2}$, $\sqrt[3]{3}$, $\sqrt[3]{5}$, on a line with the scale $\log\log q$. A bar goes from $q$ to $\frac12q^{\tau-1}$ for $q > 32$; the first bars are so short that their points hide them. By @lem:dsie-gap the next solution lies beyond the bar.
:::

::: corollary cor:dsie-count (The number of solutions) {lean="none: rests on Thue's theorem"}
Let $\alpha$, $\varepsilon \leq 1$, $Q_0$ and $m_0$ be as in @prop:dsie-two-solutions. Then @eq:dsie-thue has at most
$$ 2Q_0 + 1 + \frac{\log m_0}{\log\frac32} $$ {#eq:dsie-count}
solutions in lowest terms.
:::

::: proof
For $q < Q_0$ the number $p$ is an integer in an open interval of length $2q^{1-\tau} \leq 2$. So there are at most two for each $q$, and at most $2Q_0$ solutions in all.

Now take the solutions with $q \geq Q_0$. We have $\tau - 1 \geq \frac32 + \varepsilon$, and $Q_0^\varepsilon \geq 2$ by @eq:dsie-q-zero. So for two of them with $q \leq q'$ the gap principle gives $q' > q^{3/2}$. Let $q_1 < q_2 < \dots$ be their denominators. Then $q_i \geq q_1^{(3/2)^{i-1}}$. By @prop:dsie-two-solutions $q_i < q_1^{m_0}$ for $i \geq 2$. Hence $(\frac32)^{i-1} < m_0$ for each $i$ that occurs, and there are at most $1 + \log m_0/\log\frac32$ of them.
:::

::: example ex:dsie-count (The cube root of 2 with the exponent 2.6)
By @ex:dsie-constants $m_0 = 53$, so there are at most $10$ solutions with $q \geq Q_0$. The gap principle also works below $Q_0$. For the solutions with $4 \leq q < Q_0$ let $u_i = \log_2q_i - \frac53$. Then $u_{i+1} > \frac85u_i$ and $u_1 \geq \frac13$, while $\log_2Q_0 < 167490$. This leaves at most $28$. For $q \leq 3$ there are the two solutions $\frac11$ and $\frac21$. The total is at most $40$. We know three, $\frac11$, $\frac21$ and $\frac54$, and our theorem does not exclude a fourth one with a thousand digits. An effective bound does: Bennett proved $\lvert\sqrt[3]{2} - p/q\rvert > \frac14q^{-5/2}$ [@bennett1997]. So each solution has $q < 4^{10}$, and a search among the convergents finds only these three.
:::

## What is known about the size

For $\sqrt[3]{2}$ and some other numbers other methods give effective bounds with an exponent below the degree (Chapter 10). Baker's theorem gives an effective exponent a little below $n$ for each $\alpha$ of degree $n \geq 3$. For a general $\alpha$ and every exponent above $\frac n2 + 1$, or every exponent above $2$, we know of no effective bound in the refereed literature (December 24, 2026). A preprint of December 11, 2026 claims an effective form of Vojta's height conjecture over number fields [@openai2026al]. It is not refereed. That it would also give a computable constant in Roth's theorem is our remark, and nothing in this book rests on it.

::: check chk:dsie-ineffective
1. A friend says: "Take $\varepsilon = \frac1{10}$, compute $Q_0$ and test all $q < Q_0$. Then you have all solutions." What is wrong?
2. Let $\tau = 3$ and let $\frac pq$ be a solution with $q = 1000$. Where can the next one be?
3. Is the bound $1/c(\alpha)$ for $q^{\tau - n}$ from Liouville's theorem effective?
:::
