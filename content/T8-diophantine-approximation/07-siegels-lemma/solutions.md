---
title: Solutions
---

## Check yourself

::: answer chk:dsie-opening
1. The error is $\frac{29}{23} - \sqrt[3]{2} = 9.485 \cdot 10^{-4}$, and $\log(1/(9.485 \cdot 10^{-4}))/\log 23 = 2.22$.
2. The values of $\frac9{s+1} + s$ for $s = 0, 1, 2, 3$ are $9$, $5.5$, $5$ and $5.25$, and they grow from $s = 3$ on. So $s = 2$ gives the minimum. The five exponents are $9$, $5.5$, $5$, $\sqrt{18} = 4.243\ldots$ and $2$.
3. You need the constant $c(\alpha)$. A solution has $q < c(\alpha)^{-1/(\tau - n)}$, and for each such $q$ you test the integers $p$ near $q\alpha$.
:::

::: answer chk:dsie-siegel
1. The row $(6, 10, 15)$ has the length $\sqrt{361} = 19$, and the greatest common divisor of $6$, $10$ and $15$ is $D = 1$. So the covolume is $19$. For $6x + 10y = 0$ it is $\sqrt{136}/2 = \sqrt{34}$, the length of the basis vector $(5, -3)$.
2. We have $\frac{2^r}{V_r} = 1$, $\frac4\pi$, $\frac6\pi$ and $\frac{32}{\pi^2}$ for $r = 1, 2, 3, 4$. So $c(5) = \frac{32}{\pi^2} = 3.242\ldots$, from $r = 4$.
3. If the rank is smaller than $M$, then all minors are $0$, so $D$ is not defined and $\det(AA^{\mathsf T}) = 0$. The kernel then has a dimension larger than $N - M$. One must first remove the dependent rows.
:::

::: answer chk:dsie-index
1. For $d = (1, 1)$ both terms have the weight $3$, so the index is $3$. For $d = (2, 1)$ the weights are $\frac22 + 1 = 2$ and $3$, so the index is $2$.
2. At $(1, 2)$ the polynomial is its own Taylor expansion with the one term at $(2, 5)$, so the index is $\frac24 + \frac5{10} = 1$. At $(1, 1)$ the factor $(y - 2)^5$ has the value $-1$, so the term $-(x - 1)^2$ occurs, and the index is $\frac24 = \frac12$.
3. Let $\operatorname{ind}P < \operatorname{ind}Q$. A coefficient of $P$ of the weight $\operatorname{ind}P$ is not zero, and the coefficient of $Q$ at the same place is zero. So $P + Q$ has a nonzero coefficient of the weight $\operatorname{ind}P$, and $\operatorname{ind}(P + Q) \leq \operatorname{ind}P$. Rule 1 gives the other inequality.
:::

::: answer chk:dsie-polynomial
1. $k = \lfloor 2 \cdot \frac65 \cdot 10\rfloor = 24$. There are $2 \cdot 25 = 50$ unknowns and $4 \cdot 10 = 40$ equations. The exponent is $M/(N - M) = 40/10 = 4$.
2. It is the pair $P_0 = f^m$, $P_1 = 0$. It does not contain $y$, so it is a polynomial in one variable of degree $nm$, and we are back at Liouville's exponent. In the proof it is excluded by property 4, since $P_0$ and $P_1$ are dependent.
3. With $P_0 = g_0 + g_1x$ and $P_1 = h_0 + h_1x$ we need $g_0 + (g_1 - h_0)\alpha - h_1\alpha^2 = 0$. So $g_0 = h_1 = 0$ and $g_1 = h_0$, and up to a factor $P = x - y$.
:::

::: answer chk:dsie-wronskian
1. $W = (x^4 + 4x)6x^2 - (4x^3 + 4)(2x^3 + 2) = -2x^6 + 8x^3 - 8 = -2(x^3 - 2)^2$.
2. In Gauss's lemma: $q_1x - p_1$ is primitive only if $p_1$ and $q_1$ have no common factor. Otherwise $(q_1x - p_1)^t$ need not divide $W$ in $\mathbb{Z}[x]$.
3. Then $\frac{3\log c}{\log q_1} \leq \frac1{10}$, so $j \leq 1 + 10 = 11$.
:::

::: answer chk:dsie-thue
1. The numbers $\delta$, $c$ and $Q_0$ depend only on $\alpha$ and $\varepsilon$. The number $m$ depends on both $q_1$ and $q_2$.
2. Then $\varepsilon = 0$, and the coefficient of $m$ is $\frac{n\delta}2 + (\tau - 1)\theta + \gamma > 0$. So the upper bound for $E$ is not negative for large $m$, and there is no contradiction.
3. $\tau = 3.5$ and $m_0 = \lfloor 14\rfloor + 1 = 15$.
:::

::: answer chk:dsie-ineffective
1. The test finds the solutions with $q < Q_0$. There can be solutions with $q \geq Q_0$, and the proof bounds them only by $q_1^{m_0}$, where $q_1$ is unknown.
2. By @lem:dsie-gap the next one has $q' > \frac12 \cdot 1000^2 = 500000$.
3. Yes. The number $c(\alpha)$ is computed from $n$, $H(f)$ and $\lvert\alpha\rvert$.
:::

::: answer chk:dsie-more
1. $\tau > \frac93 + 2 = 5$.
2. $V_2(t)$ is the area of a triangle with legs $t$, so $V_2(t) = \frac{t^2}2$. In the same way $V_3(t) = \frac{t^3}6$, the volume of a corner of the cube.
3. We need $\frac{400}{12m} < \frac13$, that is, $m > 100$. So $m \geq 101$.
:::

## Exercises

::: solution exr:dsie-exponents-four
Liouville gives $4$ and Thue gives $3$. The values of $\frac4{s+1} + s$ for $s = 0, 1, 2, 3$ are $4$, $3$, $\frac{10}3$ and $4$, so Siegel's minimum is $3$, and only $s = 1$ gives it. Dyson's exponent is $\sqrt8 = 2.828\ldots$, and Roth's is $2$.
:::

::: solution exr:dsie-one-equation
The vectors $b_1 = (1, -2, 1)$ and $b_2 = (3, 1, -2)$ are solutions. Their scalar products are $b_1 \cdot b_1 = 6$, $b_2 \cdot b_2 = 14$ and $b_1 \cdot b_2 = -1$, so $\det(B^{\mathsf T}B) = 84 - 1 = 83$. On the other side the row $(3, 5, 7)$ has $\det(AA^{\mathsf T}) = 9 + 25 + 49 = 83$, and $D = 1$. So @eq:dsie-covolume gives $\operatorname{covol}(\Lambda)^2 = 83$. The lattice spanned by $b_1, b_2$ lies in $\Lambda$ and has the same covolume, so its index in $\Lambda$ is $1$, and $b_1, b_2$ are a basis.
:::

::: solution exr:dsie-index-two-terms
The polynomial is its own Taylor expansion at $(0, 0)$. The term $x^2y$ has the weight $\frac22 + \frac14 = \frac54$, and $xy^3$ has the weight $\frac12 + \frac34 = \frac54$. So the index is $\frac54$, and both terms reach it.
:::

::: solution exr:dsie-liouville-constant
Here $n = 3$ and $f = x^3 - 2$, so $H(f) = 2$ and
$$ c(\sqrt[3]{2}) = \frac1{9 \cdot 2 \cdot (1 + \sqrt[3]{2})^2} = \frac1{91.93\ldots} = 0.010878\ldots $$
For $\frac11$ we get $1^3 \cdot 0.259921 = 0.2599$, and for $\frac54$ we get $64 \cdot 0.0099210 = 0.6349$. Both are much larger than $c(\sqrt[3]{2})$. The constant of Liouville's proof is far from the truth.
:::

::: solution exr:dsie-cross-product
Let $w = (a, b, c)/g$. It is an integer vector without a common divisor, and $\Lambda$ is the set of $x \in \mathbb{Z}^3$ with $w \cdot x = 0$. The map $x \mapsto w \cdot x$ sends $\mathbb{Z}^3$ onto $\mathbb{Z}$, since the gcd of the entries of $w$ is $1$, and its kernel is $\Lambda$. So $\mathbb{Z}^3/\Lambda \cong \mathbb{Z}$ is free, and $\Lambda$ has rank $2$.

Let $u, v$ be a basis of $\Lambda$. As $\mathbb{Z}^3/\Lambda$ is free of rank $1$, there is $z \in \mathbb{Z}^3$ such that $u, v, z$ are a basis of $\mathbb{Z}^3$. So $\det(u, v, z) = \pm1$. The vector $u \times v$ is orthogonal to $u$ and $v$, so it is a multiple $\lambda w$. It has integer entries and $w$ has no common divisor, so $\lambda \in \mathbb{Z}$. Then
$$ \pm1 = \det(u, v, z) = (u \times v) \cdot z = \lambda\,(w \cdot z) . $$
So $\lambda = \pm1$. The covolume of $\Lambda$ is the area of the parallelogram of $u$ and $v$, which is $\lvert u \times v\rvert = \lvert w\rvert = \sqrt{a^2 + b^2 + c^2}/g$.

This agrees with @prop:dsie-kernel-lattice: the minors of $(a\ b\ c)$ are $a$, $b$ and $c$, so $D = g$.
:::

::: solution exr:dsie-index-power
Rule 2 of @prop:dsie-index-rules and induction on $r$ give $\operatorname{ind}(P^r) = r\operatorname{ind}P$. The polynomial $x^3 - y^2$ is its own expansion at $(0, 0)$. For $d = (3, 2)$ both terms have the weight $1$, so its index is $1$, and the index of the fifth power is $5$. For $d = (1, 1)$ the weights are $3$ and $2$, so the index is $2$, and for the power it is $10$.
:::

::: solution exr:dsie-index-derivative
Write $X = x - \alpha$ and $Y = y - \alpha$. Since $P(x, \alpha) = (x - \alpha)^2(2x + \alpha)$ and $2x + \alpha = 2X + 3\alpha$, @eq:dsie-split gives
$$ P = 3\alpha X^2 + 2X^3 - Y(3\alpha^2 + 6\alpha X + 3X^2) . $$
With $d = (2, 1)$ the weights of $X^2$, $X^3$, $Y$, $XY$ and $X^2Y$ are $1$, $\frac32$, $1$, $\frac32$ and $2$. So $\operatorname{ind}P = 1$. Next $\partial_{10}P = 6x^2 - 6xy = 6x(x - y)$, and
$$ 6x(x - y) = (6\alpha + 6X)(X - Y) = 6\alpha X - 6\alpha Y + 6X^2 - 6XY . $$
The term $6\alpha X$ has the weight $\frac12$, so $\operatorname{ind}\partial_{10}P = \frac12$. Rule 3 gives $\operatorname{ind}\partial_{10}P \geq 1 - \frac12 = \frac12$, so it is an equality here.
:::

::: solution exr:dsie-degree-five
Here $n = 5$, and $k = \lfloor\frac52 \cdot \frac65 \cdot 10\rfloor = 30$. There are $2 \cdot 31 = 62$ unknowns and $5 \cdot 10 = 50$ equations. The exponent in Siegel's lemma is $50/12 = \frac{25}6$.
:::

::: solution exr:dsie-determinant-family
With $P_0 = 2t(x^3 + 1) + 6sx$ and $P_1 = 3tx^2 + s(x^3 + 4)$ we have $P_0' = 6tx^2 + 6s$ and $P_1' = 6tx + 3sx^2$. Multiply out $P_0P_1' - P_0'P_1$. The terms of degree $5$ cancel, and
$$ W = -6t^2x^4 + 12s^2x^3 + 12t^2x - 24s^2 = -6(x^3 - 2)(t^2x - 2s^2) . $$
For $s = 0$ and $t = 1$ this is the $W$ of @ex:dsie-determinant.

Let $R(x) = P(x, y)$ for a fixed $y$. If $R$ and $R'$ vanish at $x_0$, then $W(x_0) = R(x_0)P_1'(x_0) - R'(x_0)P_1(x_0) = 0$, as in the proof of @lem:dsie-nonvanishing. The factor $x^3 - 2$ has no rational zero. So for $t = 0$, $s \neq 0$ there is no such fraction, and for $t \neq 0$ the only candidate is $x_0 = 2s^2/t^2$. With $u = (s/t)^3$ we get $P_1(x_0) = 4s(2u + 1)(u + 1)$, and $2u + 1 \neq 0$ because $s/t$ is rational. If $s = 0$ or $s = -t$, then $P_1(x_0) = 0$, and $P_0(x_0)$ is $2t$ or $6t$. So $R(x_0) \neq 0$ for each $y$, and the answer is again none. In all other cases $P_1(x_0) \neq 0$. Take $y = P_0(x_0)/P_1(x_0)$. Then $R(x_0) = 0$ and $R'(x_0) = -W(x_0)/P_1(x_0) = 0$, so both vanish at $(x_0, y)$.
:::

::: solution exr:dsie-gap-five-halves
@lem:dsie-gap with $\tau = \frac52$ gives $q' > \frac12q^{3/2}$. Two solutions with the same $q$ would have $q > \frac12q^{3/2}$, that is $q < 4$. So above $4$ the denominators are different.

Put $u = \log q - 2\log 2$. Then
$$ \log q' - 2\log 2 > \tfrac32\log q - 3\log 2 = \tfrac32 u , $$
so $u' > \frac32u$. Let $10 \leq q_1 < \dots < q_r \leq 10^6$ be the denominators. Then $u_1 \geq \log 2.5$ and $u_r \leq \log 250000$, so
$$ \Bigl(\frac32\Bigr)^{r-1} < \frac{\log 250000}{\log 2.5} = 13.56\ldots $$
This gives $r - 1 \leq 6$. At most $7$ solutions have a denominator between $10$ and $10^6$.
:::

::: solution exr:dsie-cubic
If $y = 0$, then $x^3 = m$, and there is at most one $x$. If $(x, y)$ is a solution for $m$, then $(-x, -y)$ is a solution for $-m$. So it is enough to show that there are finitely many solutions with $y > 0$, for each $m$.

Let $y > 0$ and $\alpha = \sqrt[3]{2}$. By @eq:dsie-near-asymptote $\lvert\alpha - x/y\rvert < \lvert m\rvert/y^3$. Let $g$ be the greatest common divisor of $x$ and $y$, and $p = x/g$, $q = y/g$. Take $\tau = \frac{11}4 = \frac32 + 1 + \frac14$. If $y \geq \lvert m\rvert^4$, then $\lvert m\rvert \leq y^{1/4}$ and
$$ \left\lvert\alpha - \frac pq\right\rvert < \frac{\lvert m\rvert}{y^3} \leq \frac1{y^{11/4}} \leq \frac1{q^{11/4}} . $$
By @thm:dsie-thue with $\varepsilon = \frac14$ there are finitely many such fractions $p/q$. For each of them $g^3(p^3 - 2q^3) = m$, and $p^3 - 2q^3 \neq 0$ because $\alpha$ is irrational. So $g^3$ divides $m$, and there are finitely many $g$. The solutions with $0 < y < \lvert m\rvert^4$ are also finite in number, since $x^3 = m + 2y^3$ fixes $x$.
:::

::: solution exr:dsie-degree-two
For $n = 2$ the exponent is $\tau = 2 + \varepsilon > n$. Liouville's bound gives $c(\alpha)q^{-2} \leq \lvert\alpha - p/q\rvert < q^{-2-\varepsilon}$, so $q^\varepsilon < 1/c(\alpha)$, and there are finitely many solutions.

Let $\alpha = a/b$ be rational, in lowest terms with $b \geq 1$. The proof fails at property 4 of @prop:dsie-thue-polynomial. The pair $P_0 = a$, $P_1 = b$ gives $P_0 - \alpha P_1 = 0$, so $u - v\alpha$ can be $0$, and then $W = 0$. Rational numbers have a better bound: for $p/q \neq a/b$ the integer $aq - bp$ is not zero, so $\lvert\alpha - p/q\rvert \geq 1/(bq)$. A solution of @eq:dsie-tau with $p/q \neq \alpha$ then has $q^{\tau - 1} < b$. So every $\tau > 1$ gives finitely many solutions. For $\tau \leq 1$ and $\alpha$ not an integer there are infinitely many: take $q$ prime and large and $p$ the integer part of $q\alpha$, with $\lvert\alpha - p/q\rvert < 1/q \leq q^{-\tau}$. For an integer $\alpha$ and $\tau < 1$ take $p = q\alpha + 1$, with $\lvert\alpha - p/q\rvert = 1/q < q^{-\tau}$ for $q \geq 2$. For an integer $\alpha$ and $\tau = 1$ the only solution is $\alpha$.
:::

::: solution exr:dsie-quadratic
If $p/q \leq 0$ or $p/q \geq \sqrt2 + 1$, then $\lvert\sqrt2 - p/q\rvert \geq 1$, and the bound holds. Otherwise $0 < p/q < \sqrt2 + 1$. The integer $p^2 - 2q^2$ is not zero, so
$$ \left\lvert\sqrt2 - \frac pq\right\rvert = \frac{\lvert p^2 - 2q^2\rvert}{q^2(\sqrt2 + p/q)} \geq \frac1{q^2(\sqrt2 + p/q)} > \frac1{(2\sqrt2 + 1)q^2} . $$
The constant is $1/(2\sqrt2 + 1) = 0.2612\ldots$, and @eq:dsie-liouville gives $c(\sqrt2) = 1/(8(1 + \sqrt2)) = 0.0517\ldots$ So the bound here is five times better. The exponent $2$ cannot be lowered: by @prop:cfr-dirichlet there are infinitely many $p/q$ with $\lvert\sqrt2 - p/q\rvert < q^{-2}$, and for $\tau < 2$ and every $c > 0$ we have $q^{-2} < cq^{-\tau}$ for large $q$.
:::

::: solution exr:dsie-siegel-thue
Let $g(s) = \frac n{s+1} + s$ for $0 \leq s \leq n - 1$. Thue's exponent is $g(1)$. A short computation gives
$$ g(s) - g(1) = (s - 1)\Bigl(1 - \frac n{2(s + 1)}\Bigr) . $$
For $s = 0$ this is $\frac n2 - 1 > 0$. For $s \geq 2$ the first factor is positive, and the second is at least $1 - \frac n6$, since $s + 1 \geq 3$. So for $3 \leq n \leq 6$ all differences are at least $0$, and the minimum is $g(1)$. For $n \geq 7$ the value $s = 2$ is allowed, and $g(2) - g(1) = 1 - \frac n6 < 0$. So Siegel's exponent is smaller.
:::

::: solution exr:dsie-quadratic-siegel
Let $\sigma_1, \sigma_2$ be the two real embeddings of $K$, so $\operatorname{house}(x) = \max(\lvert\sigma_1x\rvert, \lvert\sigma_2x\rvert)$.

*The lattice.* Let $\omega_1, \omega_2$ be a basis of $\mathcal{O}_K$ over $\mathbb{Z}$. The map $x \mapsto (\sigma_1x, \sigma_2x)$ sends $\mathcal{O}_K$ to a lattice in $\mathbb{R}^2$ with the basis matrix $(\sigma_i\omega_j)$. Its determinant has the square $d_K$, so the covolume is $d_K^{1/2}$. Hence $\mathcal{O}_K^N$ is a lattice $L$ in $\mathbb{R}^{2N}$ of covolume $d_K^{N/2}$.

*Many points in a box.* Let $X > 0$ and $B = [0, X)^{2N}$. Let $F$ be a fundamental domain of $L$. Each point of $\mathbb{R}^{2N}$ lies in exactly one set $F + \lambda$ with $\lambda \in L$. Hence
$$ \int_F\#\bigl(L \cap (B + t)\bigr)\,dt = \operatorname{vol}(B) = X^{2N} . $$
So there is a $t$ with $\#(L \cap (B + t)) \geq X^{2N}/d_K^{N/2}$. Two points $x, x'$ of this set have $\operatorname{house}(x_j - x_j') < X$ for all $j$.

*Few values.* Let $L_i(x) = \sum_ja_{ij}x_j$. For $x$ in $B + t$ the number $\sigma_kL_i(x) = \sum_j\sigma_k(a_{ij})\sigma_k(x_j)$ lies in an interval of length at most $NAX$. Let $X \geq 1/(NA)$. Cut each such interval into $\lceil NAX\rceil \leq 2NAX$ half-open parts of length at most $1$. The $2M$ numbers $\sigma_kL_i(x)$ then fall into at most $(2NAX)^{2M}$ cells.

*The solution.* Let $X > X_0 = d_K^{N/(4(N-M))}(2NA)^{M/(N-M)}$. Then $X \geq 1/(NA)$, and $X^{2N}/d_K^{N/2} > (2NAX)^{2M}$. So two different points $x, x'$ lie in the same cell. Let $z = x - x'$. Then $\lvert\sigma_kL_i(z)\rvert < 1$ for $k = 1, 2$. The norm $\sigma_1L_i(z)\,\sigma_2L_i(z)$ is an integer of absolute value less than $1$, so it is $0$, and $L_i(z) = 0$. So $z \neq 0$ is a solution with $\operatorname{house}(z_j) < X$.

*The limit.* The nonzero solutions with all $\operatorname{house}(z_j) \leq X_0 + 1$ are finitely many points of $L$. Each $X$ with $X_0 < X \leq X_0 + 1$ gives one of them with $\operatorname{house}(z_j) < X$. One of them occurs for $X$ arbitrarily close to $X_0$, so it has $\operatorname{house}(z_j) \leq X_0$.
:::

::: solution exr:dsie-loglog
Let $q_0 = \max(2, 2^{2/(\tau - 2)})$. For a solution with $q < q_0$ the number $p$ lies in an open interval of length $2q^{1-\tau} \leq 2$. So there are at most two for each $q$, and at most $2q_0$ in all.

Now take the solutions with $q \geq q_0$. Two of them with the same $q$ would have $q^{\tau - 2} < 2$ by @lem:dsie-gap, so $q < q_0$. Hence their denominators $q_1 < q_2 < \dots$ are different. For $q \geq q_0$ we have $q^{\tau/2 - 1} \geq 2$, so
$$ q_{i+1} > \tfrac12q_i^{\tau-1} \geq q_i^{\tau/2} . $$
So $\log q_i \geq (\frac\tau2)^{i-1}\log q_1 \geq (\frac\tau2)^{i-1}\log 2$. If $q_r \leq N$, then $(\frac\tau2)^{r-1} \leq \log_2N$, and
$$ r \leq 1 + \frac{\log\log_2N}{\log(\tau/2)} . $$
Finally $\log\log_2N = \log\log N - \log\log 2 \leq \log\log N + 0.37$, and $\log\log N > 0$ for $N \geq 4$. So we can take $c_2 = 1/\log(\tau/2)$ and $c_1 = 2q_0 + 1 + 0.37c_2$.
:::

::: hint exr:dsie-siegel-exponent
Count $(s + 1)(k + 1)$ unknowns and $nm$ equations. The value has the denominator $q_1^{k-j}q_2^s$. Take $q_1^m \leq q_2 < q_1^{m+1}$, as in @prop:dsie-two-solutions.
:::

::: solution exr:dsie-siegel-exponent
Let $\tau = \frac n{s+1} + s + \varepsilon$ with $0 < \varepsilon \leq 1$, and follow @sec:dsie-thue.

*The polynomial.* Let $P_0, \dots, P_s$ have degree at most $k$. The condition $\partial_{j0}P(\alpha, \alpha) = 0$ for $j < m$ gives $nm$ linear equations in $(s + 1)(k + 1)$ unknowns, as in @sec:dsie-polynomial. The powers $\alpha^{i-j+h}$ have exponents at most $k + s$, so @lem:dsie-powers bounds the coefficients by $C_1^{k+s}$ after multiplication by $a_n^{k+s}$. Choose $k$ least with $(s + 1)(k + 1) > (1 + \delta)nm$. Then $N - M > \delta nm$, and @lem:dgsc-siegel gives coefficients at most $c^m$, where $c$ depends only on $\alpha$, $s$ and $\delta$. Also $k \leq (1 + \delta)\frac{nm}{s+1}$.

*The upper bound.* Expand in $y$ at $\alpha$: $P(x, y) = P(x, \alpha) + \sum_{h \geq 1}\partial_{0h}P(x, \alpha)(y - \alpha)^h$. The first part has a zero of order $m$ at $\alpha$. The proof of @lem:dsie-upper gives a constant $C$ with
$$ \lvert\partial_{j0}P(x, y)\rvert \leq C^m\bigl(\lvert x - \alpha\rvert^{m-j} + \lvert y - \alpha\rvert\bigr) \qquad (\lvert x - \alpha\rvert, \lvert y - \alpha\rvert \leq 1) . $$

*The lower bound.* The polynomial $\partial_{j0}P$ has degree at most $k - j$ in $x$ and at most $s$ in $y$. So a nonzero value $u$ at $(p_1/q_1, p_2/q_2)$ has $\lvert u\rvert \geq q_1^{-(k-j)}q_2^{-s}$.

*The choices.* Take $q_1$ large, $q_2 \geq q_1^{m_0}$ and $q_1^m \leq q_2 < q_1^{m+1}$, and let $j \leq s + \theta m$ be the order of the assumption. Put $\gamma = \log(2C)/\log q_1$. As in @prop:dsie-two-solutions
$$ 1 \leq q_1^{k-j}q_2^s\lvert u\rvert < q_1^E, \qquad E = k - j + s(m + 1) + \gamma m - \tau(m - j) . $$
With $k \leq (1 + \delta)\frac{nm}{s+1}$ and $j \leq s + \theta m$ we get
$$ E \leq \Bigl(\frac{\delta n}{s+1} - \varepsilon + (\tau - 1)\theta + \gamma\Bigr)m + \tau s + s . $$
Choose $\delta$ with $\frac{\delta n}{s+1} \leq \frac\varepsilon4$, then $q_1$ so large that $(\tau - 1)\theta + \gamma \leq \frac\varepsilon4$ and $s + \theta m \leq m$, and then $m_0 > 2(\tau + 1)s/\varepsilon$. Then $E < 0$, a contradiction. So one large solution bounds all others, and the proof of @thm:dsie-thue gives finitely many solutions.
:::

::: solution exr:dsie-lean
The support of a monomial with $c \neq 0$ is the set $\{s\}$, and the infimum over a set with one element is the value there.

```lean
import Mathlib.Algebra.MvPolynomial.Basic
import Mathlib.Order.WithBot

open MvPolynomial

noncomputable def ind (d₁ d₂ : ℚ) (P : MvPolynomial (Fin 2) ℚ) : WithTop ℚ :=
  P.support.inf fun s => ((s 0 / d₁ + s 1 / d₂ : ℚ) : WithTop ℚ)

example (d₁ d₂ c : ℚ) (hc : c ≠ 0) (s : Fin 2 →₀ ℕ) :
    ind d₁ d₂ (monomial s c) = ((s 0 / d₁ + s 1 / d₂ : ℚ) : WithTop ℚ) := by
  simp [ind, support_monomial, hc]
```

The same definition gives $\operatorname{ind}0 = \top$, by `simp [ind]`, as in @def:dsie-index.
:::
