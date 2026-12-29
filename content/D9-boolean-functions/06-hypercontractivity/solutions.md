---
title: Solutions
---

## Check yourself

::: answer chk:hypc-opening

1. The values of $f$ are $2$, $0$, $0$ and $-2$. So $\mathbb{E}[f^2] = 2$, $\mathbb{E}[f^4] = 8$, and the ratio is $8/4 = 2$. With $n = 2$, $3 - 2/n = 2$ as well.
2. The inequality of Cauchy and Schwarz (@thm:cauchy-schwarz-expectation) for $f^2$ and the constant $1$ gives $\mathbb{E}[f^2 \cdot 1]^2 \le \mathbb{E}[f^4] \, \mathbb{E}[1]$, and $\mathbb{E}[1] = 1$.
3. On the fraction $2^{-40}$: the function is not $0$ only at the point $(1, \dots, 1)$. The indicator of one point is $\prod_i \frac{1 + x_i}{2}$, which has degree $40$. So @lem:dsen-nonzero gives only $2^{-40}$, and this is what happens.
:::

::: answer chk:hypc-bonami

1. Here $\sum_i a_i^2 = 9 + 1 + 4 + 25 = 39$ and $\sum_i a_i^4 = 81 + 1 + 16 + 625 = 723$. So $\mathbb{E}[\ell^4] = 3 \cdot 39^2 - 2 \cdot 723 = 4563 - 1446 = 3117$, below $3 \cdot 39^2 = 4563$.
2. The functions $g^3 h$ depend only on $x'$, and $x_n$ is independent of $x'$. So $\mathbb{E}[x_n g^3 h] = \mathbb{E}[x_n] \, \mathbb{E}[g^3 h] = 0$. Only the independence of $x_n$ from the pair $(g, h)$ counts.
3. The last step. With $C = 8$ the bound is $8^k (G^2 + (6/\sqrt{8}) G H + H^2/8)$, and $6/\sqrt{8} \approx 2.12 > 2$. For $G = 1$ and a small $H > 0$, $1 + 2.12 H + H^2/8 > (1 + H)^2 = 1 + 2H + H^2$. So the bound is not at most $8^k (G + H)^2$, and the induction does not close.
:::

::: answer chk:hypc-two-four

1. Here $\lVert T_\rho f \rVert_4^4 = 1 + 6 \rho^2 b^2 + \rho^4 b^4 = 1 + 2.16 b^2 + 0.1296 b^4$ and $\lVert f \rVert_2^4 = 1 + 2 b^2 + b^4$. The difference is $0.16 b^2 - 0.8704 b^4$. It is positive exactly when $b^2 < 0.16/0.8704$, that is, for $0 < b < 0.4287$.
2. The function $h$ depends only on $x'$, so $x_n h = \sum_{T} \hat{h}(T) \chi_{T \cup \{n\}}$ with $n \notin T$. The operator $T_\rho$ multiplies $\chi_{T \cup \{n\}}$ by $\rho^{\lvert T \rvert + 1}$. So $T_\rho (x_n h) = \rho x_n \sum_T \rho^{\lvert T \rvert} \hat{h}(T) \chi_T = \rho x_n T_\rho h$.
3. For $n = 2$, @ex:hypc-point gives $\lVert T_\rho f \rVert_2^2 = 3^{-2} = \frac{1}{9} \approx 0.111$ and $\lVert f \rVert_{4/3}^2 = (2^{-2})^{3/2} = \frac{1}{8} = 0.125$. So $\lVert T_\rho f \rVert_2 \le \lVert f \rVert_{4/3}$.
:::

::: answer chk:hypc-two-point

1. The values of $1 + x$ are $2$ and $0$, so $\lVert 1 + x \rVert_2 = \sqrt{(4 + 0)/2} = \sqrt{2} \approx 1.414$. By the binomial theorem, $\mathbb{E}[(1 + x/\sqrt{3})^4] = 1 + 6 \cdot \frac{1}{3} + \frac{1}{9} = \frac{28}{9}$, so $\lVert 1 + x/\sqrt{3} \rVert_4 = (28/9)^{1/4} \approx 1.328$.
2. $\rho^* = \sqrt{(3/2 - 1)/(3 - 1)} = \sqrt{1/4} = \frac{1}{2}$. Step 4 has $\rho_1 = \sqrt{1/2} \approx 0.7071$ and $\rho_2 = 1/\sqrt{2} \approx 0.7071$, and $\rho_2 \rho_1 = \frac{1}{2}$.
3. For $1 < r \le 2$ the four factors have the signs $r > 0$, $r - 1 > 0$, $r - 2 \le 0$ and $r - 3 < 0$. The product of the last two is at least $0$, so the product of all four is at least $0$.
:::

::: answer chk:hypc-tensor

1. In $r = q/p \ge 1$. Minkowski's inequality holds for the exponent $r \ge 1$; for $r < 1$ it is false in general.
2. On two bits, the noise operator of the last bit multiplies $\chi_{\{1, 2\}}$ by $\rho$, since the set contains $2$. The noise operator of the first bit multiplies the result by $\rho$ again. The result $\rho^2 \chi_{\{1, 2\}}$ is $T_\rho \chi_{\{1, 2\}}$.
3. The left side is $\mathbb{E}[1 \cdot 1] = 1$. Each norm of the constant $1$ is $\mathbb{E}[1]^{1/(1 + r)} = 1$, so the right side is $1$ too. So the inequality is an equality here, and no constant smaller than $1$ can stand on the right.
:::

::: answer chk:hypc-consequences

1. Part 1 with $q = 6$ gives $\lVert f \rVert_6 \le 5^{k/2} \lVert f \rVert_2 = 5$ for $k = 2$. So $\mathbb{E}[f^6] \le 5^6 = 15625$.
2. The two bits $1$ and $2$ are independent pairs, and $\Pr[x_i = 1, \ y_i = 1] = \frac{1}{2} \cdot \frac{1 + \rho}{2} = \frac{3}{8}$. So $\Pr[x \in A, \ y \in A] = (3/8)^2 = \frac{9}{64} \approx 0.1406$. With $\alpha = \frac{1}{4}$, the bound is $4^{-4/3} \approx 0.1575$.
3. The proof takes $\rho = k/(2L)$ with $L = \ln(1/\alpha)$. The bound on the stability needs $\rho \le 1$, that is, $L \ge k/2$, which is $\alpha \le e^{-k/2}$.
:::

::: answer chk:hypc-fkn

1. Put $Y = x_2 + \dots + x_{21}$, a sum of $20$ signs, so $Y$ is even. If $\lvert Y \rvert \le 8$, then $9 x_1 + Y$ has the sign of $x_1$, and $f = x_1$. If $\lvert Y \rvert \ge 10$, then $f = \operatorname{sgn} Y$. This sign is independent of $x_1$, so it differs from $x_1$ with probability $\frac{1}{2}$. The value $\lvert Y \rvert = 9$ does not occur.
2. Nothing new. For $\varepsilon = \frac{1}{10}$ the bound is $1.4 > 1$. Step 1 gives more: some $\pm x_i$ disagrees with $f$ with probability at most $\frac{1}{2}$.
3. The function $g = \ell^2 - 1$ has degree at most $2$, so the constant is $81$. The Boolean $f$ can have degree $n$, and then the lemma gives only $9^n$. For $f$ itself the lemma is trivial, by @pit:hypc-boolean. The proof needs a bound for a function that is small, and $g$ is small.
:::

::: answer chk:hypc-biased

1. With $p = 0.1$, $\sqrt{p (1 - p)} = 0.3$. So $\mathbb{E}[X^3] = 0.8/0.3 \approx 2.667$ and $\mathbb{E}[X^4] = 0.73/0.09 \approx 8.111$. The fourth moment is at most $9$, but $\mathbb{E}[X^3] \ne 0$, so part 2 does not apply. Part 1 applies with $\lambda = 0.1$ and gives $90^k$.
2. Twice. In $\mathbb{E}[F^2]$ the cross term is $2 \, \mathbb{E}[X_n] \, \mathbb{E}[g h] = 0$, so $\mathbb{E}[F^2] = G + H$. In $\mathbb{E}[F^4]$ the term $4 \, \mathbb{E}[X_n] \, \mathbb{E}[g^3 h]$ is $0$.
3. $\rho = 0.01^{1/4}/2 \approx 0.1581$. For $F$ of degree $k$, put $F_1 = T_{1/\rho} F$, so that $F = T_\rho F_1$ and $\lVert F_1 \rVert_2 \le \rho^{-k} \lVert F \rVert_2$. Then $\lVert F \rVert_4 \le \lVert F_1 \rVert_2 \le \rho^{-k} \lVert F \rVert_2$, and $\mathbb{E}[F^4] \le \rho^{-4k} \, \mathbb{E}[F^2]^2 = (16/\lambda)^k \, \mathbb{E}[F^2]^2 = 1600^k \, \mathbb{E}[F^2]^2$. This is worse than the bound $900^k$ of part 1 of @prop:hypc-biased.
:::

## Exercises

::: solution exr:hypc-one-bit
Since $x^2 = 1$, $(a + b x)^4 = a^4 + 6 a^2 b^2 + b^4 + x (4 a^3 b + 4 a b^3)$, and $\mathbb{E}[x] = 0$. So $\mathbb{E}[f^4] = a^4 + 6 a^2 b^2 + b^4$, and $\mathbb{E}[f^2] = a^2 + b^2$. Then
$$ 2 (a^2 + b^2)^2 - (a^4 + 6 a^2 b^2 + b^4) = a^4 - 2 a^2 b^2 + b^4 = (a^2 - b^2)^2 \ge 0 , $$
with equality exactly when $a^2 = b^2$. So on one bit the constant is $2$, attained by $1 + x$, while the lemma gives $9$ for $k = 1$.
:::

::: solution exr:hypc-degree-zero
For $k = 0$ the function $f$ is a constant $c$, and $\mathbb{E}[f^4] = c^4 = 9^0 \, \mathbb{E}[f^2]^2$. So the lemma holds with equality.

For $n = 1$ and $f = a + b x$, $h = D_1 f = b$ and $g = f - x h = a$. So $G = a^2$ and $H = b^2$. The fourth power has the mean $a^4 + 6 a^2 b^2 + b^4$, by @exr:hypc-one-bit. The proof uses three inequalities.

1. The inequality of Cauchy and Schwarz: $\mathbb{E}[g^2 h^2] = a^2 b^2 = \sqrt{\mathbb{E}[g^4] \, \mathbb{E}[h^4]}$. Here it is an equality, since $g$ and $h$ are constants.
2. The lemma for $0$ coordinates: $\mathbb{E}[g^4] = a^4 \le 9 G^2$ and $\mathbb{E}[h^4] = b^4 \le 9^0 H^2$. The first loses the factor $9$, since the proof uses $9^k$ for $g$ although $g$ is constant. The second is an equality.
3. The last step: $9 (G^2 + 2 G H + H^2/9) \le 9 (G + H)^2$. It loses $8 H^2 = 8 b^4$.

In total the proof gives $9 a^4 + 18 a^2 b^2 + b^4$ in place of $a^4 + 6 a^2 b^2 + b^4$.
:::

::: solution exr:hypc-largest-rho
By @thm:hypc-main with $p = 2$ and $q = 6$, the largest $\rho$ is $\sqrt{1/5} \approx 0.4472$. Part 2 of @thm:hypc-two-point shows that no larger $\rho$ works, already on one bit. For $(\frac{4}{3}, 4)$ it is $\sqrt{(1/3)/3} = \frac{1}{3}$.

For $p = 2$ and $\rho = \frac{1}{2}$ with $q \ge 2$, the condition is $\frac{1}{4} \le 1/(q - 1)$, that is, $q \le 5$. For $1 \le q < 2$, @prop:lsp-inclusions and the case $p = q = 2$ give $\lVert T_\rho f \rVert_q \le \lVert T_\rho f \rVert_2 \le \lVert f \rVert_2$. So all $q$ with $1 \le q \le 5$ are allowed.
:::

::: solution exr:hypc-indicator-norm
Since $1_A$ takes only the values $0$ and $1$, $1_A^p = 1_A$ for $p > 0$. So $\lVert 1_A \rVert_p = \mathbb{E}[1_A]^{1/p} = \alpha^{1/p}$. For $0 < \alpha < 1$, $\ln \alpha < 0$, and $\alpha^{1/p} = \exp(\ln \alpha / p)$ increases with $p$. For $\alpha = 1$ all the norms are $1$.
:::

::: solution exr:hypc-point-noise
By @ex:hypc-point, $f = \prod_i (1 + a_i x_i)$ and $T_\rho f = \prod_i (1 + \rho a_i x_i)$. The factor $i$ is $1 + \rho$ if $x_i = a_i$ and $1 - \rho$ otherwise, which gives the formula. The factors depend on distinct coordinates, so
$$ \mathbb{E}[(T_\rho f)^4] = \prod_{i=1}^n \mathbb{E}[(1 + \rho a_i x_i)^4] = (1 + 6 \rho^2 + \rho^4)^n , $$
by the computation of @exr:hypc-one-bit with $a = 1$ and $b = \rho a_i$. Also $\mathbb{E}[f^2] = 4^n \cdot 2^{-n} = 2^n$, so $\lVert f \rVert_2^4 = 4^n$. The inequality is $(1 + 6 \rho^2 + \rho^4)^n \le 4^n$, which holds exactly when $\rho^4 + 6 \rho^2 \le 3$, for every $n$.

The quadratic $u^2 + 6 u - 3$ in $u = \rho^2$ has the positive root $u = 2 \sqrt{3} - 3 \approx 0.464102$. So the largest $\rho$ is $\sqrt{2 \sqrt{3} - 3} \approx 0.681250$, larger than $1/\sqrt{3} \approx 0.5774$. This $f$ is not the function that decides $\rho^*$. The functions $1 + \varepsilon x$ with small $\varepsilon$ decide it, by part 2 of @thm:hypc-two-point. A program confirms the formula for $T_\rho f$ and the condition for $n \le 6$.
:::

::: solution exr:hypc-real-fkn
The coefficients are $\hat{f}(\{1\}) = \hat{f}(\{2\}) = 1/\sqrt{2}$, so $W^1[f] = \frac{1}{2} + \frac{1}{2} = 1$. The values are $\pm \sqrt{2}$ where $x_1 = x_2$ and $0$ where $x_1 \ne x_2$. No value is $\pm 1$, so $f(x) \ne s x_i$ at every point.

Three steps break down. In Step 1, $\Pr[f \ne x_1] + \Pr[f \ne -x_1] = 2$, not $1$. In Step 3, $\ell = f$ and $(\ell - f)(\ell + f) = 0$, but $g = f^2 - 1$ takes the values $\pm 1$, so $\mathbb{E}[g^2] = 1$ while $\eta = 0$. In Step 4, $\Pr[f \ne s x_i] = (1 - M)/2$ needs the values $\pm 1$; here $M = 1/\sqrt{2}$, and the probability is $1$, not $0.146$.
:::

::: solution exr:hypc-sixth
Part 1 of @prop:hypc-norms with $q = 6$ gives $\lVert f \rVert_6 \le 5^{k/2} \lVert f \rVert_2$. Raise both sides to the power $6$: $\mathbb{E}[f^6] \le 5^{3k} \, \mathbb{E}[f^2]^3 = 125^k \, \mathbb{E}[f^2]^3$.

Let $S = x_1 + \dots + x_n$. Expand $\mathbb{E}[S^6]$ as a sum over $6$-tuples $(i_1, \dots, i_6)$ of $\mathbb{E}[x_{i_1} \cdots x_{i_6}]$. The mean is $1$ if each index occurs an even number of times, and $0$ otherwise. There are three kinds of such tuples.

1. One index six times: $n$ tuples.
2. One index four times and another twice: $n (n - 1)$ ordered pairs of indices, and $\binom{6}{2} = 15$ choices of the two places: $15 n (n - 1)$ tuples.
3. Three distinct indices twice each: $\binom{n}{3}$ sets and $6!/(2!)^3 = 90$ orders: $15 n (n - 1)(n - 2)$ tuples.

The sum is $n + 15 n (n - 1)^2 = 15 n^3 - 30 n^2 + 16 n$. Divide by $n^3$: $\mathbb{E}[\ell^6] = 15 - 30/n + 16/n^2$. For $n = 2$ this is $15 - 15 + 4 = 4$, and indeed $\ell^6$ is $8$ on half of the points and $0$ on the other half. The values stay below $15$ for $n \ge 1$, far below the bound $125$. A program confirms the count for $n \le 12$.
:::

::: solution exr:hypc-two-sets
For $\rho = 0$ the points $x$ and $y$ are independent, and the probability is $\alpha \beta$. Let $0 < \rho \le 1$. The probability is $\mathbb{E}[1_A(x) 1_B(y)]$. Part 2 of @thm:hypc-main with $r = s = \rho$ applies, since $\rho^2 \le r s$. With @exr:hypc-indicator-norm,
$$ \Pr[x \in A, \ y \in B] \le \lVert 1_A \rVert_{1 + \rho} \, \lVert 1_B \rVert_{1 + \rho} = (\alpha \beta)^{1/(1 + \rho)} . $$

Let $\alpha, \beta > 0$. The bound is smaller than $\alpha$ exactly when $\beta^{1/(1 + \rho)} < \alpha^{\rho/(1 + \rho)}$, that is, when $\beta < \alpha^\rho$. In the same way it is smaller than $\beta$ exactly when $\alpha < \beta^\rho$. So it beats $\min(\alpha, \beta)$ exactly when $\beta < \alpha^\rho$ and $\alpha < \beta^\rho$. For $\alpha = \beta < 1$ and $\rho < 1$ this always holds. For $\rho = 1$ it never holds.
:::

::: solution exr:hypc-level-one-sharp
By @prop:nstb-stability, $\operatorname{Stab}_\rho[1_A] = \sum_S \rho^{\lvert S \rvert} \hat{1}_A(S)^2$. All the terms are at least $0$ for $\rho \ge 0$. Keep the terms with $\lvert S \rvert \le 1$: $\hat{1}_A(\emptyset) = \alpha$ gives $\alpha^2$, and the level $1$ gives $\rho W^1[1_A]$.

With @prop:hypc-small-set, for each $0 < \rho \le 1$,
$$ W^1[1_A] \le \frac{\alpha^{2/(1 + \rho)} - \alpha^2}{\rho} . $$
As $\rho \to 0^+$ the right side tends to the derivative of $\rho \mapsto \alpha^{2/(1 + \rho)} = \exp(2 \ln \alpha / (1 + \rho))$ at $\rho = 0$. This derivative is $\alpha^2 \cdot (-2 \ln \alpha) = 2 \alpha^2 \ln(1/\alpha)$. The bound holds for each $\rho$, so it holds in the limit.

@prop:hypc-level-k for $k = 1$ gives $2e \, \alpha^2 \ln(1/\alpha)$, larger by the factor $e$. It also needs $\alpha \le e^{-1/2}$, while this proof works for every $0 < \alpha < 1$. The proof of @prop:hypc-level-k puts the factor $\rho^k$ in front of the level $0$ too. So it does not subtract $\alpha^2$, and its bound grows without limit as $\rho \to 0$.
:::

::: solution exr:hypc-q-moments
Since $x_i^2 = 1$, $S^2 = n + 2 \sum_{i < j} x_i x_j$, which gives the formula for $Q_n$. So
$$ \mathbb{E}[Q_n^4] = \frac{\mathbb{E}[(S^2 - n)^4]}{16 \binom{n}{2}^2} , \qquad \Pr[S = n - 2j] = \binom{n}{j} 2^{-n} . $$
For $n = 3$: $S^2 - 3$ is $6$ with probability $\frac{1}{4}$ and $-2$ with probability $\frac{3}{4}$. So $\mathbb{E}[(S^2 - 3)^4] = 324 + 12 = 336$, and $\mathbb{E}[Q_3^4] = 336/144 = \frac{7}{3}$. The same sum for the other $n$ gives the table.

| $n$ | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|---|---|---|---|---|---|---|---|---|---|---|
| $\mathbb{E}[Q_n^4]$ | $\frac{7}{3}$ | $\frac{14}{3}$ | $\frac{32}{5}$ | $\frac{23}{3}$ | $\frac{181}{21}$ | $\frac{131}{14}$ | $\frac{179}{18}$ | $\frac{469}{45}$ | $\frac{119}{11}$ | $\frac{368}{33}$ |

The values grow from $2.33$ to $11.15$, far below $81$. The count of @exr:hypc-sixth, carried to $8$ factors, gives $\mathbb{E}[(S^2 - n)^4] = 60 n^4 - 312 n^3 + 524 n^2 - 272 n$. Divided by $4 n^2 (n - 1)^2$, this is
$$ \mathbb{E}[Q_n^4] = \frac{15 n^2 - 63 n + 68}{n (n - 1)} , $$
which tends to $15$. A program checks the table, both formulas and the values of $\mathbb{E}[S^8]$ by brute force for $n \le 12$.
:::

::: solution exr:hypc-nonzero
Let $Z = \{x : f(x) \ne 0\}$. Since $f^2 = f^2 1_Z$, the inequality of Cauchy and Schwarz gives
$$ \mathbb{E}[f^2]^2 = \mathbb{E}[f^2 1_Z]^2 \le \mathbb{E}[f^4] \, \Pr[Z] \le 9^k \, \mathbb{E}[f^2]^2 \, \Pr[Z] . $$
As $f \ne 0$, $\mathbb{E}[f^2] > 0$, and division gives $\Pr[Z] \ge 9^{-k}$. This is @cor:hypc-anticoncentration with $\theta = 0$. @lem:dsen-nonzero gives the better bound $2^{-k}$, which is sharp for $\prod_{i \le k} (1 + x_i)$. The proof here uses only the fourth moment. So with part 1 of @prop:hypc-biased it gives $\Pr[F \ne 0] \ge (\lambda/9)^k$ for the variables of @sec:hypc-biased as well.
:::

::: solution exr:hypc-triangles
Each term $x_{ij} x_{jk} x_{ik}$ is the character of the set of the three edges of the triangle. Distinct triangles have distinct sets of edges, so $f$ is a sum of $\binom{m}{3}$ distinct characters, each with the coefficient $1$. So $f$ has degree $3$, and Parseval's identity gives $\mathbb{E}[f^2] = \binom{m}{3}$.

@prop:hypc-tail with $k = 3$ applies for $t \ge (2e)^{3/2} \approx 12.7$, so for $t = 100$. It gives
$$ \Pr\Big[ \lvert f \rvert \ge 100 \binom{m}{3}^{1/2} \Big] \le \exp\Big( -\frac{3}{2e} \cdot 100^{2/3} \Big) = e^{-11.889} \approx 6.87 \cdot 10^{-6} . $$
The mean of $f$ is $0$, so the inequality of Chebyshev gives $1/100^2 = 10^{-4}$. The bound does not depend on $m$. For $\binom{m}{3} < 10^4$ the event is empty, since $\lvert f \rvert \le \binom{m}{3}$. A program checks $\mathbb{E}[f^2]$ and the degree for $m \le 5$.
:::

::: solution exr:hypc-duality
Write $T = T_\rho$. By @prop:nstb-noise-operator, $\mathbb{E}[g \cdot T f] = \sum_S \rho^{\lvert S \rvert} \hat{f}(S) \hat{g}(S) = \mathbb{E}[f \cdot T g]$ for all $f$ and $g$.

Assume the first bound, and let $g$ be given. If $T g = 0$, there is nothing to show. Otherwise take $f = T g / \lVert T g \rVert_2$, with $\lVert f \rVert_2 = 1$. By Hölder's inequality (@thm:lsp-holder),
$$ \lVert T g \rVert_2 = \mathbb{E}[f \cdot T g] = \mathbb{E}[g \cdot T f] \le \lVert g \rVert_{q'} \lVert T f \rVert_q \le \lVert g \rVert_{q'} . $$

Assume the second bound, and let $f$ be given. If $T f = 0$, there is nothing to show. Otherwise put $u = T f$ and $g = \operatorname{sgn}(u) \lvert u \rvert^{q - 1}$. Then $g u = \lvert u \rvert^q$ and $\lvert g \rvert^{q'} = \lvert u \rvert^q$, since $(q - 1) q' = q$. So $\lVert g \rVert_{q'} = \lVert u \rVert_q^{q - 1}$. With the inequality of Cauchy and Schwarz,
$$ \lVert u \rVert_q^q = \mathbb{E}[g \cdot T f] = \mathbb{E}[f \cdot T g] \le \lVert f \rVert_2 \lVert T g \rVert_2 \le \lVert f \rVert_2 \lVert u \rVert_q^{q - 1} . $$
Divide by $\lVert u \rVert_q^{q - 1} > 0$.

For $q = 3$, @thm:hypc-main gives the pair $(2, 3)$ for $\rho = 1/\sqrt{2}$, and $q' = \frac{3}{2}$. So $\lVert T_\rho g \rVert_2 \le \lVert g \rVert_{3/2}$ with $\rho = 1/\sqrt{2}$, which is @thm:hypc-main for $(\frac{3}{2}, 2)$ with the same $\rho^*$.
:::

::: solution exr:hypc-leave-set
By @prop:hypc-small-set, $\Pr[y \in A \mid x \in A] \le \alpha^{(1 - \rho)/(1 + \rho)}$. Here $x$ uniform in $A$ is the law of $x$ given $x \in A$. For $\rho = \frac{1}{2}$ the exponent is $\frac{1}{3}$, and the bound is $2^{-20/3} \approx 0.00984$.

The bound is at most $\frac{1}{2}$ exactly when $20 (1 - \rho)/(1 + \rho) \ge 1$, that is, when $\rho \le \frac{19}{21} \approx 0.905$. For $\rho = \frac{19}{21}$ each bit flips with probability $(1 - \rho)/2 = \frac{1}{21} \approx 0.048$. So a walk that changes about one bit in $21$ leaves $A$ with probability at least $\frac{1}{2}$.
:::

::: solution exr:hypc-unbounded
Put $\rho^* = \sqrt{(p - 1)/(q - 1)}$. By part 2 of @thm:hypc-two-point there is an $\varepsilon > 0$ with
$$ c = \frac{\lVert 1 + \rho \varepsilon x \rVert_q}{\lVert 1 + \varepsilon x \rVert_p} > 1 . $$
Let $f = \prod_{i \le n} (1 + \varepsilon x_i)$. Then $T_\rho f = \prod_{i \le n} (1 + \rho \varepsilon x_i)$, by @ex:hypc-point. For a product $\prod_i u_i(x_i)$ of functions of distinct coordinates, $\mathbb{E}[\prod_i \lvert u_i \rvert^r] = \prod_i \mathbb{E}[\lvert u_i \rvert^r]$, so the $r$-norm of the product is the product of the norms. So $\lVert T_\rho f \rVert_q / \lVert f \rVert_p = c^n$, which tends to infinity, and no $C$ works for all $n$.

For $p = 2$, $q = 4$, $\rho = 0.7$ and $\varepsilon = 0.2$: $\mathbb{E}[(1 + 0.14 x)^4] = 1 + 6 \cdot 0.0196 + 0.14^4 = 1.11798416$, so the numerator is $1.028274$. The denominator is $\sqrt{1.04} \approx 1.019804$. So $c \approx 1.008306$, $c^{100} \approx 2.287$ and $c^{1000} \approx 3911$. A program confirms these numbers.
:::

::: solution exr:hypc-three-k
If $f = 0$, both sides are $0$. Otherwise apply Hölder's inequality with the exponents $\frac{3}{2}$ and $3$ to $\lvert f \rvert^{2/3}$ and $\lvert f \rvert^{4/3}$:
$$ \mathbb{E}[f^2] \le \mathbb{E}[\lvert f \rvert]^{2/3} \, \mathbb{E}[f^4]^{1/3} \le \lVert f \rVert_1^{2/3} \, 9^{k/3} \, \mathbb{E}[f^2]^{2/3} . $$
The second step is @lem:hypc-bonami. Divide by $\mathbb{E}[f^2]^{2/3} > 0$ and raise to the power $3$: $\mathbb{E}[f^2] \le 9^k \lVert f \rVert_1^2$. Take square roots.

For $f = \prod_{i \le k} (1 + x_i)$, $f$ is $2^k$ at one point of $2^k$ and $0$ elsewhere, as a function of the first $k$ bits. So $\lVert f \rVert_1 = 1$ and $\lVert f \rVert_2 = (4^k/2^k)^{1/2} = 2^{k/2}$. The ratio is $2^{k/2} \approx 1.414^k$. So the best constant $c$ with $\lVert f \rVert_2 \le c^k \lVert f \rVert_1$ for all $k$ is at least $\sqrt{2}$. It is at most $e$, by part 3 of @prop:hypc-norms, which uses the full theorem.
:::

::: solution exr:hypc-reverse
*Part 1.* By definition $\binom{r}{2j} = r (r - 1) \prod_{i=2}^{2j-1} (r - i) / (2j)!$. The product has $2j - 2$ factors, an even number, so it equals $\prod_{i=2}^{2j-1} (i - r) = B_j(r)$. Also $r - 1 = -(1 - r)$. This gives the formula. For $j = 1$ the product is empty and $B_1 = 1$. Each factor $i - r$ has $i \ge 2 > r$, so $B_j(r) > 0$.

*Part 2.* If $b = 0$, both sides are $a$. Otherwise divide both sides by $a$ and put $\varepsilon = b/a$, with $0 < \lvert \varepsilon \rvert < 1$. Since $p > q$, $\rho < 1$, so $\lvert \rho \varepsilon \rvert < 1$. Both functions are positive, and the binomial series (@thm:binomial-series, and for real exponents Step 2 of the proof of @thm:hypc-two-point) converges absolutely. The odd terms have mean $0$, so
$$ \begin{aligned} \mathbb{E}[(1 + \varepsilon x)^p] &= 1 + \sum_{j \ge 1} \binom{p}{2j} \varepsilon^{2j} , \\ \mathbb{E}[(1 + \rho \varepsilon x)^q] &= 1 + t , \quad t = \sum_{j \ge 1} \binom{q}{2j} \rho^{2j} \varepsilon^{2j} . \end{aligned} $$
Here $1 + t > 0$. Since $\theta = p/q > 1$, the convex function $(1 + u)^\theta$ lies above its tangent at $0$ for $u \ge -1$. So
$$ \lVert 1 + \rho \varepsilon x \rVert_q^p = (1 + t)^{p/q} \ge 1 + \sum_{j \ge 1} \frac{p}{q} \binom{q}{2j} \rho^{2j} \varepsilon^{2j} . $$
It is enough to show $\frac{p}{q} \binom{q}{2j} \rho^{2j} \ge \binom{p}{2j}$ for each $j \ge 1$. Then the right side is at least $\lVert 1 + \varepsilon x \rVert_p^p$, and the $p$-th root, with $p > 0$, keeps the order.

By part 1 and $(1 - q) \rho^2 = 1 - p$,
$$ \begin{aligned} \frac{p}{q} \binom{q}{2j} \rho^{2j} &= -\frac{p (1 - q) \rho^{2j} B_j(q)}{(2j)!} = -\frac{p (1 - p) \rho^{2j - 2} B_j(q)}{(2j)!} , \\ \binom{p}{2j} &= -\frac{p (1 - p) B_j(p)}{(2j)!} . \end{aligned} $$
So the claim is $\rho^{2j - 2} B_j(q) \le B_j(p)$. For $j = 1$ both sides are $1$. For $j \ge 2$, write $\rho^{2j-2}$ as a product of $2j - 2$ factors $\sqrt{1 - p}/\sqrt{1 - q}$, one for each $i$ from $2$ to $2j - 1$. The claim becomes $\prod_i h_i(q) \le \prod_i h_i(p)$, with $h_i(r) = (i - r)/\sqrt{1 - r}$. Each $h_i$ is positive on $[0, 1)$, and
$$ h_i'(r) = \frac{(i - r) - 2 (1 - r)}{2 (1 - r)^{3/2}} = \frac{i - 2 + r}{2 (1 - r)^{3/2}} > 0 \qquad \text{for } i \ge 2 , \ 0 < r < 1 . $$
So $h_i(q) < h_i(p)$ for each $i$, since $q < p$, and the product of positive factors keeps the order.

*Part 3.* Let $0 \le \rho < 1$, and take $f = 1_A$, $g = 1_B$ and $r = s = -\rho$. Then $r, s \le 0$ and $\sqrt{r s} = \rho \le 1$. The exponent $1 + r = 1 - \rho$ is positive, and as in @exr:hypc-indicator-norm, $\lVert 1_A \rVert_{1 - \rho} = \alpha^{1/(1 - \rho)}$. So $\Pr[x \in A, \ y \in B] = \mathbb{E}[1_A(x) 1_B(y)] \ge (\alpha \beta)^{1/(1 - \rho)}$. A program checks part 1 exactly, and the termwise claim and the inequality of part 2 on a grid of $p$, $q$ and $\varepsilon$.
:::

::: solution exr:hypc-lean-one-bit
The two values of $a + b x$ are $a + b$ and $a - b$. Put $u = a^2$ and $v = b^2$. The left side is $u^2 + 6 u v + v^2$ and the right side is $9 (u + v)^2$, by @exr:hypc-one-bit. Their difference is $8 u^2 + 12 u v + 8 v^2 \ge 0$, a sum of products of squares. The tactic `nlinarith` finds it from the hints. Lean with Mathlib accepts this proof.

```lean
import Mathlib.Tactic

theorem bonami_one_bit (a b : ℝ) :
    ((a + b) ^ 4 + (a - b) ^ 4) / 2 ≤ 9 * (((a + b) ^ 2 + (a - b) ^ 2) / 2) ^ 2 := by
  nlinarith [sq_nonneg (a ^ 2 - b ^ 2), sq_nonneg (a * b), sq_nonneg a, sq_nonneg b,
    mul_nonneg (sq_nonneg a) (sq_nonneg b), pow_two_nonneg (a ^ 2), pow_two_nonneg (b ^ 2)]
```
:::
