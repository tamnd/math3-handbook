---
title: Digital nets
---

The proof of the Halton bound counted points in boxes whose sides are intervals of the form $[c b^{-k}, (c + 1) b^{-k})$. A net is a set of points for which these counts are exact, for all boxes of a given volume at once. Nets in base 2 are the points that most quasi-Monte Carlo software uses.

## Elementary intervals and nets

::: definition def:qmcd-elementary-interval (Elementary interval) {lean="none: not in Mathlib"}
Let $b \ge 2$. An **elementary interval** in base $b$ is a box

$$ E = \prod_{j=1}^d \big[ c_j b^{-k_j}, (c_j + 1) b^{-k_j} \big) , \qquad k_j \ge 0 , \quad 0 \le c_j < b^{k_j} . $$

Its volume is $b^{-(k_1 + \dots + k_d)}$.
:::

In $d = 2$ and base 2, the elementary intervals of volume $1/16$ have five shapes: $1 \times \frac{1}{16}$, $\frac{1}{2} \times \frac{1}{8}$, $\frac{1}{4} \times \frac{1}{4}$, $\frac{1}{8} \times \frac{1}{2}$ and $\frac{1}{16} \times 1$. Each shape tiles the square with 16 boxes.

::: definition def:qmcd-digital-net (Nets, sequences and digital nets) {lean="none: not in Mathlib"}
Let $0 \le t \le m$ be integers.

1. A $(t, m, d)$**-net** in base $b$ is a list of $b^m$ points in $[0, 1)^d$ such that every elementary interval of volume $b^{t-m}$ holds exactly $b^t$ of the points.
2. A $(t, d)$**-sequence** in base $b$ is a sequence $x_0, x_1, \dots$ in $[0, 1)^d$ such that for all $m \ge t$ and $l \ge 0$ the block $x_{l b^m}, \dots, x_{(l+1) b^m - 1}$ is a $(t, m, d)$-net in base $b$.
3. Let $b$ be prime, and let $C_1, \dots, C_d$ be $m \times m$ matrices over the field $\mathbb{Z}_b$. For $0 \le i < b^m$ write $i = i_1 + i_2 b + \dots + i_m b^{m-1}$, compute $y = C_j (i_1, \dots, i_m)^{\mathsf{T}}$ modulo $b$, and put $x_{ij} = y_1 b^{-1} + \dots + y_m b^{-m}$. The points $x_0, \dots, x_{b^m - 1}$ form a **digital net** with the generating matrices $C_j$.
:::

These definitions follow Dick, Kuo and Sloan [@dick2013, Definitions 2.11 to 2.13]. The number $t$ measures the quality: a small $t$ means that the counts are exact on small boxes. The van der Corput sequence in base $b$ is a $(0, 1)$-sequence (@exr:qmcd-vdc-sequence); it is the digital sequence whose matrix is the identity. For a digital net, the point $x_i$ lies in an elementary interval exactly when some digits of the coordinates have given values. These are linear equations in the digits of $i$. Fix $k_1 + \dots + k_d = m - t$, and take the first $k_1$ rows of $C_1$, the first $k_2$ rows of $C_2$, and so on. The net is a $(t, m, d)$-net exactly when, for each such choice, these rows are linearly independent over $\mathbb{Z}_b$ [@dick2013, Lemma 2.14].

## A net with sixteen points

Take $b = 2$, $m = 4$ and the points $x_i = (\varphi_2(i), i/16)$ for $i = 0, \dots, 15$. Times 16, they are

$$ \begin{aligned} & (0, 0), (8, 1), (4, 2), (12, 3), (2, 4), (10, 5), (6, 6), (14, 7), \\ & (1, 8), (9, 9), (5, 10), (13, 11), (3, 12), (11, 13), (7, 14), (15, 15) . \end{aligned} $$

This is the digital net with $C_1$ the identity and $C_2$ the matrix with ones on the antidiagonal [@dick2013, Example 2.15]. Take an elementary interval of shape $2^{-k} \times 2^{k-4}$. The condition on $x_{i2} = i/16$ fixes the top $4 - k$ binary digits of $i$. The condition on $x_{i1} = \varphi_2(i)$ fixes the bottom $k$ digits, because the first $k$ binary digits of $\varphi_2(i)$ are the lowest $k$ digits of $i$ in reverse order. So exactly one $i$ satisfies both, and the points form a $(0, 4, 2)$-net. @fig:qmcd-nets shows the net with the boxes of two of the five shapes. The program confirms that $t = 0$ is the smallest $t$, and it finds $16 D^*_{16} = 2.75$.

::: figure fig:qmcd-nets {fig=c13-qmcd-nets width=0.9}
The $(0, 4, 2)$-net $(\varphi_2(i), i/16)$ in base 2. Left: the 16 elementary intervals of shape $\frac{1}{4} \times \frac{1}{4}$. Right: the 16 intervals of shape $\frac{1}{8} \times \frac{1}{2}$. Each interval holds exactly one point.
:::

::: proposition prop:qmcd-net-exact (Nets integrate elementary intervals exactly) {lean="none: not in Mathlib"}
Let $P$ be a $(t, m, d)$-net in base $b$, and let $E$ be an elementary interval of volume at least $b^{t-m}$. Then $Q_n(\mathbb{1}_E) = \lambda(E)$, with $n = b^m$.
:::

::: proof
Let $E$ have the volume $b^{-q}$ with $q \le m - t$. Split the first side $[c_1 b^{-k_1}, (c_1 + 1) b^{-k_1})$ of $E$ into the $b^{m-t-q}$ intervals of level $k_1 + m - t - q$ that it contains. This writes $E$ as a disjoint union of $b^{m-t-q}$ elementary intervals of volume $b^{t-m}$. Each of them holds $b^t$ points, so $E$ holds $b^{m-q} = n \lambda(E)$ points.
:::

## The discrepancy of a net

The proof of the Halton bound used every elementary interval of a box, and each one cost an error of 1. For a net the intervals of volume at least $b^{t-m}$ cost nothing. Only the thin slices at the edges of the box cost something, and an induction on $d$ counts them.

::: proposition prop:qmcd-net-bound (Discrepancy of a net) {lean="none: not in Mathlib"}
Let $P$ be a $(t, m, d)$-net in base $b$, with $n = b^m$ points, and let $q = m - t$. Then

$$ n D^*_n \le b^t \sum_{i=0}^{d-1} \binom{q}{i} (b - 1)^i . $$

So for fixed $b$, $t$ and $d$, $D^*_n = O((\log n)^{d-1}/n)$.
:::

::: proof
Write $S_d(q)$ for the sum. We prove $\lvert A([0, a)) - n \lvert a \rvert_\times \rvert \le b^t S_d(q)$ for all $a \in [0, 1]^d$ by induction on $d$.

*Case $d = 1$.* Let $v = \lfloor b^q a \rfloor b^{-q}$ if $a < 1$, and $v = 1 - b^{-q}$ if $a = 1$. Then $[0, v)$ is a union of elementary intervals of volume $b^{-q}$, and by @prop:qmcd-net-exact it holds exactly $nv$ points. The rest $[v, a)$ lies in one interval of volume $b^{-q}$, which holds $b^t$ points. So $A([v, a))$ and $n(a - v)$ both lie in $[0, b^t]$, and $\lvert A([0, a)) - na \rvert \le b^t = b^t S_1(q)$.

*Step from $d - 1$ to $d$.* Write $a = (a', a_d)$. Expand $a_d$ in base $b$ to $q$ digits as above: $a_d = \sum_{k=1}^q \alpha_k b^{-k} + \rho$, with digits $\alpha_k$ and $0 \le \rho \le b^{-q}$, where $\rho = b^{-q}$ only if $a_d = 1$. Then $[0, a_d)$ is the disjoint union of $\alpha_k$ elementary intervals $I$ of level $k$, for $k = 1, \dots, q$, and one rest $[a_d - \rho, a_d)$ inside an interval of level $q$.

Fix an interval $I$ of level $k \le q$. The $b^{m-k}$ points with $x_{id} \in I$ have first coordinates $x_i'$ that form a $(t, m - k, d - 1)$-net. Indeed, if $E'$ is elementary of volume $b^{t - m + k}$ in $d - 1$ coordinates, then $E' \times I$ is elementary of volume $b^{t-m}$, so it holds $b^t$ points. By the induction hypothesis for this net,

$$ \big\lvert A([0, a') \times I) - b^{m-k} \lvert a' \rvert_\times \big\rvert \le b^t S_{d-1}(q - k) , $$

and $b^{m-k} \lvert a' \rvert_\times = n \lambda([0, a') \times I)$. On the rest, the count and $n \lvert a' \rvert_\times \rho$ both lie in $[0, b^t]$, as in the case $d = 1$. Add the errors, with $\alpha_k \le b - 1$:

$$ \lvert A([0, a)) - n \lvert a \rvert_\times \rvert \le b^t \Big( 1 + (b - 1) \sum_{k=1}^q S_{d-1}(q - k) \Big) . $$

Now $\sum_{k=1}^q S_{d-1}(q - k) = \sum_{i=0}^{d-2} (b - 1)^i \sum_{j=0}^{q-1} \binom{j}{i} = \sum_{i=0}^{d-2} (b - 1)^i \binom{q}{i+1}$, by the identity $\sum_{j<q} \binom{j}{i} = \binom{q}{i+1}$. So the bracket is $1 + \sum_{i=0}^{d-2} (b - 1)^{i+1} \binom{q}{i+1} = S_d(q)$.

Last, $\binom{q}{i} \le q^i$ and $q \le m = \log n/\log b$, so $S_d(q) \le d (1 + (b - 1) \log n/\log b)^{d-1}$.
:::

For the $(0, 4, 2)$-net the bound is $1 + 4 = 5$, against the true $2.75$. The Hammersley points $(\varphi_2(i), i/2^m)$ form a $(0, m, 2)$-net for every $m$, by the same argument, so $n D^*_n \le m + 1 = \log_2 n + 1$. With Schmidt's theorem in @sec:qmcd-lower this is the exact order in $d = 2$. A $(t, d)$-sequence gives one more factor $\log n$, since its first $n$ points split into nets of different sizes, as in @exr:qmcd-halton-one-dim.

## Sobol' points

Sobol' gave the first digital sequences in base 2 in all dimensions [@sobol1967]. We follow the description of [@dick2013, Example 2.18]. Coordinate $j$ uses a primitive polynomial over $\mathbb{Z}_2$,

$$ p_j(x) = x^{e} + a_1 x^{e-1} + \dots + a_{e-1} x + 1 , $$

and odd integers $m_1, \dots, m_e$ with $m_k < 2^k$. Later numbers follow the recurrence

$$ m_k = 2 a_1 m_{k-1} \oplus 2^2 a_2 m_{k-2} \oplus \dots \oplus 2^{e-1} a_{e-1} m_{k-e+1} \oplus 2^e m_{k-e} \oplus m_{k-e} , $$

where $\oplus$ is the exclusive or of the binary digits. The direction numbers are $v_k = m_k/2^k$. For $i = i_0 + 2 i_1 + 4 i_2 + \dots$, the coordinate $j$ of $x_i$ is $i_0 v_1 \oplus i_1 v_2 \oplus i_2 v_3 \oplus \dots$, with $\oplus$ on the binary digits after the point. The first coordinate has all $m_k = 1$; it is the van der Corput sequence.

The choice of the $m_k$ matters for the quality of the two-dimensional projections. Joe and Kuo searched for good values [@joe2008]. Here are the first lines of their table `new-joe-kuo-6.21201`, with $s = e$ the degree and $a$ the binary number $a_1 a_2 \cdots a_{e-1}$:

| coordinate | $e$ | $a$ | $m_1, \dots, m_e$ |
| --- | --- | --- | --- |
| 2 | 1 | 0 | 1 |
| 3 | 2 | 1 | 1, 3 |
| 4 | 3 | 1 | 1, 3, 1 |
| 5 | 3 | 2 | 1, 1, 1 |
| 6 | 4 | 1 | 1, 1, 3, 3 |
| 7 | 4 | 4 | 1, 3, 5, 13 |
| 8 | 5 | 2 | 1, 1, 5, 5, 17 |

For coordinate 2 the polynomial is $x + 1$, and the recurrence $m_k = 2 m_{k-1} \oplus m_{k-1}$ gives $1, 3, 5, 15, 17, 51, 85, 255$. For coordinate 3 the polynomial is $x^2 + x + 1$, and $m_3 = 2 \cdot 3 \oplus 4 \cdot 1 \oplus 1 = 6 \oplus 4 \oplus 1 = 3$. The first eight points in three dimensions are

$$ \begin{aligned} & (0, 0, 0), (\tfrac{1}{2}, \tfrac{1}{2}, \tfrac{1}{2}), (\tfrac{1}{4}, \tfrac{3}{4}, \tfrac{3}{4}), (\tfrac{3}{4}, \tfrac{1}{4}, \tfrac{1}{4}), \\ & (\tfrac{1}{8}, \tfrac{5}{8}, \tfrac{3}{8}), (\tfrac{5}{8}, \tfrac{1}{8}, \tfrac{7}{8}), (\tfrac{3}{8}, \tfrac{3}{8}, \tfrac{5}{8}), (\tfrac{7}{8}, \tfrac{7}{8}, \tfrac{1}{8}) . \end{aligned} $$

A Sobol' sequence built from primitive polynomials of the degrees $e_j$ is a $(t, d)$-sequence with $t = \sum_j (e_j - 1)$, for every choice of the $m_k$ [@dick2013, Example 2.18]. The table of Joe and Kuo puts the van der Corput sequence in front as coordinate 1. The degrees of the coordinates 2 to 5 are 1, 2, 3 and 3. The program finds the smallest $t$ of the first $2^m$ points directly, with the test of every elementary interval:

| $d$ | $\sum_{j=2}^d (e_j - 1)$ | $m = 4$ | $m = 6$ | $m = 8$ | $m = 10$ |
| --- | --- | --- | --- | --- | --- |
| 2 | 0 | 0 | 0 | 0 | 0 |
| 3 | 1 | 1 | 1 | 1 | 1 |
| 4 | 3 | 2 | 2 | 3 | 2 |
| 5 | 5 | 2 | 3 | 3 | 3 |

Each measured $t$ is at most the sum in the second column, and some are smaller. For the first 256 points in $d = 2$ the program finds $256 D^*_{256} = 3.734$, against the bound $9$ of @prop:qmcd-net-bound.

::: pitfall pit:qmcd-sobol-n (Use $n = 2^m$ Sobol' points)
The net property holds for blocks of $2^m$ points. A run with $n = 1000$ points has no such structure in its last 488 points, and its error is often visibly worse than at $n = 1024$. Use powers of 2, and do not drop the first point $x_0 = 0$; the first $2^m$ points form the net.
:::

::: check chk:qmcd-nets

1. How many elementary intervals of volume $1/8$ are there in $d = 3$ and base 2?
2. Check that the points of the $(0, 4, 2)$-net with $x_{i1} \in [0, \frac{1}{4})$ have $x_{i2}$ in four different quarters of $[0, 1)$.
3. Compute $m_4$ for coordinate 3 of the Sobol' sequence.
:::
