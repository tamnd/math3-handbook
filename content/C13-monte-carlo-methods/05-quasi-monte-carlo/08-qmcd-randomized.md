---
title: Randomized quasi-Monte Carlo
---

A deterministic rule gives one number and no error estimate. The bounds of @sec:qmcd-koksma and @sec:qmcd-lattice hold, but they need $V_{HK}(f)$ or a norm of $f$, which we rarely know, and they are often far too large. In @sec:qmcd-halton the Halton bound for $12 D^*_{12}$ was more than ten times the true value. Randomization fixes this. We move the points at random so that each point is uniform, but we keep their structure. Then independent copies of the rule give an interval, as in Chapter 1.

## Random shifts

::: definition def:qmcd-random-shift (Random shift) {lean="none: not in Mathlib"}
Let $P = (x_0, \dots, x_{n-1})$ be points in $[0, 1)^d$ and let $\Delta$ be uniform on $[0, 1)^d$. The **random shift** of $P$ is the point set $P + \Delta = (\{x_0 + \Delta\}, \dots, \{x_{n-1} + \Delta\})$, and the shifted rule is $Q_n^\Delta(f) = \frac{1}{n} \sum_{i<n} f(\{x_i + \Delta\})$. More generally, a **randomized quasi-Monte Carlo** rule is a randomized rule of @def:mcin-randomized-rule with weights $1/n$. Its nodes are each uniform on $[0, 1)^d$, and they keep a structure of low discrepancy.
:::

The shift moves all points by the same vector on the torus, so it moves a lattice to a shifted copy of itself. The discrepancy may change, since boxes anchored at $0$ do not move with the points, but the dual lattice and the error formula stay. @exr:qmcd-shift-structure asks you to check this.

::: proposition prop:qmcd-random-shift (Shifted lattice rules) {lean="none: not in Mathlib"}
Let $f \in L^2([0, 1]^d)$, let $P$ be any point set and let $\Delta$ be uniform on $[0, 1)^d$.

1. Each point $\{x_i + \Delta\}$ is uniform on $[0, 1)^d$, so $\mathbb{E} \, Q_n^\Delta(f) = \pi(f)$.
2. If $P$ is a rank-1 lattice with dual lattice $L^\perp$, then $\operatorname{Var} Q_n^\Delta(f) = \sum_{h \in L^\perp \setminus 0} \lvert \hat{f}(h) \rvert^2$.
3. Let $\Delta_1, \dots, \Delta_q$ be independent and uniform, with $q \ge 2$, let $Q_k = Q_n^{\Delta_k}(f)$ and let $\bar{Q}$ be their mean. Then $\mathbb{E} \bar{Q} = \pi(f)$, and $\frac{1}{q(q-1)} \sum_{k=1}^q (Q_k - \bar{Q})^2$ has mean $\operatorname{Var} \bar{Q}$.
:::

::: proof
1. Fix $x \in [0, 1)^d$. The map $\Delta \mapsto \{x + \Delta\}$ is a translation of the torus, so it keeps the Lebesgue measure, and $\{x + \Delta\}$ is uniform. Hence each term of $Q_n^\Delta(f)$ has mean $\pi(f)$.

2. Let $g(\Delta) = Q_n^\Delta(f)$, a function in $L^2([0, 1]^d)$. With the substitution $y = \{x_k + \Delta\}$, which keeps the measure, its Fourier coefficients are

   $$ \hat{g}(h) = \frac{1}{n} \sum_{k<n} \int f(\{x_k + \Delta\}) e^{-2 \pi i h \cdot \Delta} \, d\Delta = \hat{f}(h) \, \frac{1}{n} \sum_{k<n} e^{2 \pi i h \cdot x_k} . $$

   By @prop:qmcd-character-sum the last factor is $1$ on $L^\perp$ and $0$ elsewhere. So $\hat{g}(0) = \hat{f}(0) = \pi(f)$, and by the theorem of Parseval, $\operatorname{Var} g(\Delta) = \sum_{h \ne 0} \lvert \hat{g}(h) \rvert^2 = \sum_{h \in L^\perp \setminus 0} \lvert \hat{f}(h) \rvert^2$.

3. The $Q_k$ are independent copies of $Q_n^\Delta(f)$, with mean $\pi(f)$ by part 1 and a variance $v$. So $\mathbb{E} \bar{Q} = \pi(f)$ and $\operatorname{Var} \bar{Q} = v/q$. Also $\sum_k (Q_k - \bar{Q})^2 = \sum_k (Q_k - \pi(f))^2 - q (\bar{Q} - \pi(f))^2$ has mean $q v - v = (q - 1) v$. Divide by $q(q - 1)$.
:::

Compare part 2 with crude Monte Carlo with $n$ points, whose variance is $\frac{1}{n} \sum_{h \ne 0} \lvert \hat{f}(h) \rvert^2$ by Parseval. The lattice drops all frequencies outside $L^\perp$, and pays the full weight $1$ on the frequencies in $L^\perp$. For a smooth $f$ and a good lattice, the dropped part is almost all of the variance.

## Ten shifts of a lattice

Take the function $h_5(x) = \prod_{j \le 5} e^{x_j}/(e - 1)$ of @eq:mcin-exp-product, with integral 1, and $n = 1021$. The program builds $z = (1, 374, 428, 453, 240)$ by the construction of @sec:qmcd-lattice with $\alpha = 1$ and $\gamma_j = 1/j^2$. It draws $q = 10$ shifts with the seed $(2026, 5)$. The ten estimates are

$$ \begin{aligned} &0.996353, \ 1.003269, \ 1.000241, \ 1.000452, \ 0.997650, \\ &0.997934, \ 1.001079, \ 1.002172, \ 0.998453, \ 0.998325 . \end{aligned} $$

Their mean is $\bar{Q} = 0.9995929$, and part 3 gives the standard error $6.95 \cdot 10^{-4}$. The interval of @thm:mcin-clt-interval with the normal quantile 1.96 is $[0.9982309, 1.0009550]$. It holds the true value; the error is $-4.07 \cdot 10^{-4}$. With only ten estimates the normal quantile is a rough guide, so treat the interval as approximate.

Crude Monte Carlo with the same work, $N = 10 \cdot 1021 = 10210$ points and the seed $(2026, 6)$, gives $1.004738$ with the standard error $6.87 \cdot 10^{-3}$. The ratio of the standard errors is $9.9$. To match the shifted lattice, Monte Carlo needs about $9.9^2 \approx 98$ times as many points. The function $h_5$ is not periodic, so the lattice does not reach its high order here, but it still wins by this factor.

@fig:qmcd-error-decay repeats the comparison for many $n$. The Halton and lattice errors fall at a rate close to $n^{-1}$, against $n^{-1/2}$ for Monte Carlo.

::: figure fig:qmcd-error-decay {fig=c13-qmcd-error-decay width=0.75}
Errors for $h_5$ against $n$, on log scales. Monte Carlo: the exact root mean square error $\sigma/\sqrt{n}$. Halton: the absolute error of the first $n$ Halton points. Lattice: the standard error of ten random shifts of the CBC rule for prime $n$. The dashed lines have slopes $-1/2$ and $-1$.
:::

## Scrambled nets

A random shift of a net is not a net in general: it moves the points across the borders of the elementary intervals. Owen [@owen1995] proposed a randomization that keeps the net property. We follow the description of [@dick2013, Section 2.10].

::: definition def:qmcd-scrambled-net (Scrambled net) {lean="none: not in Mathlib"}
Write each coordinate of a point $x \in [0, 1)^d$ in base $b$ as $x_j = \sum_{k \ge 1} x_{j,k} b^{-k}$. Owen's scrambling maps $x$ to $y$ with the digits

$$ y_{j,1} = \sigma_j(x_{j,1}) , \qquad y_{j,k} = \sigma_{j, x_{j,1} \dots x_{j,k-1}}(x_{j,k}) \ \ (k \ge 2) , $$

where the $\sigma$ are permutations of $\{0, \dots, b - 1\}$, independent and uniform. The same permutations act on all points. The image of a $(t, m, d)$-net in base $b$ is a **scrambled net**.
:::

So the first digit of each coordinate goes through one random permutation, the second digit through a permutation that depends on the first digit, and so on. In base 2 each permutation swaps the two halves of an interval or not. The first $k$ digits of $y_j$ depend only on the first $k$ digits of $x_j$, and they are a bijection of them. So the scrambling permutes the elementary intervals of each shape, and the scrambled net is again a $(t, m, d)$-net with probability 1 [@dick2013, Section 2.10]. Each scrambled point is uniform on $[0, 1)^d$ [@dick2013, Proposition 6.18], so the rule is unbiased, and independent scrambles give an error estimate, as in part 3 of @prop:qmcd-random-shift.

Take a $(0, m, d)$-net and the elementary intervals $[c b^{-m}, (c + 1) b^{-m})$ in one coordinate $j$, with $[0, 1)$ in the other coordinates. Each holds exactly one point. So a scrambled $(0, m, d)$-net is a Latin hypercube sample in the sense of Chapter 3, Section 3.6, with more strata. Owen notes that Latin hypercube sampling is a special case of scrambled net quadrature [@owen1997b].

The variance of a scrambled net has a full theory, due to Owen [@owen1997a; @owen1997b]. We state three results from the survey of Dick, Kuo and Sloan. Let $\sigma^2(f)$ be the variance of $f$ under $\pi$, let $n = b^m$, and let $\hat{Q}$ be the rule on a scrambled digital $(t, m, d)$-net in base $b$.

1. For every $f \in L^2$, $\operatorname{Var} \hat{Q} \le b^t \big( \frac{b + 1}{b - 1} \big)^d \sigma^2(f)/n$. This follows from [@dick2013, Theorem 6.22]. That theorem splits $\sigma^2(f)$ into parts with indices $\ell \in \mathbb{N}_0^d \setminus 0$ by a Walsh expansion, and bounds the variance by $b^t \big( \frac{b + 1}{b - 1} \big)^d / n$ times the sum of the parts with $\lvert \ell \rvert_1 > m - t$.
2. For every $f \in L^2$, $n \operatorname{Var} \hat{Q} \to 0$ as $m \to \infty$ [@dick2013, after Theorem 6.22]. So the scrambled net beats Monte Carlo for each square-integrable $f$ when $n$ is large.
3. If the mixed partial derivatives $\partial^u f$ are continuous for all $u \subseteq \{1, \dots, d\}$, then $\operatorname{Var} \hat{Q} \le C_f \, n^{-3} (\log n)^{d - 1}$, with a constant $C_f$ that depends on $f$, $b$, $t$ and $d$ [@dick2013, Theorem 6.25 with $\alpha = 1$]. So the root mean square error is $O(n^{-3/2} (\log n)^{(d-1)/2})$ [@owen1997a].

In base 2 the factor of item 1 is $2^t 3^d$. So for $d = 20$, the guarantee of item 1 lets the variance exceed the Monte Carlo variance by a factor of more than $3 \cdot 10^9$. Real integrands rarely come close to this bound. Owen's scrambling needs many permutations; cheaper versions with random matrices keep its main properties [@dick2013, Section 6.12].

## Partial differential equations with random coefficients

The dimension-free bound of @thm:qmcd-cbc matters most when $d$ is huge. A model problem is the equation $-\nabla \cdot (a(x, y) \nabla u(x, y)) = f(x)$ on a domain $D$, with $u = 0$ on the border, and the coefficient $a(x, y) = \bar{a}(x) + \sum_{j \ge 1} y_j \psi_j(x)$. The $y_j$ are independent and uniform on $[-1/2, 1/2]$, and we want the mean of a linear functional $G(u)$. Kuo, Schwab and Sloan [@kuo2012] truncate the sum to $s$ terms and use a randomly shifted lattice rule with weights chosen from the problem. They need conditions on $\bar{a}$ and the $\psi_j$, among them $\sum_j \lVert \psi_j \rVert_\infty^{2/3} < \infty$. Then the root mean square error of the lattice part is $O(n^{-1+\delta})$ for each $\delta > 0$, with a constant that does not depend on $s$ [@kuo2015, Section 1]. A multilevel version [@kuo2015] gets, in some cases, a total error of the same order at about the cost of one solve of the equation on the finest mesh.

::: check chk:qmcd-randomized

1. Why can we not estimate the error of one shifted lattice rule by the sample variance of its $n$ function values?
2. In the example, how many function values do the ten shifts use, and how many does the Monte Carlo run use?
3. Why does a random shift not keep the net property, while Owen's scrambling does?
:::
