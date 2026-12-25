---
title: Small values at good fractions
---

Step 2 of the plan compares two bounds for a derivative of $P$ at a rational point. The upper bound comes from the index at $(\alpha, \dots, \alpha)$ and the good fractions, the lower bound from the denominator. Liouville's proof is the smallest case: $m = 1$ and $P = f$.

## The balance of the degrees

A Taylor term has the factors $\lvert\alpha - p_h/q_h\rvert^{j_h} < q_h^{-(2+\varepsilon)j_h}$. If all $q_h^{d_h}$ are about equal to one number $Q$, then a term of weight $w$ is about $Q^{-(2+\varepsilon)w}$, and the denominator of a value is $\prod_hq_h^{d_h}$, about $Q^m$. So the degrees must be chosen with
$$ d_1\log q_1 \approx d_2\log q_2 \approx \dots \approx d_m\log q_m . $$ {#eq:drot-balance}
@fig:drot-degrees draws the products as rectangles of about equal area.

::: figure fig:drot-degrees {fig=t8-drot-degrees width=0.85}
Rectangles with the width $\log q_h$ and the height $d_h$ for $m = 4$. The areas $d_h\log q_h$ agree up to a factor $1 + \eta$. The dashed rectangle has the area $(1 + \eta)d_1\log q_1$.
:::

## The proposition

We fix $\alpha$ as before, with $c = 4(1 + H(f))$ from @prop:drot-polynomial, and we put $C_1 = 16c\max(1, \lvert\alpha\rvert)$. This number depends only on $\alpha$.

::: proposition prop:drot-index-at-fractions (Index at good fractions) {lean="none: for this chapter only"}
Let $P \in \mathbb{Z}[x_1, \dots, x_m]$ have degree at most $d_h$ in $x_h$, with $H(P) \leq c^{d_1+\dots+d_m}$ and an index of at least $t$ at $(\alpha, \dots, \alpha)$. Let $\varepsilon > 0$ and $\eta > 0$. Let $p_1/q_1, \dots, p_m/q_m$ be fractions with integers $p_h$ and $q_h \geq 1$ such that

1. $\lvert\alpha - p_h/q_h\rvert < q_h^{-2-\varepsilon}$ for each $h$;
2. $q_h \geq q_1$ and $q_1^{d_1} \leq q_h^{d_h} \leq q_1^{(1+\eta)d_1}$ for each $h$;
3. $q_1^\eta \geq C_1$.

Then the index of $P$ at $r = (p_1/q_1, \dots, p_m/q_m)$ with the same weights is at least $t - \frac{m(1 + \eta)^2}{2 + \varepsilon}$.
:::

::: proof
Let $Q = q_1^{d_1}$ and $D = d_1 + \dots + d_m$. Hypothesis 3 gives $q_1 \geq C_1 > 1$, so $Q > 1$. Let $J$ have a weight $w \leq t - \frac{m(1 + \eta)^2}{2 + \varepsilon}$. We show that $\partial_JP(r) = 0$. Then every nonzero Taylor coefficient at $r$ has a larger weight, and the claim follows. Let $R = \partial_JP$.

*The degrees.* By hypothesis 2, $d_h\log q_h \leq (1 + \eta)d_1\log q_1$ and $q_h \geq q_1$, so $d_h \leq (1 + \eta)d_1$ and $D \leq m(1 + \eta)d_1$. With hypothesis 3,
$$ C_1^D \leq C_1^{m(1+\eta)d_1} \leq q_1^{\eta m(1+\eta)d_1} = Q^{\eta m(1+\eta)} . $$ {#eq:drot-c-power}

*The upper bound.* Expand $R$ at $a = (\alpha, \dots, \alpha)$ by @eq:drot-taylor:
$$ R(r) = \sum_I\partial_IR(a)\,\prod_{h=1}^m\Bigl(\frac{p_h}{q_h} - \alpha\Bigr)^{i_h} . $$
The sum runs over the points $I$ of the box, at most $N \leq 2^D$ of them. By rule 3 of @prop:drot-index-rules, $\operatorname{ind}R \geq t - w$, so only the $I$ of weight at least $t - w$ give a nonzero term. For them, by hypotheses 1 and 2,
$$ \prod_h\Bigl\lvert\frac{p_h}{q_h} - \alpha\Bigr\rvert^{i_h} < \prod_hq_h^{-(2+\varepsilon)i_h} \leq \prod_hQ^{-(2+\varepsilon)i_h/d_h} \leq Q^{-(2+\varepsilon)(t-w)} , $$
since $q_h \geq Q^{1/d_h}$ and $t - w \geq 0$. The polynomial $\partial_IR = \partial_I\partial_JP$ has at most $2^D$ monomials, with coefficients of at most $4^DH(P) \leq (4c)^D$, by the second consequence of @eq:drot-divided-monomial used twice. Each monomial is at most $\max(1, \lvert\alpha\rvert)^D$ at $a$. So
$$ \lvert R(r)\rvert \leq 2^D \cdot 2^D(4c)^D\max(1, \lvert\alpha\rvert)^D\,Q^{-(2+\varepsilon)(t-w)} = C_1^DQ^{-(2+\varepsilon)(t-w)} . $$

*The lower bound.* The polynomial $R$ has integer coefficients and degree at most $d_h$ in $x_h$. So $q_1^{d_1}\cdots q_m^{d_m}R(r)$ is an integer. If $R(r) \neq 0$, then $\lvert R(r)\rvert \geq \prod_hq_h^{-d_h} \geq Q^{-m(1+\eta)}$ by hypothesis 2.

*The comparison.* If $R(r) \neq 0$, then at least one term of the Taylor sum is not $0$, so the upper bound is strict. The two bounds and @eq:drot-c-power give $Q^{-m(1+\eta)} < Q^{\eta m(1+\eta) - (2+\varepsilon)(t-w)}$. As $Q > 1$, this says $(2 + \varepsilon)(t - w) < m(1 + \eta) + \eta m(1 + \eta) = m(1 + \eta)^2$, against the choice of $w$. So $R(r) = 0$.
:::

## What the proposition gives

Put the auxiliary polynomial into it. If $t = (\frac12 - \eta)m$, the index at $r$ is at least
$$ m\Bigl(\frac12 - \eta - \frac{(1 + \eta)^2}{2 + \varepsilon}\Bigr) . $$ {#eq:drot-gamma}
For small $\eta$ the bracket is about $\frac12 - \frac1{2+\varepsilon} = \frac\varepsilon{2(2 + \varepsilon)} > 0$. So the index at the rational point is at least a fixed positive multiple of $m$. The exponent $2$ is where the bracket changes its sign. A fraction with the exponent $\tau$ turns each unit of index into a factor $Q^{-\tau}$, the index at $(\alpha, \dots, \alpha)$ is about $\frac m2$, and the denominator costs $Q^m$. The two meet at $\tau\frac m2 = m$, which is $\tau = 2$.

::: check chk:drot-small-value
1. Take $m = 1$ and $P = f$. Why is $f(p/q) \neq 0$, and what does the lower bound of the proof say?
2. Let $m = 3$, $q_1 = 10$, $d_1 = 12$. Which $d_2$ and $d_3$ satisfy hypothesis 2 with $\eta = \frac16$ for $q_2 = 10^4$ and $q_3 = 10^{12}$?
3. Find the bracket of @eq:drot-gamma for $\varepsilon = 1$ and $\eta = \frac1{12}$.
:::
