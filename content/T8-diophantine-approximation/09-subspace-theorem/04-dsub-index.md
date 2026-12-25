---
title: The auxiliary polynomial
---

Throughout, $L_1, \dots, L_n$ are independent forms with real algebraic coefficients, $K$ is the field of the coefficients, $d = [K : \mathbb{Q}]$, $c \in \mathbb{R}^n$ with $\sum c_i = 0$ and $\lvert c_i\rvert \leq 1$, and $0 < \delta \leq 1$.

## Index along hyperplanes

Let $X_h = (X_{h1}, \dots, X_{hn})$ for $h = 1, \dots, m$, and let $P$ be a polynomial in all $mn$ variables. It is *multihomogeneous of degree $r = (r_1, \dots, r_m)$* if it is homogeneous of degree $r_h$ in each block $X_h$. Let $S_h \subset \mathbb{R}^n$ be hyperplanes through $0$, and $w_h \notin S_h$. Expand
$$ P(s_1 + t_1w_1, \dots, s_m + t_mw_m) = \sum_jF_j(s)\,t_1^{j_1}\cdots t_m^{j_m} \qquad (s_h \in S_h) . $$ {#eq:dsub-expansion}

::: definition def:dsub-index-planes (Index along hyperplanes) {lean="none: Mathlib has no index of a polynomial"}
The *index* of $P \neq 0$ along $S = S_1 \times \dots \times S_m$ is the least weight $j_1/r_1 + \dots + j_m/r_m$ of a $j$ with $F_j \neq 0$ on $S$.
:::

The index does not depend on the $w_h$: replacing $w_h$ by $aw_h + s'_h$ with $a \neq 0$ and $s'_h \in S_h$ changes the expansion to the terms $F_j(s + ts')\,(at)^j$. For $n = 2$ the hyperplanes are lines, and the index is the index of Chapter 8 at a rational point (@def:drot-index).

## Counting

We write $P$ in the forms. The products $\prod_h\prod_iL_i(X_h)^{j_{hi}}$ with $\sum_ij_{hi} = r_h$ are a basis of the multihomogeneous polynomials of degree $r$, so
$$ P = \sum_Ja_J\prod_{h=1}^m\prod_{i=1}^nL_i(X_h)^{j_{hi}} , \qquad J = (j_{hi}) . $$ {#eq:dsub-in-forms}
Let $Q_1, \dots, Q_m \geq 1$, $E_h = r_h\log Q_h$, $\Lambda = \min_hE_h$, and assume $\beta_h = E_h/\Lambda \leq \rho$ for all $h$. Let $\beta = \sum\beta_h$, so $\beta \geq m$, and
$$ T_i(J) = \sum_{h=1}^m\beta_h\Bigl(\frac{j_{hi}}{r_h} - \frac1n\Bigr) . $$
If $\lvert L_i(x_h)\rvert \leq Q_h^{c_i}$ for all $h$ and $i$, then the term of $J$ at $(x_1, \dots, x_m)$ is at most $\prod_hQ_h^{\sum_ic_ij_{hi}} = \exp(\Lambda\sum_ic_iT_i(J))$, since $\sum_ic_i = 0$. Few $J$ have a large $\lvert T_i(J)\rvert$, by the general case of the bound in @lem:drot-counting.

::: lemma lem:dsub-hoeffding (Hoeffding's inequality) {lean="none: stated from the source, not proved here"}
Let $Y_1, \dots, Y_m$ be independent random variables with $\operatorname{E}Y_h = 0$ and values in $[a_h, b_h]$. Then for $t > 0$
$$ \operatorname{P}(Y_1 + \dots + Y_m \geq t) \leq \exp\Bigl(-\frac{2t^2}{\sum_h(b_h - a_h)^2}\Bigr) . $$
:::

This is Hoeffding's inequality [@hoeffding1963], a case of the [[azuma-hoeffding-inequality|inequality of Azuma and Hoeffding]], and we use it without proof. Now take $J$ at random, uniform over all $J$, so that the blocks are independent. For fixed $i$ the mean of $j_{hi}$ is $r_h/n$ by symmetry, and $Y_h = \beta_h(j_{hi}/r_h - \frac1n)$ has a range of length $\beta_h$. Since $\sum\beta_h^2 \leq \rho\beta$ and $\beta \geq m$, the lemma, applied to $Y_h$ and to $-Y_h$, gives for each form $L_i$
$$ \operatorname{P}(\lvert T_i(J)\rvert > \varepsilon\beta) \leq 2\exp(-2\varepsilon^2\beta^2/(\rho\beta)) \leq 2e^{-2\varepsilon^2m/\rho} . $$ {#eq:dsub-count}

## The polynomial

::: proposition prop:dsub-polynomial (The auxiliary polynomial) {lean="none: Mathlib has no Siegel lemma over a number field"}
Let $\varepsilon > 0$ and $4nd\,e^{-2\varepsilon^2m/\rho} \leq 1$. There is a number $C \geq 1$ that depends only on the forms, and a polynomial $P \neq 0$ with integer coefficients, multihomogeneous of degree $r$, such that

1. $a_J = 0$ for every $J$ with $\lvert T_i(J)\rvert > \varepsilon\beta$ for some $i$;
2. $H(P) \leq C^{r_1 + \dots + r_m}$ and $\lvert a_J\rvert \leq C^{r_1 + \dots + r_m}$ for all $J$.
:::

::: proof
The unknowns are the coefficients of $P$, one for each monomial. Their number is $N = \prod_h\binom{r_h + n - 1}{n - 1}$, which is also the number of $J$, and $N \leq 2^{n(r_1 + \dots + r_m)}$. The conditions are $a_J = 0$ for the bad $J$. By @eq:dsub-count there are at most $2e^{-2\varepsilon^2m/\rho}N$ of them for each of the $n$ forms, so at most $N/(2d)$ in all.

Let $\mu_{ki}$ be the entries of $M^{-1}$, and $b \geq 1$ an integer such that all $b\mu_{ki}$ are algebraic integers. The coefficient $a_J$ is the coefficient of $\prod Y_{hi}^{j_{hi}}$ in $P$ at $X_{hk} = \sum_i\mu_{ki}Y_{hi}$. A monomial of $P$ becomes a product of $\sum r_h$ sums of $n$ terms. So $b^{\sum r_h}a_J$ is a linear form in the coefficients of $P$, with coefficients in the ring of integers of $K$ whose conjugates are at most $A^{\sum r_h}$, where $A = nb\max\lvert\sigma(\mu_{ki})\rvert$ over all conjugates $\sigma$.

The system has $N$ unknowns and $M' \leq N/(2d)$ equations, so $dM' \leq N/2$ and $dM'/(N - dM') \leq 1$. Siegel's lemma over $K$ (@cor:dgsc-siegel-number-field) gives integer coefficients, not all $0$, with $H(P) \leq c_KNA^{\sum r_h} \leq (c_K2^nA)^{\sum r_h}$. The same expansion bounds every $\lvert a_J\rvert$ by $N\,(n\max\lvert\mu_{ki}\rvert)^{\sum r_h}H(P)$. Take $C$ as the larger of the two constants.
:::

## Vanishing on the planes

::: lemma lem:dsub-vanishing (The polynomial vanishes on the planes) {lean="none: Mathlib has no index of a polynomial"}
Let $\varepsilon = \delta/(4n)$, let $P$ be as in @prop:dsub-polynomial, and $\theta = \delta m/(8\rho)$. For each $h$ let $\lambda_{n-1}(Q_h) \leq Q_h^{-\delta}$ for the body $\Pi_c(Q_h)$, and let $S_h$ be the span of vectors $v_{h1}, \dots, v_{h,n-1}$ that attain the first $n - 1$ minima. There is a number $C'$, depending only on the forms, such that if $C' < Q_1 \leq Q_h$ for all $h$, then $P$ has an index of at least $\theta$ along $S_1 \times \dots \times S_m$.
:::

::: proof
For each $h$ choose a standard basis vector $w_h \notin S_h$. Put $X_h = \sum_ky_{hk}v_{hk} + t_hw_h$ in @eq:dsub-expansion. The result $G(y, t)$ has integer coefficients, and the coefficient of $t^j$ is $F_j$ in the coordinates $y$. We show that every coefficient of $G$ at $t^j$ with weight below $\theta$ is less than $1$, so it is $0$.

Write $L_i(X_h) = Q_h^{c_i}(\sum_ky_{hk}u_{hik} + t_hz_{hi})$. Then $\lvert u_{hik}\rvert \leq Q_h^{-\delta}$ by the choice of the $v_{hk}$, and $\lvert z_{hi}\rvert \leq A'Q_h$ with a constant $A'$, since $\lvert c_i\rvert \leq 1$. Expand the term of $J$ in @eq:dsub-in-forms. Its coefficient at $y^\mu t^j$ is at most
$$ (nA')^{\sum r_h}\exp\Bigl(\Lambda\sum_ic_iT_i(J)\Bigr)\prod_hQ_h^{-\delta r_h}\prod_hQ_h^{2j_h} . $$
The three factors after the first are at most $e^{\Lambda n\varepsilon\beta}$, $e^{-\Lambda\delta\beta}$ and $e^{2\Lambda\rho\theta}$, because $a_J \neq 0$ only for good $J$, $\sum_hE_h = \Lambda\beta$, and $\sum_hj_hE_h/r_h \leq \rho\Lambda\sum j_h/r_h < \rho\Lambda\theta$. Here $n\varepsilon\beta = \frac{\delta\beta}4$ and $2\rho\theta = \frac{\delta m}4 \leq \frac{\delta\beta}4$. So the product is at most $e^{-\Lambda\delta\beta/2} = \prod_hQ_h^{-\delta r_h/2}$.

There are $N \leq 2^{n\sum r_h}$ terms, and $\lvert a_J\rvert \leq C^{\sum r_h}$. So the coefficient of $G$ is at most $(2^nCnA')^{\sum r_h}\,Q_1^{-\delta\sum r_h/2}$. This is less than $1$ for $Q_1 > C' = (2^nCnA')^{2/\delta}$.
:::

::: check chk:dsub-index
1. For $n = 2$, $m = 1$ and $L_1 = x_1$, $L_2 = x_2$, which $J$ are bad for $\varepsilon = \frac14$ and $r_1 = 8$?
2. Why may the coefficient of $G$ be bounded by a power of $Q_1$, without the other $Q_h$?
3. Where does the proof of @lem:dsub-vanishing use $\lambda_{n-1}(Q_h) \leq Q_h^{-\delta}$, and not only $\lambda_1(Q_h) \leq Q_h^{-\delta}$?
:::
