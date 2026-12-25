---
title: Solutions
---

## Check yourself

::: answer chk:dgsc-opening
1. The values are $e^{2\pi ik\sqrt2}$ with $k \in \mathbb{Z}$. For $k = 0$ the value is $1$. For $k \neq 0$ it is transcendental by @prop:dgsc-logarithms.
2. Yes, because $\sqrt3 \neq 0, 1$ is algebraic, and $1/\sqrt3$ is algebraic and irrational. But $8^{\log_23} = 27$. Here the exponent is transcendental, and the theorem does not apply.
3. Yes. The base $i$ is algebraic and not $0$ or $1$, and $\sqrt[3]{2}$ is algebraic and irrational. The theorem speaks about all values.
:::

::: answer chk:dgsc-sizes
1. The conjugates are $\pm\sqrt2/6$, so the house is $\sqrt2/6 = 0.23570\ldots$ The number $m\sqrt2/6$ is a root of $x^2 - m^2/18$. So $18$ must divide $m^2$, and the least such $m$ is $6$.
2. Here $d = 2$, the denominator is $1$ and the house is $(1 + \sqrt2)^{10} = 6725.99985\ldots$ The bound is $1/\operatorname{house}(x)$, and $x = (\sqrt2 - 1)^{10}$ is equal to it. The inequality is an equality for the smaller conjugate of a unit of degree two.
3. The product is $1$, with the denominator $1$. The denominators of $\sqrt2$ and $\sqrt2/2$ are $1$ and $2$. So the product of the denominators is $2$. Only divisibility holds.
:::

::: answer chk:dgsc-siegel
1. There is a solution with $\lvert x\rvert_\infty \leq (3 \cdot 100)^{1/2} = 17.3\ldots$, so with coordinates at most $17$ in absolute value.
2. The solution is a difference of two points of the box. In the first box its coordinates are at most $B$, and in the second one they are only at most $2B$.
3. We have $S = \begin{pmatrix} 1 & \sqrt2 \\ 1 & -\sqrt2 \end{pmatrix}$, and $S^{-1}$ has the rows $(\frac12, \frac12)$ and $(\frac{1}{2\sqrt2}, -\frac{1}{2\sqrt2})$. The sums of the absolute values are $1$ and $\frac{1}{\sqrt2}$. So $c_0 = 1$, $W = \sqrt2$ and $c_K = 2\sqrt2$.
:::

::: answer chk:dgsc-real
1. The degrees are $2$, $1$ and $0$, so $D = 3 + 2 + 1 = 6$. There are at most $5$ real zeros with multiplicity.
2. In @lem:dgsc-nonzero. The count of zeros is for real functions with real exponents $j\log\alpha$, and for real points $s + t\beta$.
3. Then $L = S^2$ and $T_1S = S^2$. The gain $L/2$ and the cost $eT_1R\lvert\log\alpha\rvert$ have the same order $S^2$, and the constants of the costs can be larger than $\frac12$.
:::

::: answer chk:dgsc-gelfond
1. $m = 6$, $q = 36$, $n = 108$. There are $mn = 648$ equations and $q^2 = 1296$ unknowns.
2. The coefficients must be in a number field, so that we can multiply by a denominator and use @cor:dgsc-siegel-number-field. The number $\lambda$ is transcendental.
3. The exponents $a + \frac b2$ are equal for $(1, 3)$ and $(2, 1)$, and also for $(2, 3)$ and $(3, 1)$. The values are $\frac52$ and $\frac72$.
:::

::: answer chk:dgsc-proof
1. In the upper bound. There all $m$ points must be zeros of order at least $r$, so that the function $T$ is entire.
2. The factor $r^{-mr/2}$ comes from the distance $mr/q$, which grows with $r$. On a fixed circle each quotient is bounded by a constant, and we would get only $C^{-r}$. This does not win against $r!$.
3. The lower bound has the exponent $0$ and the upper bound has $-\frac12$. For $d = 1$ the number $\beta$ is in $\mathbb{Q}$, and this is excluded by the hypothesis.
:::

::: answer chk:dgsc-consequences
1. $\log_49 = \log3/\log2$ is irrational by unique factorization, so it is transcendental. $\log_927 = \frac32$ is not.
2. Take $\lambda = i\pi$ and $\beta = -i\sqrt3$. Then $\beta\lambda = \pi\sqrt3$, and $\beta$ is algebraic and not rational.
3. The angles are $\frac\pi4$, $\frac\pi4$ and $\frac\pi2$. All quotients are rational.
:::

::: answer chk:dgsc-six
1. The number $\pi$ is irrational. Take $x = (1, \pi)$ and $y = (\log2, \log3, \log5)$. The numbers $2, 3, 5$ are algebraic, so one of the other three is not.
2. Since $t$ is irrational and $2^t$ is an integer, at least one of $3^t$ and $5^t$ is transcendental. The theorem does not say which one.
3. The six numbers are $2, 4, 8, 3, 9, 27$, and all are integers. The $y_j$ are multiples of $\log2$, so they are linearly dependent over $\mathbb{Q}$.
:::

## Exercises

::: solution exr:dgsc-i-to-i
The logarithms of $i$ are $\lambda = i\pi(\frac12 + 2k)$ with $k \in \mathbb{Z}$. So the values of $i^i$ are $e^{i\lambda} = e^{-\pi(\frac12 + 2k)}$, and these are real. The value for $k = 0$ is $0.20787\ldots$ The base $i$ is algebraic and not $0$ or $1$, and the exponent $i$ is algebraic and not rational. So all values are transcendental by @thm:dgsc-main.
:::

::: solution exr:dgsc-house-sum
The conjugates of $\sqrt2 + \sqrt3$ are $\pm\sqrt2 \pm \sqrt3$ with all four choices of signs, so the house is $\sqrt2 + \sqrt3$. The second number is $1$, with the house $1$.

For the inequality write $x = (x + y) + (-y)$. The conjugates of $-y$ are the negatives of the conjugates of $y$, so $\operatorname{house}(-y) = \operatorname{house}(y)$. By @lem:dgsc-sizes, $\operatorname{house}(x) \leq \operatorname{house}(x + y) + \operatorname{house}(y)$.
:::

::: solution exr:dgsc-siegel-sharp
The numbers $A$ and $A - 1$ are coprime. From $Ax_1 = (A-1)x_2$ it follows that $A$ divides $x_2$. If $x_2 = 0$, then $x_1 = 0$. So for $x \neq 0$ we have $\lvert x_2\rvert \geq A$. The solution $(A - 1, A)$ has $\lvert x\rvert_\infty = A$. The lemma with $N = 2$ and $M = 1$ gives the bound $2A$. So for these equations it is right up to the factor $2$.
:::

::: solution exr:dgsc-tower
For positive bases and real exponents $(u^v)^w = u^{vw}$. So the number is $\sqrt2^{\,2} = 2$. There is no contradiction. The base $\sqrt2^{\sqrt2}$ is transcendental, so the hypothesis of the theorem is false. The computation shows that a power of a transcendental number with an irrational algebraic exponent can be algebraic.
:::

::: solution exr:dgsc-log-elementary
If $\log3/\log2 = p/q$ with positive integers, then $3^q = 2^p$. The left side is odd and the right side is even.

Let $\log a/\log b = p/q$ with $p, q \geq 1$ coprime. Then $a^q = b^p$. For each prime $\ell$ let $u$ and $v$ be the exponents of $\ell$ in $a$ and $b$. We have $qu = pv$, so $p$ divides $u$ and $q$ divides $v$, and $u/p = v/q$. Hence $a = g^p$ and $b = g^q$ with one integer $g \geq 2$. Conversely, such numbers give $p/q$. So the quotient is rational exactly if $a$ and $b$ are powers of one integer. In all other cases it is transcendental by @cor:dgsc-quotient.
:::

::: solution exr:dgsc-two-logarithms
Suppose that $\beta_1\lambda_1 + \beta_2\lambda_2 = 0$ with algebraic $\beta_1, \beta_2$ that are not both zero. Both $\lambda_i$ are nonzero, because they are linearly independent. So both $\beta_i$ are nonzero, and $\lambda_1/\lambda_2 = -\beta_2/\beta_1$ is algebraic. By @cor:dgsc-quotient it is rational. Then $\lambda_1$ and $\lambda_2$ are linearly dependent over $\mathbb{Q}$, a contradiction.

For the converse let $\lambda \neq 0$ with $e^\lambda$ algebraic, and let $\beta$ be algebraic and irrational. Suppose that $e^{\beta\lambda}$ is algebraic. The logarithms $\lambda_1 = \beta\lambda$ and $\lambda_2 = \lambda$ are linearly independent over $\mathbb{Q}$, because $\beta \notin \mathbb{Q}$. But $\lambda_1 - \beta\lambda_2 = 0$ is a relation with algebraic coefficients. This contradicts the statement. So the form with logarithms of @prop:dgsc-logarithms is true, and this is equivalent to the theorem.
:::

::: solution exr:dgsc-integer-triangle
Let $\theta = \pi p/q$ and $\zeta = e^{i\theta}$. Then $\zeta^{2q} = 1$, so $\zeta$ and $\zeta^{-1}$ are algebraic integers, and $2\cos\theta = \zeta + \zeta^{-1}$ is an algebraic integer. By the law of cosines it is rational. So it is a rational integer (@prop:nfld-fractions). Since $0 < \theta < \pi$, we have $-2 < 2\cos\theta < 2$. So $\cos\theta$ is $\frac12$, $0$ or $-\frac12$, and the angle is $60$, $90$ or $120$ degrees. All three occur: in the triangles with the sides $1, 1, 1$, then $3, 4, 5$, and $3, 5, 7$ with $9 + 25 - 49 = -15 = 2 \cdot 3 \cdot 5 \cdot (-\frac12)$.
:::

::: solution exr:dgsc-three-terms
The function has three constant polynomials, so $D = 3$ in @lem:dgsc-real-zeros. There are at most two real zeros with multiplicity. At $x = 0$ the value is $1 - 2 + 1 = 0$, and at $x = 1$ it is $3 - 4 + 1 = 0$. So the zeros are $0$ and $1$, and both are simple.

For $x + 1 - 2^x$ the polynomials are $x + 1$ and $-1$. So $D = 2 + 1 = 3$, and there are at most two zeros. Again $0$ and $1$ are zeros.
:::

::: solution exr:dgsc-siegel-minkowski
Renumber the unknowns so that $D$ belongs to the last $M$ columns. Put $c = \lvert D\rvert^{1/(N-M)} \geq 1$. Consider the $N$ linear forms $x_1, \dots, x_{N-M}$ and $\sum_ja_{ij}x_j$ for $1 \leq i \leq M$. The matrix has the block form $\begin{pmatrix} I & 0 \\ * & B \end{pmatrix}$ with $\det B = D$, so its determinant is $D$. The product of the bounds $c, \dots, c, 1, \dots, 1$ is $c^{N-M} = \lvert D\rvert$. By @prop:geon-linear-forms there is $x \in \mathbb{Z}^N$, $x \neq 0$, with $\lvert x_j\rvert \leq c$ for $j \leq N - M$ and $\lvert\sum_ja_{ij}x_j\rvert < 1$ for all $i$. The last numbers are integers, so they are zero. Hence $x$ is a solution.

It remains to estimate the last $M$ coordinates. Cramer's rule gives each of them as $\sum_{j \leq N-M}e_jx_j$, where $e_j$ is up to a sign a quotient of two minors with the denominator $D$. The minor $D$ has the largest absolute value, so $\lvert e_j\rvert \leq 1$. So these coordinates are at most $(N - M)c$ in absolute value.

By the formula for the determinant $\lvert D\rvert \leq M!A^M$. So the bound has the same exponent $M/(N - M)$ of $A$ as @lem:dgsc-siegel.
:::

::: solution exr:dgsc-gaussian
Write $x_j = u_j + iv_j$ with integers $u_j, v_j$, and $a_{ij} = r_{ij} + is_{ij}$. The equation number $i$ is equivalent to the two equations
$$ \sum_j(r_{ij}u_j - s_{ij}v_j) = 0, \qquad \sum_j(s_{ij}u_j + r_{ij}v_j) = 0 . $$
These are $2M$ equations in $2N$ unknowns. The coefficients are at most $A$ in absolute value. @lem:dgsc-siegel gives a nonzero solution with $\lvert u_j\rvert, \lvert v_j\rvert \leq (2NA)^{2M/(2N-2M)}$. Hence $\lvert x_j\rvert = \sqrt{u_j^2 + v_j^2} \leq \sqrt2(2NA)^{M/(N-M)}$.
:::

::: solution exr:dgsc-ramanujan
Take $\lambda = i\pi$ and $\beta = -i\sqrt{163}$. Then $e^\lambda = -1$ and $\beta\lambda = \pi\sqrt{163}$. The number $\beta$ is algebraic and not rational. By @prop:dgsc-logarithms the number $e^{\pi\sqrt{163}}$ is transcendental.

Its distance from the integer $262537412640768744$ is about $7.5 \cdot 10^{-13}$. If the computation has a proved error bound, this shows that the number is not an integer. It does not exclude a fraction with a large denominator or an algebraic number of higher degree. Such numbers are dense, so no finite number of digits excludes them. (The small distance has a reason in the theory of complex multiplication, and it needs methods outside this volume.)
:::

::: solution exr:dgsc-beta-rational
In @prop:dgsc-real-case the first false step is at the beginning. The points $s + \frac t2$ are not distinct for $S \geq 3$, for example $0 + \frac22 = 1 + \frac02$. So two columns of the determinant are equal, $\Delta = 0$, and Liouville's inequality does not apply. For $S = 2$ the four points are still distinct, but the proof needs large $S$.

In the proof of @thm:dgsc-main the function $R$ exists. But the exponents $a + \frac b2$ are not distinct, so @lem:dgsc-first-order is false. For example $\eta_{13} = 1$ and $\eta_{21} = -1$ with all other coefficients $0$ gives $R = 0$. Then there is no order $r$ and no number $\rho \neq 0$.
:::

::: solution exr:dgsc-rational-power
Take $u = \sqrt2$ and $v = 2\log_23$. Then $u^v = 2^{\log_23} = 3$. The number $\sqrt2$ is irrational, and $\log_23 = \log3/\log2$ is irrational by @exr:dgsc-log-elementary. So $v$ is irrational.

If $u$ and $v$ were both algebraic, then $u \neq 0, 1$, and $v$ is irrational. So $u^v$ would be transcendental by @thm:dgsc-main. Hence $u$ and $v$ cannot both be algebraic.
:::

::: solution exr:dgsc-integer-power
Since $2^t > 0$, the solutions are $t = \log_2N$ for the integers $N \geq 1$. If $t = p/q$ in lowest terms with $q \geq 1$, then $N^q = 2^p$. So $N = 2^j$ is a power of two with $jq = p$, and then $t = j$ is an integer. If $N$ is not a power of two, then $t$ is irrational. It is a quotient of two logarithms, so it is transcendental by @cor:dgsc-quotient. No $t$ is algebraic and irrational.
:::

::: hint exr:dgsc-derivatives
For part 1 write the row of $f(z) = \sum_na_nz^n$ in the form $\sum_na_nz^nv_n$ with vectors $v_n$ that do not depend on the row.
:::

::: solution exr:dgsc-derivatives
(1) Let $f_\nu(z) = \sum_na_{\nu n}z^n$. Then
$$ z^kf_\nu^{(k)}(z\xi_\mu) = \sum_{n \geq k}a_{\nu n}\,n(n-1)\cdots(n-k+1)\,\xi_\mu^{n-k}z^n . $$
So row $\nu$ is $\sum_na_{\nu n}z^nv_n$. The vector $v_n$ has the entries $n(n-1)\cdots(n-k+1)\xi_\mu^{n-k}$ (zero for $k > n$), and it does not depend on $\nu$. By linearity in the rows the coefficient of $z^m$ in $\Psi$ is a sum of numbers $a_{1n_1} \cdots a_{Ln_L}\det(v_{n_1}, \dots, v_{n_L})$ with $n_1 + \dots + n_L = m$. If two of the $n_\nu$ are equal, the determinant is zero. Otherwise $m \geq L(L-1)/2$. Also $\Psi(1) = \Delta$, so @cor:cif-maximum-boundary bounds $\Delta$ as before.

(2) If $\Delta = 0$, then some combination $F = \sum c_{ij}x^i\alpha^{jx}$ with coefficients that are not all zero has $F^{(k)}(\xi_\mu) = 0$ for all $\mu$ and all $k < K$. So $F$ has at least $nK = L$ real zeros with multiplicity. By @lem:dgsc-real-zeros it has at most $T_0T_1 - 1 = L - 1$.

(3) For $T_0 = 1$ the functions are $\alpha^{jx}$, and the derivative of order $k$ is $j^k(\log\alpha)^k\alpha^{jx}$. The factor $(\log\alpha)^k$ is the same in the whole column, so we can take it out. The rest $j^k\alpha^{jx}$ is algebraic at $x = s + t\beta$ if $\alpha^\beta$ is. For $T_0 \geq 2$ and $k \geq 1$ the entry for $i = 1$ is $j^k(\log\alpha)^kx\alpha^{jx} + kj^{k-1}(\log\alpha)^{k-1}\alpha^{jx}$. For $j \geq 1$ it has two different powers of $\log\alpha$. After division by $(\log\alpha)^k$ the transcendental number $1/\log\alpha$ is left. So only $T_0 = 1$ works. With $T_0 = 1$ one uses two exponents, as in the function of Gelfond.
:::

::: hint exr:dgsc-six-proof
Take $q = 4n^3$ and $N = 2n^2$, and let $F$ vanish at the points with $1 \leq k_1, k_2, k_3 \leq N$. Let $M$ be the largest integer such that $F$ vanishes at all points with $1 \leq k_i \leq M$. Look at a nonzero value with $\max k_i = M + 1$. The maximum principle on a circle of radius $8YM$, where $Y = \lvert y_1\rvert + \lvert y_2\rvert + \lvert y_3\rvert$, gives a factor $2^{-M^3}$.
:::

::: solution exr:dgsc-six-proof
Suppose that the six numbers $e^{x_iy_j}$ are in a number field $K \subset \mathbb{C}$ of degree $d$. The letters $C_1, C_2, \dots$ are constants at least $1$ that depend on the $x_i$, the $y_j$ and $K$ only. For $k = (k_1, k_2, k_3)$ let $z_k = k_1y_1 + k_2y_2 + k_3y_3$. These points are distinct for distinct integer vectors $k$.

*The auxiliary function.* For $n \geq 1$ let $q = 4n^3$ and $N = 2n^2$. Then $q^2 = 16n^6 = 2N^3$. We look for $p_{ab} \in \mathcal{O}_K$, $0 \leq a, b < q$, not all zero, such that $F(z) = \sum p_{ab}e^{(ax_1 + bx_2)z}$ is zero at all $z_k$ with $1 \leq k_i \leq N$. We have
$$ F(z_k) = \sum_{a,b}p_{ab}\prod_{j=1}^3(e^{x_1y_j})^{ak_j}(e^{x_2y_j})^{bk_j} . $$
These are $N^3$ equations in $2N^3$ unknowns. If $c \geq 1$ is a common denominator of the six numbers, then $c^{6qN}$ makes the coefficients algebraic integers, and their house is at most $C_1^{qN}$. By @cor:dgsc-siegel-number-field with the exponent $1$ there is a solution with $\operatorname{house}(p_{ab}) \leq C_2^{qN}$.

*The function is not zero everywhere.* The numbers $ax_1 + bx_2$ are distinct, because $x_1$ and $x_2$ are linearly independent. If $F = 0$, then all derivatives at $0$ are zero, and the argument of @lem:dgsc-first-order shows that all $p_{ab}$ are zero.

*The first value that is not zero.* Fix $n$. We claim that $F(z_k) \neq 0$ for some $k$ with all $k_i \geq 1$. Suppose not. Let $w \in \mathbb{C}$, and let $M$ be an integer with $YM \geq \lvert w\rvert$, where $Y = \sum\lvert y_j\rvert$. The function $F(z)\prod_k\frac{w - z_k}{z - z_k}$, with the product over $1 \leq k_i \leq M$, is entire, and its value at $w$ is $F(w)$. On $\lvert z\rvert = 5YM$ each of the $M^3$ quotients is at most $\frac{2YM}{4YM} = \frac12$ in absolute value. (If $w$ is one of the $z_k$, then $F(w) = 0$ anyway.) So $\lvert F(w)\rvert \leq 2^{-M^3}\max_{\lvert z\rvert = 5YM}\lvert F(z)\rvert \leq 2^{-M^3}B^M$, with a number $B$ that depends on $F$ but not on $M$. For $M \to \infty$ we get $F(w) = 0$ for each $w$, a contradiction.

So there is a largest $M \geq N$ such that $F(z_k) = 0$ for all $k$ with $1 \leq k_i \leq M$. There is $k'$ with $\max k_i' = M + 1$, all $k_i' \geq 1$ and $\xi = F(z_{k'}) \neq 0$.

*Small.* We have $\lvert z_{k'}\rvert \leq Y(M+1) \leq 2YM$. On the circle $\lvert z\rvert = 8YM$ the quotients $\frac{z_{k'} - z_k}{z - z_k}$ are at most $\frac{3YM}{7YM} < \frac12$. So
$$ \lvert\xi\rvert \leq 2^{-M^3}\max_{\lvert z\rvert = 8YM}\lvert F(z)\rvert \leq 2^{-M^3} \cdot q^2C_2^{qN}e^{8YMq(\lvert x_1\rvert + \lvert x_2\rvert)} \leq 2^{-M^3}C_3^{qM} . $$

*Large.* The number $c^{6q(M+1)}\xi$ is an algebraic integer, and $\operatorname{house}(\xi) \leq q^2C_2^{qN}C_4^{q(M+1)} \leq C_5^{qM}$. By @lem:dgsc-liouville, $\lvert\xi\rvert \geq C_6^{-qM}$.

*The contradiction.* We get $2^{M^3} \leq (C_3C_6)^{qM}$. Since $q^2 = 2N^3 \leq 2M^3$, we have $qM \leq \sqrt2M^{5/2}$. So $M^{1/2} \leq \sqrt2\log(C_3C_6)/\log2$. But $M \geq N = 2n^2$, and $n$ was arbitrary. This is a contradiction for large $n$.
:::

::: hint exr:dgsc-lower-bound
Let $\theta = \log2/\log3$. Compare the determinants of the numbers $(s + t\theta)^i3^{js}2^{jt}$ and $(s + t\beta)^i3^{js}2^{jt}$. The first one is an interpolation determinant for the functions $x^i3^{jx}$, and the second one is in $\mathbb{Q}(\beta)$. For the choice of the points show that no nonzero polynomial $\sum c_{ij}X^iY^j$ is zero at all points $(s + t\beta, 3^s2^t)$ of a large box.
:::

::: solution exr:dgsc-lower-bound
Let $\theta = \log2/\log3$, $\varepsilon = \lvert\beta - \theta\rvert$ and $h = \log H > 1$. If $\varepsilon \geq 1$, there is nothing to show. So let $\varepsilon < 1$, and then $\lvert\beta\rvert < 2$. The letters $C_1, C_2, \dots$ are constants at least $1$ that depend on $d$ only. Let $\kappa \geq 2$ be an integer, chosen at the end as a function of $d$, and let
$$ g = \lceil h\rceil, \quad T_0 = \kappa^3g, \quad T_1 = \kappa g, \quad L = T_0T_1 = \kappa^4g^2, \quad S_1 = \kappa g, \quad S_2 = \kappa^2g, \quad S = 2\kappa^2g . $$

*Step 1: a determinant that is not zero.* For $0 \leq s, t < S$ consider the column of the $L$ numbers $(s + t\beta)^i3^{js}2^{jt}$ with $0 \leq i < T_0$ and $0 \leq j < T_1$. We claim that these columns span the space of dimension $L$. If not, then there is a polynomial $P(X, Y) = \sum_jP_j(X)Y^j \neq 0$ with $\deg P_j < T_0$ and $j < T_1$ that is zero at all points $(s + t\beta, 3^s2^t)$.

Let $J$ be the set of the $j$ with $P_j \neq 0$. The numbers $3^s2^t$ with $0 \leq s, t < S_1$ are distinct, and there are $S_1^2 \geq T_1 \geq \lvert J\rvert$ of them. Choose $\lvert J\rvert$ pairs $(s_\nu, t_\nu)$, and put $x_\nu = s_\nu + t_\nu\beta$ and $y_\nu = 3^{s_\nu}2^{t_\nu}$. Consider the polynomial
$$ A(X) = \det\bigl(P_j(X + x_\nu)y_\nu^j\bigr)_{\nu,\,j \in J} . $$
Its degree is at most $\lvert J\rvert(T_0 - 1) < L$. The coefficient of the highest possible power is the product of the leading coefficients of the $P_j$ times $\det(y_\nu^j)$. This determinant is not zero. If it were, then a function $\sum_{j \in J}c_je^{jx}$ with coefficients that are not all zero would have the $\lvert J\rvert$ distinct real zeros $\log y_\nu$, against @lem:dgsc-real-zeros. So $A \neq 0$.

Now take $s', t'$ with $0 \leq s', t' < S_2$. We have $s_\nu + s' < S$ and $t_\nu + t' < S$. So for $x' = s' + t'\beta$ and $y' = 3^{s'}2^{t'}$ we get $\sum_{j \in J}P_j(x' + x_\nu)y_\nu^jy'^j = 0$ for all $\nu$. The numbers $y'^j$ are not zero, so the columns of the matrix are linearly dependent, and $A(x') = 0$. The $S_2^2 = L$ numbers $x'$ are distinct because $\beta$ is irrational. So $A$ has more zeros than its degree, a contradiction.

Hence there are $L$ pairs $(s, t)$ for which the determinant $\Delta_\beta$ of the numbers $(s + t\beta)^i3^{js}2^{jt}$ is not zero. Let $\Delta_\theta$ be the determinant for the same pairs with $\theta$ in place of $\beta$.

*Step 2: $\Delta_\beta$ is not too small.* Let $a \leq H$ be the leading coefficient of the minimal polynomial. Then $a\beta$ is an algebraic integer, so $a^{LT_0}\Delta_\beta$ is one. A root of the polynomial has absolute value at most $1 + H$. So each conjugate of $s + t\beta$ is at most $S(2 + H) \leq 2SH$ in absolute value, and $\operatorname{house}(\Delta_\beta) \leq L^L(2SH)^{T_0L}6^{T_1SL}$. With $E_1 = T_0(h + \log S) + T_1S + \log L$, @lem:dgsc-liouville gives
$$ \log\lvert\Delta_\beta\rvert \geq -C_1LE_1 . $$

*Step 3: $\Delta_\theta$ is small.* We have $3^\theta = 2$, so $3^{js}2^{jt} = 3^{j(s + t\theta)}$. So $\Delta_\theta$ is the interpolation determinant of the functions $x^i3^{jx}$ at the points $s + t\theta$, which are at most $2S$ in absolute value. @lem:dgsc-small with $E = e$ and $R = 2S$ gives
$$ \log\lvert\Delta_\theta\rvert \leq -\frac{L(L-1)}{2} + C_2LE_1 . $$

*Step 4: the difference.* We have $\lvert s + t\beta\rvert \leq 3S$ and $\lvert s + t\theta\rvert \leq 3S$. So two entries at the same place differ by at most $\varepsilon ST_0(3S)^{T_0-1}6^{T_1S} \leq \varepsilon T_0(3S)^{T_0}6^{T_1S}$. In the difference of two products of $L$ entries we change one factor after the other. There are $L!$ products, so
$$ \lvert\Delta_\beta - \Delta_\theta\rvert \leq \varepsilon \cdot L! \cdot L \cdot T_0\bigl((3S)^{T_0}6^{T_1S}\bigr)^L \leq \varepsilon e^{C_3LE_1} . $$

*Step 5: the choice of $\kappa$.* We have $h \leq g$, $T_0h/L \leq 1/\kappa$ and $T_1S/L = 2/\kappa$. Also $T_0\log S/L = \log(2\kappa^2g)/(\kappa g)$ and $\log L/L$ are small for large $\kappa$, uniformly in $g \geq 1$. So for a suitable $\kappa$, which depends on $d$ only, $(C_1 + C_2 + C_3)E_1 \leq L/16$, and $L \geq 16$. Then
$$ \lvert\Delta_\beta\rvert \geq e^{-L^2/16}, \qquad \lvert\Delta_\theta\rvert \leq e^{-L^2/2 + L/2 + L^2/16} \leq e^{-L^2/4} \leq \tfrac12e^{-L^2/16} . $$
So $\varepsilon e^{L^2/16} \geq \lvert\Delta_\beta - \Delta_\theta\rvert \geq \frac12e^{-L^2/16}$, and $\varepsilon \geq \frac12e^{-L^2/8} \geq e^{-L^2}$. Here $L^2 = \kappa^8g^4 \leq \kappa^8(2h)^4$. So $\varepsilon \geq \exp(-16\kappa^8(\log H)^4)$.

All constants can be computed, so the bound is effective. The better bound $H^{-C}$ has the exponent $1$ in place of $4$. It is a case of a theorem of Baker for algebraic coefficients [@baker1975b, Chapter 3]. Chapter 6 states the theorem for integer coefficients.
:::

::: solution exr:dgsc-lean
We write the equation as a matrix with one row and use the lemma of Mathlib with $m = 1$.

```lean
import Mathlib.NumberTheory.SiegelsLemma

open Matrix
open scoped Matrix.Norms.Elementwise

example {n : ℕ} (hn : 2 ≤ n) (a : Fin n → ℤ) :
    ∃ x : Fin n → ℤ, x ≠ 0 ∧ ∑ j, a j * x j = 0 ∧
      ‖x‖ ≤ (n * max 1 ‖a‖) ^ ((1 : ℝ) / (n - 1)) := by
  have hA : ‖replicateRow (Fin 1) a‖ = ‖a‖ := norm_replicateRow a
  obtain ⟨x, hx, h0, hb⟩ :=
    Int.Matrix.exists_ne_zero_int_vec_norm_le (replicateRow (Fin 1) a)
      (by rw [Fintype.card_fin, Fintype.card_fin]; omega) (by rw [Fintype.card_fin]; omega)
  refine ⟨x, hx, congrFun h0 0, ?_⟩
  rw [hA, Fintype.card_fin, Fintype.card_fin, Nat.cast_one] at hb
  exact hb
```

The line `hA` says that the norm of a matrix with one row is the norm of the row. The lemma of Mathlib asks for fewer equations than unknowns and for at least one equation, and `omega` proves both.
:::
