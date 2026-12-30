---
title: Solutions
---

## Check yourself

::: answer chk:qmcd-opening

1. The grid has only $k$ distinct values of $x_1$, the centres $(2i - 1)/(2k)$, each $k$ times. The $k^2$ random points have $k^2$ distinct values of $x_1$ with probability 1.
2. $\sigma_5^2 = 0.482828$, so $\sigma_5 = 0.6949$, and the root mean square error is $0.6949/\sqrt{2^{14}} = 0.6949/128 = 5.43 \cdot 10^{-3}$.
3. The factor is $1.05 \cdot 10^{-2}/2.04 \cdot 10^{-5} = 515$, while $n$ grows by $2^{10} = 1024$. Since $\ln 515/\ln 1024 = 0.90$, the error behaves like $n^{-0.90}$ over this range.
:::

::: answer chk:qmcd-discrepancy

1. By @prop:qmcd-one-dimension, $x_{(i)} - (2i - 1)/(2n) = -1/(2n)$ for all $i$, so $D^*_n = 1/(2n) + 1/(2n) = 1/n$.
2. The step function $s$ is built from the cells $B_k$, and most cells do not have a corner at $0$. The bound for a cell comes from writing its indicator as a signed sum of $2^d$ indicators of boxes $[0, e)$.
3. With $n = 1$ and $x = 0$ the three terms are $3^{-d}$, $-2 \cdot 2^{-d}$ and $1$. So $D_2 = \sqrt{1 - 2^{1-d} + 3^{-d}}$, which is $1/\sqrt{3}$ for $d = 1$ and tends to $1$ as $d$ grows.
:::

::: answer chk:qmcd-koksma

1. $f$ is increasing, so $V(f) = f(1) - f(0) = e - 1$. The midpoints have $D^*_n = 1/(2n)$, and the bound is $(e - 1)/(2n)$.
2. $\partial_1 f = \partial_2 f = 1$ and $\partial_1 \partial_2 f = 0$. So $V_{\mathrm{HK}}(f) = 1 + 1 + 0 = 2$.
3. The term of $u = \emptyset$ in the expansion of $f$ is the constant $f(1, \dots, 1)$. Its average over the points and its integral are both $f(1, \dots, 1)$, so it cancels in the error.
:::

::: answer chk:qmcd-halton

1. $5 = 12_3$, so $\varphi_3(5) = 2/3 + 1/9 = 7/9$. $12 = 1100_2$, with the digits $0, 0, 1, 1$ from the lowest, so $\varphi_2(12) = 1/8 + 1/16 = 3/16$.
2. The proof needs the Chinese remainder theorem: the conditions on $i$ modulo $b_1^{k_1}, \dots, b_d^{k_d}$ must combine to one condition modulo the product. With the bases 2 and 4 they do not. The point $i$ has $\varphi_2(i) < 1/2$ exactly when $i$ is even, and then the first base-4 digit of $i$ is 0 or 2. So no point lies in the box $[0, \frac{1}{2}) \times [\frac{1}{4}, \frac{1}{2})$ of area $1/8$, and the sequence is not equidistributed.
3. For $n = 2^k$ the points are $0, 2^{-k}, \dots, 1 - 2^{-k}$ in another order, and @prop:qmcd-one-dimension gives $n D^*_n = 1$. The program finds $n D^*_n > 1$ for all other $n \le 1024$.
:::

::: answer chk:qmcd-lower

1. $2^7 = 128 \le 200 < 256 = 2^8$, so $m = 8$. Each shape has $2^8 = 256$ rectangles, and at least $256 - 100 = 156$ of them are empty.
2. On an empty rectangle each point term is a function of one variable, by Step 2 of the proof of @thm:qmcd-roth, and part 3 of @lem:qmcd-haar applies. If $x_i \in R$, the term $\mathbb{1}\{x_{i1} < a_1\} \mathbb{1}\{x_{i2} < a_2\}$ jumps in both variables inside $R$. It is not a sum $\alpha(a_1) + \beta(a_2)$ there, and its Haar coefficient is not zero in general.
3. In one dimension there is only one shape of interval of length $2^{-m}$. The sum over the $m + 1$ shapes, which gives the factor $\sqrt{m + 1}$, has only one term, so the method gives only $D_2 \ge c/n$.
:::

::: answer chk:qmcd-nets

1. The shapes are the triples $(k_1, k_2, k_3)$ of integers $k_j \ge 0$ with the sum 3. There are $\binom{5}{2} = 10$ of them, and each has $2^3 = 8$ intervals, so there are 80 intervals.
2. These are the points with $16 x_{i1} \in \{0, 1, 2, 3\}$. From the list in @sec:qmcd-nets they are $(0, 0)$, $(1, 8)$, $(2, 4)$ and $(3, 12)$, times $1/16$. The values $16 x_{i2} = 0, 8, 4, 12$ lie in the quarters $0, 2, 1, 3$ of $[0, 16)$, one in each.
3. The polynomial is $x^2 + x + 1$, so $e = 2$, $a_1 = 1$, and $m_k = 2 m_{k-1} \oplus 4 m_{k-2} \oplus m_{k-2}$. With $m_2 = 3$ and $m_3 = 3$ we get $m_4 = 6 \oplus 12 \oplus 3 = 0110 \oplus 1100 \oplus 0011 = 1001$ in binary, so $m_4 = 9$.
:::

::: answer chk:qmcd-lattice

1. The points are $(0, 0)$, $(\frac{1}{5}, \frac{2}{5})$, $(\frac{2}{5}, \frac{4}{5})$, $(\frac{3}{5}, \frac{1}{5})$ and $(\frac{4}{5}, \frac{3}{5})$. The vector $h = (-2, 1)$ has $h \cdot z = 0$, and $h = (1, 2)$ has $h \cdot z = 5$; both lie in $L^\perp$.
2. With $z = (1, 1)$ all points lie on the diagonal $x_1 = x_2$, and $h = (1, -1)$ has $h \cdot z = 0$. So $\cos(2 \pi (x_1 - x_2)) = 1$ at every point, and the rule gives 1, while the integral is 0.
3. In the case where $n$ does not divide $h_s$. There the map $y \mapsto -h_s y$ must be a bijection of the nonzero residues modulo $n$, so that the mean over $y$ becomes a mean over all nonzero $c$. This needs $h_s$ to be invertible modulo $n$, which holds for every such $h_s$ when $n$ is prime.
:::

::: answer chk:qmcd-randomized

1. The $n$ values $f(\{x_i + \Delta\})$ come from one shift, so they are dependent, and their sample variance is an estimate of $\operatorname{Var} f(X)$ for one uniform $X$. That is the variance of plain Monte Carlo. The rule has the variance of part 2, which can be much smaller. An honest estimate needs independent replicates.
2. The ten shifts use $10 \cdot 1021 = 10210$ values, and the Monte Carlo run also uses $N = 10210$ values.
3. The net property depends on where the points lie with respect to the borders of the elementary intervals, and a shift moves the points across these borders. Owen's scrambling maps each elementary interval onto an elementary interval of the same shape, as a bijection of the intervals of each shape. So the number of points in each interval of each shape is kept.
:::

::: answer chk:qmcd-next

1. The program gives the share $0.999671$ for the parts of order at most 2, so the share of order 3 or more is $1 - 0.999671 = 3.29 \cdot 10^{-4}$.
2. Coordinate $j$ of the Halton points uses the $j$th prime as its base, and large bases give poor two-dimensional projections, as in @fig:qmcd-halton-projections. The CBC lattice chooses each new coordinate to fit the weights.
3. $\sum_j 1/j^2 = \zeta(2) < \infty$, so the condition holds for $\gamma_j = 1/j^2$. The harmonic series $\sum_j 1/j$ diverges, so it fails for $\gamma_j = 1/j$.
:::

## Exercises

::: solution exr:qmcd-radical-13
$13 = 1101_2$, with the digits $1, 0, 1, 1$ from the lowest. So $\varphi_2(13) = \frac{1}{2} + \frac{0}{4} + \frac{1}{8} + \frac{1}{16} = \frac{11}{16}$. $13 = 111_3$, so $\varphi_3(13) = \frac{1}{3} + \frac{1}{9} + \frac{1}{27} = \frac{13}{27}$. Next, $5/16 = 0.0101_2$, so the digits of $i$ from the lowest are $0, 1, 0, 1$, and $i = 2 + 8 = 10$.
:::

::: solution exr:qmcd-equal-spacing
The points are already in increasing order, with $x_{(i)} = c + (i - 1)/n$. So $x_{(i)} - (2i - 1)/(2n) = c - 1/(2n)$ for every $i$, and @prop:qmcd-one-dimension gives $D^*_n = \frac{1}{2n} + \lvert c - \frac{1}{2n} \rvert$. The smallest value is $1/(2n)$, at $c = 1/(2n)$: the midpoints.
:::

::: solution exr:qmcd-koksma-exp
The first 16 points are $\varphi_2(0), \dots, \varphi_2(15)$. They are the numbers $i/16$, $i = 0, \dots, 15$, in another order, so $D^*_{16} = 1/16$ by @exr:qmcd-equal-spacing with $c = 0$. Since $e^x$ is increasing, $V(f) = e - 1$, and the bound is $(e - 1)/16 = 0.107393$. The rule is a geometric sum:

$$ Q_{16}(f) = \frac{1}{16} \sum_{i=0}^{15} e^{i/16} = \frac{1}{16} \, \frac{e - 1}{e^{1/16} - 1} = 1.665145 . $$

So the error is $1.665145 - 1.718282 = -0.053137$, and the bound is too large by the factor $2.02$. The points are the left end points of the 16 cells. The left rectangle rule has the error of about $-(f(1) - f(0))/(2n) = -0.0537$, which is half of the bound.
:::

::: solution exr:qmcd-fibonacci-13
The pairs $(k, 8k \bmod 13)$ are $(0, 0)$, $(1, 8)$, $(2, 3)$, $(3, 11)$, $(4, 6)$, $(5, 1)$, $(6, 9)$, $(7, 4)$, $(8, 12)$, $(9, 7)$, $(10, 2)$, $(11, 10)$ and $(12, 5)$. The point is the pair divided by 13.

$L^\perp$ is the set of $h$ with $h_1 + 8 h_2 \equiv 0 \pmod{13}$. If $h_2 = 0$ or $h_1 = 0$, then 13 divides the other entry, and the product is at least 13. For $h_2 = \pm 1$ we need $h_1 \equiv \pm 5$, for $h_2 = \pm 2$ we need $h_1 \equiv \mp 3$, for $h_2 = \pm 3$ we need $h_1 \equiv \pm 2$, and for $h_2 = \pm 4$ we need $h_1 \equiv \mp 6$. The products are at least 5, 6, 6 and 24. Larger $\lvert h_2 \rvert$ give products of at least 5. So the smallest product is 5, at $h = \pm(5, 1)$ and $h = \pm(1, -5)$.

With $\alpha = 1$, $\gamma_1 = \gamma_2 = 1$ and $\omega(x) = 12 \zeta(2) (x^2 - x + \frac{1}{6})$, (1) of @sec:qmcd-lattice reads

$$ e_{13}^2(z) = -1 + \frac{1}{13} \sum_{k=0}^{12} \big( 1 + \omega(k/13) \big) \big( 1 + \omega(\{8k/13\}) \big) . $$

The program gives $e_{13}^2(z) = 0.475864$, and the error of the rule on $f^\star$ is the same number.
:::

::: solution exr:qmcd-lower-half
Let $y_i = x_{i1}$ be the first coordinates. For $a = (t, 1, \dots, 1)$ with $t \in [0, 1]$, the box $[0, a)$ is $[0, t) \times [0, 1)^{d-1}$. It holds the points with $y_i < t$, and its volume is $t$. So $\delta(a)$ is the local discrepancy of the points $y_i$ in $[0, 1)$ at $t$. Hence $D^*_n$ of the points $x_i$ is at least $D^*_n$ of the points $y_i$. By @prop:qmcd-one-dimension that is at least $1/(2n)$.
:::

::: solution exr:qmcd-warnock-one-dim
Write $y_i = x_{(i)}$. In the double sum, $y_i$ is the larger of the pair $(y_i, y_k)$ for $k < i$, for the pairs in both orders, and for $k = i$: that is $2i - 1$ pairs. So

$$ \frac{1}{n^2} \sum_{i, k} \big( 1 - \max(y_i, y_k) \big) = 1 - \frac{1}{n^2} \sum_{i=1}^n (2i - 1) y_i . $$

With the middle term $-\frac{1}{n} \sum_i (1 - y_i^2) = -1 + \frac{1}{n} \sum_i y_i^2$, the formula of @prop:qmcd-l2-formula gives

$$ D_2^2 = \frac{1}{3} + \frac{1}{n} \sum_{i=1}^n \Big( y_i^2 - \frac{(2i - 1) y_i}{n} \Big) = \frac{1}{3} + \frac{1}{n} \sum_{i=1}^n \Big( y_i - \frac{2i - 1}{2n} \Big)^2 - \frac{1}{4 n^3} \sum_{i=1}^n (2i - 1)^2 . $$

Since $\sum_{i=1}^n (2i - 1)^2 = n (4n^2 - 1)/3$, the last term is $-\frac{1}{3} + \frac{1}{12 n^2}$, which gives the formula. The sum of squares is $0$ exactly when $y_i = (2i - 1)/(2n)$ for all $i$. So the midpoints are the only best set, and $D_2 = 1/(\sqrt{12} \, n)$. For one point at $1/2$ the program gives $D_2 = 0.288675 = 1/\sqrt{12}$.
:::

::: solution exr:qmcd-hk-variation
For $f = x_1 x_2$: $\partial_1 f(x_1; 1) = x_2 = 1$ on the face $x_2 = 1$, with the integral 1. In the same way the term of $u = \{2\}$ is 1. Last, $\partial_1 \partial_2 f = 1$, with the integral 1. So $V_{\mathrm{HK}}(f) = 3$. The worked example of @sec:qmcd-koksma uses this value.

For $g$, take the $k$ squares with the lower left corners $(a_1, a_2) = (i/k, (k - 1 - i)/k)$, $i = 0, \dots, k - 1$. They lie along the line $x_1 + x_2 = 1$, with $a_1 + a_2 = 1 - \frac{1}{k}$. At the four corners, $x_1 + x_2$ takes the values $1 + \frac{1}{k}$, $1$, $1$ and $1 - \frac{1}{k}$. So $g$ takes the values $0, 1, 1, 1$, and the term of the square is $\lvert 0 - 1 - 1 + 1 \rvert = 1$. The sum over all $k^2$ squares is at least $k$. As $k$ is arbitrary, the variation of Vitali is infinite, and so is $V_{\mathrm{HK}}(g)$.
:::

::: solution exr:qmcd-vdc-sequence
Fix $m \ge 0$ and $l \ge 0$. An index of the block is $i = l b^m + r$ with $0 \le r < b^m$. The lowest $m$ digits of $i$ are the digits $a_0, \dots, a_{m-1}$ of $r$, and the higher digits are those of $l$. So

$$ \varphi_b(i) = \varphi_b(r) + b^{-m} \varphi_b(l) , \qquad \varphi_b(r) = \sum_{k < m} a_k b^{-k-1} = c_r b^{-m} , \quad c_r = \sum_{k < m} a_k b^{m-1-k} . $$

Since $0 \le \varphi_b(l) < 1$, the point $\varphi_b(i)$ lies in $[c_r b^{-m}, (c_r + 1) b^{-m})$. The map $r \mapsto c_r$ reverses the $m$ digits, so it is a bijection of $\{0, \dots, b^m - 1\}$. Hence each elementary interval of length $b^{-m}$ holds exactly one point of the block. In $d = 1$ these are all the elementary intervals of volume $b^{-m}$, so the block is a $(0, m, 1)$-net.
:::

::: solution exr:qmcd-dual-lattice
If $h \cdot z \equiv 0$ and $h' \cdot z \equiv 0$, then $(h - h') \cdot z \equiv 0$, and $0 \in L^\perp$. So $L^\perp$ is a subgroup. For $g \in \mathbb{Z}^d$, $(n g) \cdot z = n (g \cdot z) \equiv 0$, so $n \mathbb{Z}^d \subseteq L^\perp$. Now fix $h_2, \dots, h_d$ in $\{0, \dots, n - 1\}$. The condition is $h_1 z_1 \equiv -(h_2 z_2 + \dots + h_d z_d) \pmod{n}$. Since $z_1$ has an inverse modulo $n$, it has exactly one solution $h_1 \in \{0, \dots, n - 1\}$. So there are $n^{d-1}$ points.
:::

::: solution exr:qmcd-trig-polynomial
With $h = (5, 1)$, $f(x) = 1 + \frac{1}{2} e^{2 \pi i h \cdot x} + \frac{1}{2} e^{-2 \pi i h \cdot x}$. So $\hat{f}(0) = 1$ and $\hat{f}(\pm h) = \frac{1}{2}$. Since $h \cdot z = 5 + 8 = 13$, both $\pm h$ lie in $L^\perp$, and @prop:qmcd-lattice-error gives the error $\frac{1}{2} + \frac{1}{2} = 1$. So $Q_{13}(f) = 2$ and $\pi(f) = \hat{f}(0) = 1$. Directly: $5 x_{k1} + x_{k2} \equiv 13k/13 = k$ modulo 1, so $f(x_k) = 1 + \cos(2 \pi k) = 2$ at every point.

For a trigonometric polynomial with frequencies $h$ of product $\max(1, \lvert h_1 \rvert) \max(1, \lvert h_2 \rvert) < 5$, no nonzero frequency lies in $L^\perp$, by @exr:qmcd-fibonacci-13. So the sum in @prop:qmcd-lattice-error is empty, and the rule is exact.
:::

::: solution exr:qmcd-shift-structure
1. The torus $[0, 1)^d$ is a group under addition modulo 1. Since $\{kz/n\} + \{k'z/n\} = \{(k + k')z/n\}$ modulo 1, and $(k + k')$ can be taken modulo $n$, $P$ is a subgroup with $n$ elements. $P + \Delta$ is the set $\{p + \Delta : p \in P\}$ modulo 1, a coset of $P$.
2. The series $\sum_h \hat{f}(h) e^{2 \pi i h \cdot y}$ has period 1 in each coordinate and equals $f$ on $[0, 1]^d$. So $g(x) = f(\{x + \Delta\})$ equals $\sum_h \hat{f}(h) e^{2 \pi i h \cdot \Delta} e^{2 \pi i h \cdot x}$, with $\hat{g}(h) = \hat{f}(h) e^{2 \pi i h \cdot \Delta}$ and $\sum_h \lvert \hat{g}(h) \rvert < \infty$. Also $\pi(g) = \hat{g}(0) = \hat{f}(0) = \pi(f)$. @prop:qmcd-lattice-error, applied to $g$, gives the error $\sum_{h \in L^\perp \setminus 0} \hat{f}(h) e^{2 \pi i h \cdot \Delta}$.
3. By @prop:qmcd-one-dimension the set $\{0, \frac{1}{2}\}$ has $D^*_2 = \frac{1}{4} + \max(\frac{1}{4}, \frac{1}{4}) = \frac{1}{2}$. Its shift $\{\frac{1}{4}, \frac{3}{4}\}$ is the midpoint set, with $D^*_2 = \frac{1}{4}$.
:::

::: solution exr:qmcd-cbc-1021
The program gives

$$ z = (1, 374, 428, 453, 240, 251, 311, 183, 149, 42, 487, 206, 357, 393, 286, 467, 76, 69, 347, 158) . $$

It gives $e_n^2(z) = 3.9959 \cdot 10^{-3}$, so $e_n(z) = 6.3213 \cdot 10^{-2}$. At $\lambda = 1$ the bound of @thm:qmcd-cbc is $(\prod_{j \le 20} (1 + 2 \zeta(2)/j^2) - 1)/1020 = 2.0884 \cdot 10^{-2}$, so $e_n \le 0.14451$. On the grid $\lambda = 0.501, \dots, 1$ the bound is smallest at $\lambda = 1$. All 100 random vectors with $z_1 = 1$, drawn with the seed (2026, 20), have a larger $e_n$. The bound is about five times $e_n^2$: it is a bound for the mean over the choices of $z_s$, and the construction takes the best choice.
:::

::: solution exr:qmcd-halton-one-dim
Let $n = \sum_{k=0}^K a_k b^k$. Cut the indices $0, \dots, n - 1$ into consecutive blocks: first $a_K$ blocks of length $b^K$, then $a_{K-1}$ blocks of length $b^{K-1}$, and so on down to $a_0$ blocks of length 1. Each block of length $b^k$ starts at a multiple of $b^k$, because all the earlier lengths are multiples of $b^k$. So it is a block $l b^k, \dots, (l + 1) b^k - 1$, and by @exr:qmcd-vdc-sequence it is a $(0, k, 1)$-net. There are $s_b(n)$ blocks.

Let $N = b^k$, let $B$ be a $(0, k, 1)$-net and $a \in [0, 1]$. Write $Na = q + \theta$ with $q$ an integer and $0 \le \theta < 1$. The intervals $[c/N, (c + 1)/N)$ with $c < q$ lie in $[0, a)$ and hold $q$ points. The interval with $c = q$ holds one more point, which may or may not lie in $[0, a)$; if $\theta = 0$, it lies outside $[0, a)$. So $A_B([0, a)) - Na$ is $-\theta$ or $1 - \theta$ when $\theta > 0$, and $0$ when $\theta = 0$. Its absolute value is at most 1.

Sum over the blocks: $\lvert A([0, a)) - na \rvert \le \sum_B \lvert A_B([0, a)) - \lvert B \rvert a \rvert \le s_b(n)$. So $n D^*_n \le s_b(n)$. For $n = b^k$ the points are $0, b^{-k}, \dots, 1 - b^{-k}$ in another order, and @exr:qmcd-equal-spacing with $c = 0$ gives $n D^*_n = 1 = s_b(n)$. Since $s_b(n) \le (b - 1)(\log n/\log b + 1)$, this is sharper than @prop:qmcd-van-der-corput. The program checks the bound for all $n \le 1024$ in base 2, $n \le 729$ in base 3 and $n \le 625$ in base 5.
:::

::: solution exr:qmcd-roth-two
$2^2 = 4 \le 2n = 4 < 8$, so $m = 3$. The four shapes $r = 0, 1, 2, 3$ have rectangles of the sides $2^{-r}$ and $2^{-(3-r)}$, eight of each shape. The two points lie in different rectangles of each shape, since their coordinates differ by $\frac{1}{2}$. So $E_r = 6$ and $E = 24$, and (1) gives

$$ D_2 \ge \frac{2^{-9/2} \sqrt{24}}{16} = 0.01353 . $$

The theorem itself gives $\sqrt{4}/(64 \sqrt{2} \cdot 2) = 0.01105$, and $c \sqrt{\ln 2}/2 = 0.00552$. For Warnock's formula: each point has $\frac{1 - x_1^2}{2} \cdot \frac{1 - x_2^2}{2} = \frac{15}{32} \cdot \frac{7}{32} = \frac{105}{1024}$. The terms $i = k$ of the double sum are $\frac{3}{4} \cdot \frac{1}{4} = \frac{3}{16}$, and the two terms $i \ne k$ are $\frac{1}{4} \cdot \frac{1}{4} = \frac{1}{16}$. So

$$ D_2^2 = \frac{1}{9} - \frac{210}{1024} + \frac{1}{4} \cdot \frac{8}{16} = 0.031033 , \qquad D_2 = 0.17616 . $$

The bound (1) is 13 times too small. The program searched all pairs of points on the grid $((i + \frac{1}{2})/40, (j + \frac{1}{2})/40)$. The smallest $D_2$ there is $0.14691$, at the points $(14.5, 14.5)/40$ and $(32.5, 33.5)/40$. So for $n = 2$ the inequality $D_2 \ge c' \sqrt{\ln n}/n$ can hold only with $c' \le 2 \cdot 0.14691/\sqrt{\ln 2} = 0.353$, against $c = 0.013$ in the theorem.
:::

::: solution exr:qmcd-schmidt-sequence
1. Take $a, \beta \in [0, 1]$. The point $(x_i, i/N)$ lies in $[0, a) \times [0, \beta)$ when $x_i < a$ and $i < N\beta$. Let $n = \lceil N\beta \rceil$, the number of $i < N$ with $i < N\beta$; then $0 \le n - N\beta < 1$ and $n \le N$. The count is $A_n([0, a))$, the count among the first $n$ terms of the sequence. So

$$ \lvert A_n([0, a)) - N a \beta \rvert \le \lvert A_n([0, a)) - n a \rvert + a \lvert n - N\beta \rvert \le n D^*_n + 1 , $$

with $n D^*_n = 0$ for $n = 0$. Take the supremum over $a$ and $\beta$.

2. Schmidt's theorem gives $N D^*_N(P_N) \ge c \log N$ for $N \ge 2$. With part 1, $\max_{n \le N} n D^*_n \ge c \log N - 1$. Suppose that $n D^*_n < c \log n - 1$ for all $n > n_0$, and let $M = \max_{n \le n_0} n D^*_n$. Take $N$ with $c \log N - 1 > M$. The maximum over $n \le N$ is at least $c \log N - 1$, so it is taken at some $n > n_0$. There $n D^*_n < c \log n - 1 \le c \log N - 1$, a contradiction.
:::

::: solution exr:qmcd-lean-radical-inverse
Two lemmas do the work. First, a list of digits below $b$ has its value in $[0, 1)$, by induction on the list: $(a + r)/b < 1$ when $a \le b - 1$ and $r < 1$. Second, $\varphi_b(n) = ((n \bmod b) + \varphi_b(\lfloor n/b \rfloor))/b$, from `Nat.digits_def'`. For injectivity, use strong induction on $i + j$. If $\varphi_b(i) = \varphi_b(j)$, then the integer parts of $b \varphi_b(i)$ and $b \varphi_b(j)$ agree, so $i \bmod b = j \bmod b$. The rest gives $\varphi_b(\lfloor i/b \rfloor) = \varphi_b(\lfloor j/b \rfloor)$, and $\lfloor i/b \rfloor + \lfloor j/b \rfloor < i + j$.

```lean
import Mathlib

noncomputable def radInvList (b : ℕ) : List ℕ → ℝ
  | [] => 0
  | a :: l => ((a : ℝ) + radInvList b l) / b

noncomputable def radInv (b i : ℕ) : ℝ := radInvList b (Nat.digits b i)

theorem radInvList_mem (b : ℕ) (hb : 2 ≤ b) :
    ∀ l : List ℕ, (∀ a ∈ l, a < b) → radInvList b l ∈ Set.Ico (0 : ℝ) 1
  | [], _ => by simp [radInvList]
  | a :: l, h => by
    have ha : a < b := h a (by simp)
    obtain ⟨h0, h1⟩ := radInvList_mem b hb l (fun x hx => h x (by simp [hx]))
    have hb0 : (0 : ℝ) < b := by exact_mod_cast (by omega : 0 < b)
    have ha' : (a : ℝ) + 1 ≤ b := by exact_mod_cast ha
    rw [radInvList]
    refine ⟨div_nonneg (add_nonneg (Nat.cast_nonneg a) h0) hb0.le, ?_⟩
    rw [div_lt_one hb0]
    linarith

theorem radInv_mem (b i : ℕ) (hb : 2 ≤ b) : radInv b i ∈ Set.Ico (0 : ℝ) 1 :=
  radInvList_mem b hb _ (fun _ hd => Nat.digits_lt_base (by omega) hd)

theorem radInv_step (b n : ℕ) (hb : 2 ≤ b) :
    radInv b n = (((n % b : ℕ) : ℝ) + radInv b (n / b)) / b := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · simp [radInv, radInvList]
  · simp only [radInv, Nat.digits_def' (by omega : 1 < b) hn, radInvList]

theorem radInv_injective (b : ℕ) (hb : 2 ≤ b) : Function.Injective (radInv b) := by
  have key : ∀ s i j : ℕ, i + j = s → radInv b i = radInv b j → i = j := by
    intro s
    induction s using Nat.strong_induction_on with
    | _ s ih =>
      intro i j hs hij
      rcases Nat.eq_zero_or_pos s with hs0 | hpos
      · omega
      have hb0 : (0 : ℝ) < b := by exact_mod_cast (by omega : 0 < b)
      rw [radInv_step b i hb, radInv_step b j hb, div_left_inj₀ hb0.ne'] at hij
      obtain ⟨hi0, hi1⟩ := radInv_mem b (i / b) hb
      obtain ⟨hj0, hj1⟩ := radInv_mem b (j / b) hb
      have hm : i % b = j % b := by
        have h3 : ((i % b : ℕ) : ℝ) < ((j % b : ℕ) : ℝ) + 1 := by linarith
        have h4 : ((j % b : ℕ) : ℝ) < ((i % b : ℕ) : ℝ) + 1 := by linarith
        have h5 : i % b < j % b + 1 := by exact_mod_cast h3
        have h6 : j % b < i % b + 1 := by exact_mod_cast h4
        omega
      have hr : radInv b (i / b) = radInv b (j / b) := by
        rw [hm] at hij
        linarith
      have hlt : i / b + j / b < s := by
        have hi := Nat.div_le_self i b
        have hj := Nat.div_le_self j b
        rcases Nat.eq_zero_or_pos i with hi0' | hi0'
        · have := Nat.div_lt_self (by omega : 0 < j) (by omega : 1 < b)
          omega
        · have := Nat.div_lt_self hi0' (by omega : 1 < b)
          omega
      have hq : i / b = j / b := ih _ hlt (i / b) (j / b) rfl hr
      calc i = b * (i / b) + i % b := (Nat.div_add_mod i b).symm
        _ = b * (j / b) + j % b := by rw [hq, hm]
        _ = j := Nat.div_add_mod j b
  exact fun i j h => key _ i j rfl h
```
:::
