---
title: Solutions
---

## Check yourself

::: answer chk:macd-opening

1. The partitions of $8$ into distinct parts are $8$; $7 + 1$, $6 + 2$, $5 + 3$; $5 + 2 + 1$ and $4 + 3 + 1$. Three have an even number of parts and three have an odd number. So the coefficient of $q^8$ in $\varphi(q)$ is $3 - 3 = 0$, as in @eq:macd-euler-expansion.
2. Here $c_0, \dots, c_4 = 1, -1, -1, 0, 0$. The ordered triples with the sum $4$ and no zero value are the $3$ orders of $(2, 2, 0)$, with the value $c_2^2 = 1$, and the $3$ orders of $(2, 1, 1)$, with the value $c_2 c_1^2 = -1$. So the coefficient is $3 - 3 = 0$, as in @eq:macd-cube-expansion.
:::

::: answer chk:macd-triple

1. Start with $j(1) = 0$. The factor $r_0$ on the right acts first: $\sigma_0(0) = 1$. Then $\sigma_1(1) = -2$ and $\sigma_0(-2) = 3$. So $j(r_0r_1r_0) = 3$, and the point is $E(3) = (T_3, T_2) = (6, 3)$. The sign $(-1)^3 = -1$ agrees with $\varepsilon(r_0r_1r_0) = (-1)^3$.
2. The height of $E(j)$ is $T_j + T_{j-1} = j^2$. So the height $16$ gives $j = 4$ and $j = -4$, with the points $E(4) = (10, 6)$ and $E(-4) = (T_{-4}, T_{-5}) = (6, 10)$. The path $0, -1, 2, -3, 4$ uses $\sigma_1, \sigma_0, \sigma_1, \sigma_0$ in this order, so $j = 4$ belongs to $w = r_0r_1r_0r_1$. The path $0, 1, -2, 3, -4$ gives $w = r_1r_0r_1r_0$ for $j = -4$. Both have the sign $+$.
:::

::: answer chk:macd-classical

1. Take $u = q$ and $v = q^4$. The term of $j$ gets the exponent $T_j + 4T_{j-1} = \frac{j(j+1)}{2} + 2j(j - 1) = \frac{j(5j - 3)}{2}$. The factors become $1 - q^{5n-4}$, $1 - q^{5n-1}$ and $1 - q^{5n}$, so
$$ \prod_{n \ge 1} (1 - q^{5n-4})(1 - q^{5n-1})(1 - q^{5n}) = \sum_{j \in \mathbb{Z}} (-1)^j q^{j(5j-3)/2} . $$
2. The lemma needs $a, b \in qS[\![q]\!]$, and $1$ is not in $qS[\![q]\!]$. For $u = v = 1$ every monomial $u^iv^j$ goes to $1$, so the coefficient of $q^0$ would be an infinite sum. On the left, the factor of $n = 1$ in the middle family would become $1 - 1 = 0$.
:::

::: answer chk:macd-affine

1. For $\mathfrak{sl}_2$ we have $|\alpha|^2 = 2$, $h^\vee = 2$ and $\dot\rho = \alpha/2$. For $\lambda = -2\alpha$, $\lambda + \dot\rho = -\frac32\alpha$. The reflection $r$ maps it to $\frac32\alpha = \alpha + \dot\rho$, so $\dot w = r$ and $\mu = \alpha$. So $\dot\chi(-2\alpha) = -\operatorname{ch} L(\alpha) = -(e^\alpha + 1 + e^{-\alpha})$. Also $n(-\alpha) = (\dot\rho \mid -\alpha) + |\alpha|^2 = -1 + 2 = 1$. On the left of @eq:macd-identity the coefficient of $q$ is $-1 - e^\alpha - e^{-\alpha}$, which is the same.
2. The map $e^\alpha \mapsto e^{\dot w\alpha}$ permutes the factors $1 - q^ne^\alpha$, $\alpha \in \dot\Delta$, because $\dot w$ permutes $\dot\Delta$. The factors $(1 - q^n)^\ell$ do not change. So the coefficient of each power of $q$ on the right is a $\dot W$-invariant element of $\mathbb{Z}[\dot Q]$. This agrees with @def:macd-chi: each $\dot\chi(h^\vee\beta)$ is $0$ or $\pm$ a character, and characters are $\dot W$-invariant.
:::

::: answer chk:macd-eta

1. With $x = 1 + 3(2a - b)$ and $y = 1 + 3(2b - a)$ we need $x^2 + xy + y^2 = 9 \cdot 10 + 3 = 93$. Since $4(x^2 + xy + y^2) = (2x + y)^2 + 3y^2$, we get $3y^2 \le 372$, so $|y| \le 11$, and $|x| \le 11$ in the same way. This box has twelve solutions. The only ones with $x \equiv y \equiv 1 \pmod 3$ and $x \equiv y \pmod 9$ are $(x, y) = (-11, 7)$ and $(7, -11)$. They come from $\beta = (-2, 0)$ and $\beta = (0, -2)$. For both, $d(3\beta) = \frac{(-11) \cdot 7 \cdot (-4)}{2} = 154$, and $154 + 154 = 308$.
2. For $\beta = (-1, 0)$, $\lambda + \dot\rho$ has $(x, y) = (-5, 4)$. In these coordinates $r_1(x, y) = (-x, x + y)$ and $r_2(x, y) = (x + y, -y)$. So $r_1$ gives $(5, -1)$, and then $r_2$ gives $(4, 1)$, which is $\mu + \dot\rho$ with $\mu$ dominant. So $\dot w = r_2r_1$ (with $r_1$ first), $\varepsilon(\dot w) = 1$ and $\mu$ is the weight with $(x, y) = (3, 0)$, three times the first fundamental weight. With $(x, y) = (4, 1)$ for $\mu + \dot\rho$, its dimension is $\frac{4 \cdot 1 \cdot 5}{2} = 10$, as in the table.
:::

::: answer chk:macd-strange

1. $\dot\rho = \frac12\big((\varepsilon_1 + \varepsilon_2) + (\varepsilon_1 - \varepsilon_2) + \varepsilon_1 + \varepsilon_2\big) = \frac32\varepsilon_1 + \frac12\varepsilon_2$, so $|\dot\rho|^2 = \frac94 + \frac14 = \frac52$. For $B_2$, $h^\vee = 3$ and $\dim \dot{\mathfrak{g}} = 10$, and $\frac{3 \cdot 10}{12} = \frac52$. For @eq:macd-trace: $(a + b)^2 + (a - b)^2 + a^2 + b^2 = 3(a^2 + b^2) = h^\vee|\lambda|^2$.
2. The map $\dot w \mapsto \dot w\dot w_0$ is a bijection of $\dot W$. Since $\dot w_0\dot\rho = -\dot\rho$, we get $L_{\dot w\dot w_0\dot\rho} = -L_{\dot w\dot\rho}$, and $\varepsilon(\dot w\dot w_0) = (-1)^N\varepsilon(\dot w)$. So $F_k = (-1)^{N+k}F_k$. When $N + k$ is odd this gives $2F_k = 0$, so $F_k = 0$.
:::

::: answer chk:macd-more

1. The coefficient is $0$ on both sides. On the right, $k(3k - 1)/2$ takes the values $0, 1, 2, 5, 7, \dots$ for $k = 0, 1, -1, 2, -2, \dots$, and never $3$. On the left, take out the factor $1 - z$. Modulo $q^4$ the other factors multiply to
$$ 1 - q\,(z^{-2} + z^{-1} + 1 + z + z^2) + q^2\,(z^{-3} + \dots + z^3) + 0 \cdot q^3 . $$
Times $1 - z$ this is $(1 - z) + q(z^3 - z^{-2}) + q^2(z^{-3} - z^4)$, which is the right side modulo $q^4$.
2. The parts $7$ and $8$ are $\equiv 2, 3 \pmod 5$, so they belong to $H$, from the weight $3\Lambda_0$. The partitions of $8$ into parts $\equiv 2, 3 \pmod 5$ are $8$, $3 + 3 + 2$ and $2 + 2 + 2 + 2$. So the coefficient of $q^8$ in $H$ is $3$.
:::

## Exercises

::: solution exr:macd-pentagonal-exponents
The exponent $g(j) = j(3j - 1)/2$ has the sign $(-1)^j$:

| $j$ | $1$ | $-1$ | $2$ | $-2$ | $3$ | $-3$ | $4$ | $-4$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $g(j)$ | $1$ | $2$ | $5$ | $7$ | $12$ | $15$ | $22$ | $26$ |
| sign | $-$ | $-$ | $+$ | $+$ | $-$ | $-$ | $+$ | $+$ |

With $g(0) = 0$ these are the terms $1 - q - q^2 + q^5 + q^7 - q^{12} - q^{15} + q^{22} + q^{26}$ of @eq:macd-euler-expansion.
:::

::: solution exr:macd-theta-four
The monomials $u^iv^j$ go to $q^{i + 3j}$, so @lem:macd-substitution applies. The factors become $1 - q^n q^{3n-3} = 1 - q^{4n-3}$, $1 - q^{n-1}q^{3n} = 1 - q^{4n-1}$ and $1 - q^{4n}$. The term of $j$ gets the exponent
$$ T_j + 3T_{j-1} = \frac{j(j + 1)}{2} + \frac{3j(j - 1)}{2} = 2j^2 - j = j(2j - 1) . $$
For $j = 0, 1, -1, 2, -2, 3$ the exponents are $0, 1, 3, 6, 10, 15$, and the next one is $21$. So both sides are
$$ 1 - q - q^3 + q^6 + q^{10} - q^{15} + \cdots . $$
On the left, the product of the $1 - q^m$ with $m \le 15$ and $m \not\equiv 2 \pmod 4$ gives the same terms up to $q^{15}$. The exponents are the triangular numbers: $j(2j - 1) = T_{2j-1}$ for $j \ge 1$ and $T_{-2j}$ for $j \le 0$. The signs go $+, -, -, +, +, -, \dots$.
:::

::: solution exr:macd-partition-numbers
For each $n$, $1/(1 - q^n) = \sum_{k \ge 0} q^{nk}$. A partition is the same as a choice of the number $k_n$ of parts equal to $n$, with only finitely many $k_n \ne 0$. So the product of these series over $n \ge 1$ is $\sum_m p(m) q^m$, and $\varphi(q) \sum_m p(m) q^m = 1$.

By @eq:macd-euler, the coefficient of $q^n$ in this product is $\sum_j (-1)^j p(n - g(j))$. For $n \ge 1$ it is $0$. The term of $j = 0$ is $p(n)$, so $p(n) = \sum_{j \ne 0} (-1)^{j+1} p(n - g(j))$. The values $g(j)$ with their signs are those of @exr:macd-pentagonal-exponents. This gives

| $n$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ | $7$ | $8$ | $9$ | $10$ | $11$ | $12$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $p(n)$ | $1$ | $1$ | $2$ | $3$ | $5$ | $7$ | $11$ | $15$ | $22$ | $30$ | $42$ | $56$ | $77$ |

For example, $p(12) = p(11) + p(10) - p(7) - p(5) + p(0) = 56 + 42 - 15 - 7 + 1 = 77$.
:::

::: solution exr:macd-rho-sln
The positive roots are $\varepsilon_i - \varepsilon_j$ with $i < j$. In the sum of them, $\varepsilon_i$ occurs $n - i$ times with $+$ and $i - 1$ times with $-$. So
$$ \dot\rho = \sum_{i=1}^n \frac{n + 1 - 2i}{2}\, \varepsilon_i = \Big( \frac{n - 1}{2}, \frac{n - 3}{2}, \dots, -\frac{n - 1}{2} \Big) , $$
and its coordinates add up to $0$. Put $c = (n + 1)/2$. Then
$$ |\dot\rho|^2 = \sum_{i=1}^n (i - c)^2 = \frac{n(n + 1)(2n + 1)}{6} - 2c\,\frac{n(n + 1)}{2} + nc^2 = \frac{n(n^2 - 1)}{12} . $$
The roots have $|\varepsilon_i - \varepsilon_j|^2 = 2$, so the standard inner product is the normalized form. With $h^\vee = n$ and $\dim \mathfrak{sl}_n = n^2 - 1$, @eq:macd-strange gives the same value.
:::

::: solution exr:macd-triangular-sum
The identity $G = H$ holds in $\mathbb{Z}[v][\![u]\!]$. The remark after @lem:macd-substitution allows $v \mapsto -1 \in \mathbb{Z}$ and $u \mapsto -q \in q\mathbb{Z}[\![q]\!]$.

In $H$, the sum $1 + v + \dots + v^{2j}$ has $2j + 1$ terms, so it becomes $1$. The term of $j$ gets the sign $(-1)^{j + T_j + T_{j-1}} = (-1)^{j + j^2} = 1$. So $H$ becomes $\sum_{j \ge 0} q^{T_j}$.

In $G$, the factor $1 - u^nv^{n-1}$ becomes $1 - (-1)^{2n-1}q^n = 1 + q^n$. In the same way $1 - u^nv^{n+1}$ becomes $1 + q^n$, and $1 - u^nv^n$ becomes $1 - q^n$. So $G$ becomes
$$ \prod_{n \ge 1} (1 + q^n)^2(1 - q^n) = \prod_{n \ge 1} (1 - q^{2n}) \cdot \prod_{n \ge 1} (1 + q^n) . $$
The proof of @cor:macd-gauss shows $\prod_{n \ge 1}(1 + q^n) = 1/\prod_{n \ge 1}(1 - q^{2n-1})$. This gives the product side.
:::

::: solution exr:macd-cube-derivative
Let $S = \mathbb{Z}[z, z^{-1}]$. The remark after @lem:macd-substitution allows $u \mapsto q/z \in qS[\![q]\!]$ and $v \mapsto z \in S$ in $\mathbb{Z}[v][\![u]\!]$. The factors become $1 - z^{-1}q^n$, $1 - zq^{n-1}$ and $1 - q^n$. The term of $j$ becomes $(-1)^jq^{T_j}z^{-j}$. Replace $j$ by $-j$, and use $T_{-j} = T_{j-1}$:
$$ \Theta(z) = \prod_{n \ge 1} (1 - q^n)(1 - zq^{n-1})(1 - z^{-1}q^n) = \sum_{j \in \mathbb{Z}} (-1)^j z^j q^{j(j-1)/2} \quad \text{in } S[\![q]\!] . $$
The factor with $n = 1$ in the middle family is $1 - z$. So $\Theta(z) = (1 - z)G(z)$, where $G(z)$ is the image of the series $G$ of the proof of @cor:macd-jacobi.

Let $D$ be the derivative $d/dz$ on $S$, applied to each coefficient of a series in $S[\![q]\!]$. It is additive and satisfies the product rule. So $D\Theta = -G(z) + (1 - z)DG$. Now put $z = 1$ in each coefficient. This is a ring homomorphism $S[\![q]\!] \to \mathbb{Z}[\![q]\!]$, and it kills the second term. It maps $G(z)$ to $\varphi(q)^3$, as in the proof of @cor:macd-jacobi. On the sum side, each power of $q$ has only finitely many terms, so
$$ -\varphi(q)^3 = \sum_{j \in \mathbb{Z}} (-1)^j j\, q^{j(j-1)/2} \quad \text{in } \mathbb{Z}[\![q]\!] . $$
The map $j \mapsto 1 - j$ maps $\{j \ge 1\}$ onto $\{j \le 0\}$ and keeps $j(j - 1)/2$. The terms of $j$ and $1 - j$ give $(-1)^j j + (-1)^{1-j}(1 - j) = (-1)^j(2j - 1)$. So $\varphi^3 = \sum_{j \ge 1} (-1)^{j+1}(2j - 1)q^{j(j-1)/2}$. With $j = k + 1$ this is @eq:macd-cube.
:::

::: solution exr:macd-phi8-pairs
For $\beta = a\alpha_1 + b\alpha_2$, $(\dot\rho \mid \beta) = a + b$ and $|\beta|^2 = 2a^2 - 2ab + 2b^2$. With $h^\vee = 3$, @eq:macd-exponent gives
$$ n(\beta) = a + b + 3(a^2 - ab + b^2) . $$
Since $M = \dot Q$, the sum runs over all $(a, b) \in \mathbb{Z}^2$. By @sec:macd-eta the coefficient is $d(3\beta) = xy(x + y)/2$ with $x = 1 + 6a - 3b$ and $y = 1 + 6b - 3a$. So
$$ \varphi(q)^8 = \sum_{(a, b) \in \mathbb{Z}^2} \frac{(1 + 6a - 3b)(1 + 6b - 3a)(2 + 3a + 3b)}{2}\, q^{a + b + 3(a^2 - ab + b^2)} . $$
For example, $(a, b) = (-1, -1)$ gives $x = y = -2$, the coefficient $-8$ and the exponent $1$.
:::

::: solution exr:macd-phi8-zeros
The program of @sec:macd-eta gives the coefficients of $q^0, \dots, q^{30}$:
$$ \begin{aligned} &1, -8, 20, 0, -70, 64, 56, 0, -125, -160, 308, 0, 110, 0, -520, 0, \\ &57, 560, 0, 0, 182, -512, -880, 0, 1190, -448, 884, 0, 0, 0, -1400 . \end{aligned} $$
So the zeros up to $30$ are at $n = 3, 7, 11, 13, 15, 18, 19, 23, 27, 28, 29$.

A term with $n(\beta) = n$ needs integers $x, y$ with $x^2 + xy + y^2 = 9n + 3$. The $n \equiv 3 \pmod 4$ are excluded in @sec:macd-eta. The others are $13$, $18$, $28$ and $29$, with $9n + 3 = 120$, $165$, $255$ and $264$. The first three of these numbers are divisible by $5$ but not by $25$.

Suppose that $5$ divides $x^2 + xy + y^2$. Then $5$ divides $4(x^2 + xy + y^2) = (2x + y)^2 + 3y^2$. If $5 \nmid y$, then $\big((2x + y)/y\big)^2 \equiv -3 \equiv 2 \pmod 5$. But the squares modulo $5$ are $0$, $1$ and $4$. So $5 \mid y$, then $5 \mid 2x$, and so $5 \mid x$. Then $25$ divides $x^2 + xy + y^2$. So none of $120$, $165$, $255$ has this form, and no $\beta$ has $n(\beta) = 13$, $18$ or $28$.

For $n = 29$ suppose that $x^2 + xy + y^2 = 264$. This is even, so $x$ and $y$ are both even, as in @sec:macd-eta. Put $x = 2x'$ and $y = 2y'$. Then $x'^2 + x'y' + y'^2 = 66$. This is even again, so it would be divisible by $4$, but $66$ is not. So no $\beta$ has $n(\beta) = 29$.
:::

::: solution exr:macd-dimensions
The dimensions are $\ell(\ell + 2)$ for $A_\ell$, $\ell(2\ell + 1)$ for $B_\ell$ and $C_\ell$, $\ell(2\ell - 1)$ for $D_\ell$, and $14$, $52$, $78$, $133$, $248$ for $G_2$, $F_4$, $E_6$, $E_7$, $E_8$. Take $B_\ell$ for $\ell \ge 2$, $C_\ell$ for $\ell \ge 3$ and $D_\ell$ for $\ell \ge 4$, so that each algebra occurs once. The values at most $80$ are:

| type | dimensions |
| --- | --- |
| $A_\ell$ | $3, 8, 15, 24, 35, 48, 63, 80$ |
| $B_\ell$ | $10, 21, 36, 55, 78$ |
| $C_\ell$ | $21, 36, 55, 78$ |
| $D_\ell$ | $28, 45, 66$ |
| other | $14, 52, 78$ |

So $m = 3, 8, 10, 14, 15, 21, 24, 28, 35, 36, 45, 48, 52, 55, 63, 66, 78, 80$. Two types give $21$ ($B_3$, $C_3$), $36$ ($B_4$, $C_4$) and $55$ ($B_5$, $C_5$). Three types give $78$: $B_6$, $C_6$ and $E_6$. For these $m$, @eq:macd-eta gives two or three different sums for the same $\varphi^m$.
:::

::: solution exr:macd-trace-sln
For any real numbers,
$$ \sum_{i < j} (\lambda_i - \lambda_j)^2 = \frac12 \sum_{i, j} (\lambda_i - \lambda_j)^2 = n\sum_i \lambda_i^2 - \Big(\sum_i \lambda_i\Big)^2 . $$
If $\sum_i \lambda_i = 0$, this is $n|\lambda|^2$. The positive roots of $\mathfrak{sl}_n$ are the $\varepsilon_i - \varepsilon_j$ with $i < j$, and $(\varepsilon_i - \varepsilon_j \mid \lambda) = \lambda_i - \lambda_j$. The roots have square length $2$, so the standard inner product is the normalized form, and $h^\vee = n$. So the identity is @eq:macd-trace on the real points of $\dot{\mathfrak{h}}^*$.
:::

::: solution exr:macd-triangular
By @eq:macd-cube the coefficient of $q^{T_j}$ gets the term $(-1)^j(2j + 1)$ for each $j \ge 0$. The numbers $T_j$ for $j \ge 0$ increase strictly, so no two terms fall on the same power of $q$. So the coefficient of $q^n$ is $(-1)^j(2j + 1) \ne 0$ if $n = T_j$, and $0$ if $n$ is not triangular.
:::

::: solution exr:macd-eta-check
For each type, work in the basis of simple roots with the normalized form. Compute $\dot\rho$, $h^\vee$, the positive roots and the basis $2\alpha_i/|\alpha_i|^2$ of $M$ (@lem:macd-lattice).

By @eq:macd-exponent and the Cauchy-Schwarz inequality, $n(\beta) \ge \frac{h^\vee}{2}|\beta|^2 - |\dot\rho|\,|\beta|$. So $n(\beta) \le N$ gives
$$ |\beta| \le R = \frac{|\dot\rho| + \sqrt{|\dot\rho|^2 + 2h^\vee N}}{h^\vee} . $$
The coordinates of $\beta$ in the basis of $M$ are then bounded, since the form is positive definite. Run over this box with $N = 20$. For each $\beta$ with $n(\beta) \le 20$, add $d(h^\vee\beta)$ to the coefficient of $q^{n(\beta)}$, with exact rational arithmetic for @eq:macd-d. Compare with $\varphi^{\dim \dot{\mathfrak{g}}}$, computed from @eq:macd-euler modulo $q^{21}$.

The types of rank at most $4$ are $A_1, \dots, A_4$, $B_2, B_3, B_4$, $C_3$, $C_4$, $D_4$, $G_2$ and $F_4$. For all of them the two sides agree. In the package this is `NewFinite(...).EtaSum(20)`, compared with `Euler(20).Pow(f.Dim)`, as in `TestEta`. The bound $R$ is the one that `Terms` uses.
:::

::: solution exr:macd-b2
The positive roots are $\varepsilon_1 \pm \varepsilon_2$, $\varepsilon_1$ and $\varepsilon_2$. By @chk:macd-strange, $\dot\rho = (\frac32, \frac12)$, $|\dot\rho|^2 = \frac52$ and $h^\vee = 3$. The simple roots are $\varepsilon_1 - \varepsilon_2$, of square length $2$, and $\varepsilon_2$, of square length $1$. By @lem:macd-lattice, $M$ is spanned by $\varepsilon_1 - \varepsilon_2$ and $2\varepsilon_2$, so $M = \{a\varepsilon_1 + b\varepsilon_2 : a + b \text{ even}\}$.

For $\beta = (a, b) \in M$ put $\mu = \dot\rho + 3\beta = (X/2, Y/2)$. @eq:macd-exponent gives
$$ n(\beta) = \frac{|\mu|^2 - |\dot\rho|^2}{6} = \frac{(X^2 + Y^2)/4 - 5/2}{6} = \frac{X^2 + Y^2 - 10}{24} . $$
The values $(\mu \mid \alpha)$ at the positive roots are $(X + Y)/2$, $(X - Y)/2$, $X/2$ and $Y/2$. Their product is $XY(X^2 - Y^2)/16$. At $\dot\rho$, with $X = 3$ and $Y = 1$, it is $\frac32$. So $d(3\beta) = XY(X^2 - Y^2)/24$, and @eq:macd-eta with $\dim B_2 = 10$ gives the formula.

For $n(\beta) \le 4$ we need $X^2 + Y^2 \le 106$. So $|X| \le 10$ and $|Y| \le 10$, and $a \in \{-2, -1, 0, 1\}$, $b \in \{-1, 0, 1\}$. The pairs with $a + b$ even and $n(\beta) \le 4$ are:

| $(a, b)$ | $(X, Y)$ | $n(\beta)$ | $d(3\beta)$ |
| --- | --- | --- | --- |
| $(0, 0)$ | $(3, 1)$ | $0$ | $1$ |
| $(-1, -1)$ | $(-3, -5)$ | $1$ | $-10$ |
| $(-1, 1)$ | $(-3, 7)$ | $2$ | $35$ |
| $(-2, 0)$ | $(-9, 1)$ | $3$ | $-30$ |
| $(1, -1)$ | $(9, -5)$ | $4$ | $-105$ |

So $\varphi^{10} = 1 - 10q + 35q^2 - 30q^3 - 105q^4 + \cdots$. The term $-10q$ agrees with the left side, where the coefficient of $q$ is $-10$.
:::

::: solution exr:macd-cube-root
*The homomorphism.* With the normalized form, $\dot\rho = \alpha_1 + \alpha_2$ and $(\lambda \mid \dot\rho) = \langle \lambda, \alpha_1^\vee \rangle + \langle \lambda, \alpha_2^\vee \rangle \in \mathbb{Z}$ for $\lambda \in \dot\Lambda$. So $\psi(e^\lambda) = \omega^{(\lambda \mid \dot\rho)}$ defines a ring homomorphism $\psi : \mathbb{Z}[\dot\Lambda] \to \mathbb{Z}[\omega]$. Applied to each coefficient, it maps an infinite product of factors $1 + O(q^n)$ to the product of the images, as $\operatorname{ev}$ does in @sec:macd-eta.

*The left side.* The value $(\alpha \mid \dot\rho)$ is the height of $\alpha$. The roots $\alpha_1$, $\alpha_2$, $-(\alpha_1 + \alpha_2)$ give $\omega$, and $-\alpha_1$, $-\alpha_2$, $\alpha_1 + \alpha_2$ give $\omega^2$. Since $(1 - \omega x)(1 - \omega^2x) = (1 - x^3)/(1 - x)$, the factor of $n$ becomes
$$ (1 - q^n)^2 (1 - \omega q^n)^3 (1 - \omega^2q^n)^3 = \frac{(1 - q^{3n})^3}{1 - q^n} . $$
So the left side becomes $\varphi(q^3)^3/\varphi(q)$.

*The right side.* By @def:macd-chi and @lem:macd-chi, $J(\dot\rho)\,\dot\chi(\lambda) = J(\lambda + \dot\rho)$. For $\nu \in \dot Q$ we have $(\dot w\nu \mid \dot\rho) = (\nu \mid \dot w^{-1}\dot\rho)$. So $\psi(J(\nu)) = \psi_\nu(J(\dot\rho))$, where $\psi_\nu(e^\lambda) = \omega^{(\lambda \mid \nu)}$. The denominator identity @prop:wchf-denominator, in the form @eq:wchf-denominator, gives
$$ \psi(J(\nu)) = \omega^{(\dot\rho \mid \nu)} \prod_{\alpha \in \dot\Delta_+} \big(1 - \omega^{-(\alpha \mid \nu)}\big) . $$
For $\nu = \dot\rho + 3\beta$ with $\beta \in \dot Q$, all the exponents agree modulo $3$ with those for $\nu = \dot\rho$. So $\psi(J(\dot\rho + 3\beta)) = \psi(J(\dot\rho))$. This value is $\omega^2(1 - \omega^2)^2(1 - \omega) \ne 0$, and $\mathbb{Z}[\omega]$ is a domain. So $\psi(\dot\chi(3\beta)) = 1$ for every $\beta$.

With $M = \dot Q$ and $n(\beta)$ from @exr:macd-phi8-pairs, the right side becomes $\sum_{a, b} q^{3(a^2 - ab + b^2) + a + b}$. Its first coefficients are $1, 1, 2, 0, 2, 1, 2, 0, 1, 2, 2, 0$.
:::

::: solution exr:macd-quintuple-triple
Let $Q$ be the left side of @eq:macd-quintuple, in $\mathbb{Z}[z, z^{-1}][\![q]\!]$. Put $u = q/z$ and $v = z$ in @eq:macd-triple, and replace $j$ by $-j$, as in @exr:macd-cube-derivative:
$$ \Theta_1 = \prod_{n \ge 1} (1 - q^n)(1 - zq^{n-1})(1 - z^{-1}q^n) = \sum_{j \in \mathbb{Z}} (-1)^j z^j q^{j(j-1)/2} . $$
Put $x = z^2$ in @eq:macd-jacobi-form:
$$ \Theta_2 = \prod_{n \ge 1} (1 - q^{2n})(1 - z^2q^{2n-1})(1 - z^{-2}q^{2n-1}) = \sum_{k \in \mathbb{Z}} (-1)^k z^{2k} q^{k^2} . $$
Then $\prod_{n \ge 1}(1 - q^{2n}) \cdot Q = \Theta_1\Theta_2$.

*The coefficient of $z^N$.* It comes from the pairs with $j = N - 2k$. The sign is $(-1)^{N - 2k + k} = (-1)^{N + k}$, and the exponent is
$$ \frac{(N - 2k)(N - 2k - 1)}{2} + k^2 = 3k^2 - (2N - 1)k + \frac{N(N - 1)}{2} . $$
Write $N = 3m + r$ with $r \in \{0, 1, 2\}$ and $k = m + t$. A short computation gives the exponent $3t^2 + (1 - 2r)t + C$, where $C = \frac{N(N - 1)}{2} - 3m^2 - (2r - 1)m$. So the coefficient of $z^N$ is
$$ (-1)^{N + m} q^C \sum_{t \in \mathbb{Z}} (-1)^t q^{3t^2 + (1 - 2r)t} . $$

*The inner sums.* For $r = 2$ the exponent is $3t^2 - 3t$. The map $t \mapsto 1 - t$ keeps it and changes the sign, and it has no fixed point. So the sum is $0$.

For $r = 0$, put $u = q^4$ and $v = q^2$ in @eq:macd-triple. The term of $t$ gets the exponent $4T_t + 2T_{t-1} = 3t^2 + t$. The factors become $1 - q^{6n-2}$, $1 - q^{6n-4}$ and $1 - q^{6n}$, so the product is $\prod_{n \ge 1}(1 - q^{2n})$. For $r = 1$, put $u = q^2$ and $v = q^4$. The exponent is $3t^2 - t$, and the product is the same.

*The result.* The series $\prod_{n \ge 1}(1 - q^{2n})$ has the constant term $1$, so it is a unit, and we may divide by it. So only the powers $z^{3m}$ and $z^{3m+1}$ occur in $Q$. For $N = 3m$, $C = m(3m - 1)/2$ and the sign is $+$. For $N = 3m + 1$, $C = m(3m + 1)/2$ and the sign is $-$. So
$$ Q = \sum_{m \in \mathbb{Z}} \Big( q^{m(3m-1)/2} z^{3m} - q^{m(3m+1)/2} z^{3m+1} \Big) . $$
With $k = m$ in the first term and $k = -m$ in the second, this is the right side of @eq:macd-quintuple.
:::

::: solution exr:macd-lean-euler
The product $\prod_{n \ge 1}(1 - X^n)$ is written as `∏' n : ℕ, (1 - X ^ (n + 1))`. Rewrite it with `tprod_one_sub_X_pow`, write $5$ as `pentagonal 2` and $2$ as `pentagonal (-1)`, and use the coefficient lemma. The signs come from `Int.negOnePow_even` and `Int.negOnePow_odd`.

```lean
import Mathlib.Combinatorics.Enumerative.Pentagonal.PowerSeries

open PowerSeries PowerSeries.WithPiTopology

variable {R : Type*} [CommRing R] [TopologicalSpace R] [T2Space R]

/-- The coefficient of `X ^ 5` in Euler's product is `1` (the case `j = 2`). -/
example : (∏' n : ℕ, (1 - X ^ (n + 1) : R⟦X⟧)).coeff 5 = 1 := by
  rw [tprod_one_sub_X_pow, show (5 : ℕ) = pentagonal 2 by decide,
    coeff_pentagonalSeries_pentagonal, Int.negOnePow_even 2 ⟨1, rfl⟩]
  simp

/-- The coefficient of `X ^ 2` is `-1` (the case `j = -1`). -/
example : (∏' n : ℕ, (1 - X ^ (n + 1) : R⟦X⟧)).coeff 2 = -1 := by
  rw [tprod_one_sub_X_pow, show (2 : ℕ) = pentagonal (-1) by decide,
    coeff_pentagonalSeries_pentagonal, Int.negOnePow_odd (-1) ⟨-1, rfl⟩]
  simp
```

Here `pentagonal 2 = 5` and `pentagonal (-1) = 2` are computations with integers, and `Even 2` and `Odd (-1)` have the witnesses $2 = 1 + 1$ and $-1 = 2 \cdot (-1) + 1$. This file has not yet been compiled with Lean. If `decide` does not close the two computations, `by norm_num [pentagonal]` is another way.
:::
