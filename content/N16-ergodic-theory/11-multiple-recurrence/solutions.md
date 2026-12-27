---
title: Solutions
---

## Check yourself

::: answer chk:fmr-opening
1. $\{1, 2, 4\}$. In $\{1, 2, 4, 5\}$ the pairs with the same parity are $1, 5$ and $2, 4$. Both have the mean $3$, which is not in the set.
2. Both densities of the even numbers are $\frac12$. The set of the negative integers has $\overline{d} = 0$ and $d^* = 1$.
3. Suppose that $E$ contains no block of length $L$. Then each interval of length $L$ holds at most $L - 1$ elements of $E$. The limit in @eq:fmr-banach-density is the infimum of the numbers $\frac{s_N}{N}$, so $d^*(E) \le 1 - \frac1L$.
:::

::: answer chk:fmr-correspondence
1. The measure lives on a cycle of five points with the weights $\frac15$, and $A$ is one of them. For $n_1 = 1$ both sides are $0$. For $n_1 = 5$ both sides are $\frac15$.
2. The measures $\mu_i$ converge only at continuous functions. The indicator function of $W$ is continuous since $A$ is open and closed.
3. The positive part has the share $\frac12$ and the negative part $\frac25$, so $d^*(E) = \frac12$. The intervals $I_i$ then lie on the positive side, up to a share that tends to $0$. So $\mu$ is the measure of the even numbers, and the right side is $0$. The set $E \cap (E - 1)$ consists of the negative multiples of $5$. Its density $d^*$ is $\frac15$.
:::

::: answer chk:fmr-extremes
1. All sets $T^{-jn}A$ are $A$, so each mean is $\mu(A)$.
2. Here $c(t) = \max(0, \delta - 2\lVert t \rVert)$. The limit is $2 \int_0^{\delta/2} (\delta - 2t) \, dt = \frac{\delta^2}{2}$.
3. The point returns at the times $n$ that are multiples of $q$. Then the measure is $\frac1q$, and else it is $0$. The limit is $\frac{1}{q^2}$.
:::

::: answer chk:fmr-roth
1. The means over $n$ in @eq:fmr-roth-differences tend to the product of the two integrals because $T$ is ergodic. For other maps they tend to the integral of a product of projections to the invariant functions.
2. $\mathcal{K}$ contains only sets of measure $0$ or $1$. Part 1 says that the means of $U^n f \cdot U^{2n} g$ tend to $\int f \, d\mu \int g \, d\mu$. This is @thm:wmx-multiple for $k = 2$.
3. $-3n(n-1) + 3 \cdot 2n(2n-1) - 3n(3n-1) = (-3 + 12 - 9) n^2 + (3 - 6 + 3) n = 0$.
:::

::: answer chk:fmr-chains
1. $f = 1_A$, and $B = A$ up to a null set. The inequality holds even without the factor $\frac12$.
2. If $n$ is even, then all the numbers $x + jn$ have the first digit of $x$, and the measure is $\frac12$. If $n$ is odd, then $x + n$ has the other first digit, and the measure is $0$. The limit is $\frac14$.
3. Then each of the three sets $W \setminus T^{-jn}A$ may have up to half of the measure of $W$. Together this can be $\frac32 \mu(W)$, so nothing needs to be left.
:::

::: answer chk:fmr-weak-mixing-extensions
1. No. On the fibers $y - y'$ is invariant under $F \times F$, since both coordinates grow by the same $x$. This function is not constant for $\lambda$.
2. The lemma speaks of one shifted function and one fixed function. The means in part 1 contain two functions that move at different speeds, and we need the norm of a mean. The lemma of van der Corput first turns this norm into correlations of the differences.
3. In $F_i = U^{ih} f_i \cdot \overline{f_i}$ the function $f_i$ moves by $ih$ steps, because it has the time $in$ in the product.
:::

::: answer chk:fmr-compact-extensions
1. All bounded measurable functions, by the first part of @lem:fmr-ap-algebra.
2. $32 \varepsilon^2 \le 0.1$ gives $\varepsilon \le 0.0559$. The net needs $2 \sin \frac{\pi}{2r} < \varepsilon$. For $r = 57$ the left side is $0.0551$, and for $r = 56$ it is $0.0561$. So $57$ functions are enough in this net.
3. The pair depends on $x$, so it cannot be used in the integral over $x$ at once. The sum needs no choice, and the integral of each of its terms is a number $p(dn)$.
:::

::: answer chk:fmr-dichotomy
1. In @lem:edc-kernel-detects and in part 2 of @lem:edc-kernel-compact. Without ergodicity the net would work only outside a set of small measure.
2. The conditional measures $\mu_x$ and the joining $\mu \times_{\mathcal{Y}} \mu$ need it. They are used for both kinds of extensions and in @thm:fmr-dichotomy. The lemma on chains and Zorn's lemma do not need it.
3. The blocks $\{1\}$, $\{3\}$ and $\{5\}$.
:::

::: answer chk:fmr-after
1. The elements are $1, 2, 4, 5, 10, 11, 13, 14, 28, 29$. Up to $27$ there are $8$, and the best set has $11$.
2. The base is $5$. The spheres $\lvert v \rvert^2 = 1, 4, 5$ have two points each, and the spheres $0, 2, 8$ have one. For $5$ the points $(1, 2)$ and $(2, 1)$ give $1 + 1 + 10 = 12$ and $1 + 2 + 5 = 8$, so the set is $\{8, 12\}$.
3. Suppose that there is no such progression. Then $\frac{N}{2 \log N} \le r_3(N) \le N (\log N)^{-c}$ for all large $N$, so $(\log N)^{c - 1} \le 2$. This is false for large $N$.
:::

## Solutions

::: solution exr:fmr-five
$\{1, 2, 4, 8, 9\}$. The ends of a progression of three terms have the same parity, and the middle term is their mean. The pairs with the same parity are $1, 9$ and $2, 4$ and $2, 8$ and $4, 8$. Their means are $5$, $3$, $5$ and $6$. None of them is in the set.
:::

::: solution exr:fmr-digits
Up to $N$ there are $\lfloor \frac N3 \rfloor$ multiples of $3$, so the upper density is $\frac13$.

There are $9 \cdot 10^{2i - 1}$ numbers with $2i$ digits. Up to $10^{2j} - 1$ the second set has
$$ \sum_{i=1}^{j} 9 \cdot 10^{2i-1} = \frac{10}{11} \big( 100^j - 1 \big) $$
elements, which is the share $\frac{10}{11}$. While $N$ goes through the numbers with an odd number of digits, the share falls. While it goes through those with an even number, the share grows. So the share is largest at the ends $10^{2j} - 1$, and the upper density is $\frac{10}{11}$. The set contains blocks of each length, so its upper Banach density is $1$.
:::

::: solution exr:fmr-longer-blocks
The intervals are disjoint, since $m^3 + m^2 < (m+1)^3$. Let $m^3 \le N < (m+1)^3$. Then
$$ \sum_{j=1}^{m-1} (j^2 + 1) \le \lvert E \cap \{1, \dots, N\} \rvert \le \sum_{j=1}^{m} (j^2 + 1) . $$
Both sums divided by $m^3$ tend to $\frac13$, and $\frac{N}{m^3} \to 1$. So the share of $E$ has the limit $\frac13$, and $\overline{d}(E) = \frac13$. The blocks give $d^*(E) = 1$. In @ex:fmr-blocks the blocks are too short for the first density. Here they fill about a third of each gap.
:::

::: solution exr:fmr-density-zero
For each $k$ the numbers $4^k + j \cdot 2^k$ with $0 \le j < k$ are a progression of $k$ terms.

Call them the $k$-th group. Its largest element is less than $4^k + k 2^k \le 2 \cdot 4^k$, so the next group begins more than $2 \cdot 4^k$ later. Let $L = 2^m$. Two different elements from groups with $k \ge m$ have at least the distance $2^m$. So an interval of length $L$ contains at most one of them. The groups with $k < m$ have fewer than $m^2$ elements. So $s_L \le m^2 + 1$, and $\frac{s_L}{L} \le \frac{m^2 + 1}{2^m} \to 0$.
:::

::: solution exr:fmr-base-three
Let $a, b, c \in S$ with $a + c = 2b$. All digits of $2b$ are $0$ or $2$. The digits of $a$ and $c$ are $0$ or $1$, so in the sum $a + c$ no digit is larger than $2$, and there is no carry. So at each place the digits satisfy $a_i + c_i = 2b_i$. If $b_i = 0$, then $a_i = c_i = 0$. If $b_i = 1$, then $a_i = c_i = 1$. Hence $a = b = c$.
:::

::: solution exr:fmr-finite-back
Let $\delta = d^*(E) > 0$. Choose $N$ such that each subset of an interval of length $N$ with at least $\frac{\delta}{2} N$ elements contains a progression of $k$ terms. This is possible by @cor:fmr-finite, since a translation changes nothing.

Let $q \ge 1$. Since $d^*(E)$ is the infimum of the numbers $\frac{s_L}{L}$, there is an interval $I$ of length $qN$ with at least $\delta qN$ elements of $E$. Split $I$ into $q$ intervals of length $N$. Let $p$ be the number of those that hold at least $\frac\delta2 N$ elements of $E$. Then $\delta q N \le pN + q \frac\delta2 N$, so $p \ge \frac{\delta q}{2}$. Each of these $p$ intervals contains a progression of $k$ terms of $E$. For $k \ge 2$ its difference $n$ is less than $N$. For $k = 1$ take $n = 1$. So one $n \le N$ belongs to at least $\frac{\delta q}{2N}$ of the intervals. Their first terms $a$ are different elements of $I$. Hence the set $E_n$ of all $a$ with $a, a + n, \dots, a + (k-1)n \in E$ has at least the share $\frac{\delta}{2N^2}$ in $I$.

The number $n$ depends on $q$. But there are only $N$ values, so one $n$ occurs for infinitely many $q$. For this $n$ we get $d^*(E_n) \ge \frac{\delta}{2N^2} > 0$.
:::

::: solution exr:fmr-van-der-waerden
Let $E_1, \dots, E_r$ be the color classes. For each $N$ the shares of the classes in $\{1, \dots, N\}$ add up to $1$. The upper limit of a sum is at most the sum of the upper limits, so $1 \le \sum_i \overline{d}(E_i)$. Some class has $\overline{d}(E_i) \ge \frac1r > 0$. By @eq:fmr-two-densities and @thm:fmr-szemeredi it contains progressions of each length.

In addition we learn which color is good: each color with a positive upper density. The same color works for all lengths.

This is not a new proof. The proof of @thm:fmr-compact-extension uses van der Waerden's theorem.
:::

::: solution exr:fmr-rotation
Let $t \in [-\frac12, \frac12]$ and $x \in [0, \delta)$. The number $x + t$ is in $[-\frac12, 1)$. If it is in $A$ modulo $1$, then it is in $[0, \delta)$ itself, since $\delta \le \frac12$. We repeat this. So $x, x + t, \dots, x + (k-1)t$ are in $A$ modulo $1$ exactly if these real numbers are in $[0, \delta)$. This leaves for $x$ an interval of length $\delta - (k-1) \lvert t \rvert$, if this is positive. So
$$ m\Big( \bigcap_{j<k} (A - jt) \Big) = c_k(t) = \max\big( 0, \; \delta - (k-1) \lVert t \rVert \big) . $$
The function $c_k$ is continuous on the circle and the multiples of $\alpha$ are equidistributed (@thm:erg-weyl). So the limit is
$$ \int_0^1 c_k(t) \, dt = 2 \int_0^{\delta/(k-1)} \big( \delta - (k-1)t \big) \, dt = \frac{\delta^2}{k-1} . $$
For a weakly mixing map the limit is $\delta^k$. For $k = 2$ both are $\delta^2$. For $k \ge 3$ we have $\delta^{k-2} \le 2^{-(k-2)} \le \frac{1}{k-1}$, with equality only for $k = 3$ and $\delta = \frac12$. So except for this case the rotation has the larger limit.
:::

::: solution exr:fmr-more-than-half
Let $d^*(E) = \frac12 + \eta$ with $\eta > 0$. Since the limit is an infimum, for each $N$ there is an interval $I$ of length $N$ with $\lvert E \cap I \rvert \ge (\frac12 + \eta)N$. The number of elements of $E - n$ in $I$ is the number of elements of $E$ in $I + n$, and this differs from $\lvert E \cap I \rvert$ by at most $\lvert n \rvert$. If $E \cap (E - n)$ is empty, then
$$ N \ge \lvert E \cap I \rvert + \lvert (E - n) \cap I \rvert \ge (1 + 2\eta)N - \lvert n \rvert . $$
This is false for $N > \frac{\lvert n \rvert}{2\eta}$. The even numbers have $d^* = \frac12$, and for $n = 1$ the intersection is empty.
:::

::: solution exr:fmr-one-is-enough
Let $M \ge 1$ and $q = \lceil \frac MN \rceil$. Then $q$ intervals of length $N$ cover $\{1, \dots, M\}$. A set without a progression of three terms has at most $r_3(N)$ elements in each of them. So
$$ r_3(M) \le q \, r_3(N) \le \Big( \frac MN + 1 \Big) r_3(N) , \qquad \frac{r_3(M)}{M} \le \frac{r_3(N)}{N} + \frac{r_3(N)}{M} . $$
The right side tends to $\frac{r_3(N)}{N} < \delta$ as $M \to \infty$.

For $N = 27$ we use $\lceil \frac{M}{27} \rceil \le \frac{M + 26}{27}$. So $r_3(M) \le \frac{11(M + 26)}{27}$. This is less than $0.41 M$ exactly if $11M + 286 < 11.07M$, that is, $M > 4085.7\ldots$ So $M_0 = 4086$ works.
:::

::: solution exr:fmr-squares
Let $f = 1_A$ and let $\sigma$ be its spectral measure on $\mathbb{T}$, so $\hat\sigma(n) = \langle U^n f, f \rangle = \mu(A \cap T^{-n}A)$ for $n \ge 0$ (@thm:kpm-herglotz). The means of $e^{2\pi i n x}$ over $0 \le n < N$ are bounded by $1$, and they tend to $1$ for $x = 0$ and to $0$ for all other $x \in \mathbb{T}$. So the means of $\hat\sigma(n)$ tend to $\sigma(\{0\})$. By the mean ergodic theorem they also tend to $\lVert P f \rVert^2$, where $P$ is the projection to the invariant functions. Since $1$ is invariant, $\lVert Pf \rVert \ge \langle Pf, 1 \rangle = \langle f, 1 \rangle = \mu(A)$. Hence $\sigma(\{0\}) \ge \mu(A)^2 > 0$.

Let $q \ge 1$. We consider the times $(qn)^2$ and the means
$$ \frac1N \sum_{n=0}^{N-1} \mu\big( A \cap T^{-(qn)^2}A \big) = \int \Big( \frac1N \sum_{n=0}^{N-1} e^{2\pi i q^2 n^2 x} \Big) d\sigma(x) . $$
For irrational $x$ the inner means tend to $0$, by @thm:uqe-weyl-polynomial for the polynomial $q^2 x t^2$. For rational $x$ the numbers $e^{2\pi i q^2 n^2 x}$ are periodic in $n$, so the means tend to a number $g_q(x)$ with $\lvert g_q(x) \rvert \le 1$. If $q^2 x$ is an integer, then $g_q(x) = 1$. So the means tend to $\int_{\mathbb{Q}/\mathbb{Z}} g_q \, d\sigma$, by dominated convergence.

Now let $q = Q!$ and $Q \to \infty$. For each rational $x$ the number $q^2 x$ is an integer for all large $Q$. So $\int_{\mathbb{Q}/\mathbb{Z}} g_q \, d\sigma \to \sigma(\mathbb{Q}/\mathbb{Z}) \ge \sigma(\{0\}) > 0$. Hence for some $q$ the means have a positive limit. Then $\mu(A \cap T^{-(qn)^2}A) > 0$ for infinitely many $n$, so for some $n \ge 1$.

Let $E$ be a set of integers with $d^*(E) > 0$. With @thm:fmr-correspondence we find $n \ge 1$ with $d^*(E \cap (E - n^2)) > 0$. So two elements of $E$ differ by the square of a positive integer.
:::

::: solution exr:fmr-syndetic
Let $p(n) = \mu(A \cap T^{-n}A \cap T^{-2n}A)$ and $f = \mathbb{E}[1_A \mid \mathcal{K}]$ for the Kronecker factor.

*The compact part.* Let $p'(n) = \int f \cdot U^n f \cdot U^{2n} f \, d\mu \ge 0$. By @thm:fmr-compact there are $c > 0$ and $L$ such that each block of $L$ consecutive positive integers contains an $n$ with $p'(n) \ge c$. So for $N \ge L$ the mean of $p'$ over any interval of $N$ positive integers is at least $\frac{c}{N} \lfloor \frac NL \rfloor \ge \frac{c}{2L}$.

*The difference.* Let $I_i = [M_i, M_i + N_i)$ be intervals of positive integers with $N_i \to \infty$. We show that the means of $p - p'$ over $I_i$ tend to $0$. For this we go through the proof of @thm:fmr-roth with means over $I_i$ in place of $[0, N)$. The lemma of van der Corput holds for such means, with the same proof: it uses only that a move of the sum by $h$ places changes it by at most $2hC$. The means of @eq:fmr-roth-differences over $I_i$ have the same limit as before, since the mean ergodic theorem is uniform in the starting time (@eq:bkh-uniform). So the numbers $\gamma_h$ are the same, and the means over $h$ do not change. The rest is as in part 2.

*Conclusion.* Suppose that the set of the $n$ with $p(n) > 0$ is not syndetic. Then there are intervals $I_i$ of positive integers with $N_i \to \infty$ on which $p = 0$. So the means of $p'$ over $I_i$ tend to $0$. But they are at least $\frac{c}{2L}$ for large $i$. This is a contradiction.
:::

::: solution exr:fmr-skew
*A compact extension.* The waves $e^{2\pi i(kx + ly)}$ with $k, l \in \mathbb{Z}$ have a dense span in $L^2$ of the torus. The function $e^{2\pi i kx}$ is $\mathcal{Y}$-measurable, and $e^{2\pi i y}$ is conditionally almost periodic by @ex:fmr-skew-net, with $r$ as large as we like. By @lem:fmr-ap-algebra all the waves and their linear combinations are conditionally almost periodic. So $\mathcal{B}$ is a compact extension of $\mathcal{Y}$.

*No discrete spectrum.* Let $f = e^{2\pi i y}$. For $n \ne m$ the functions $U^n f$ and $U^m f$ contain the factors $e^{2\pi i nx}$ and $e^{2\pi i mx}$, so they are orthogonal, and $\lVert U^n f - U^m f \rVert = \sqrt2$. A ball of radius $\frac12$ contains at most one point of the orbit, so the orbit is not totally bounded. In @sec:fmr-extremes we saw that for a system with discrete spectrum all orbits in $L^2$ are totally bounded.
:::

::: solution exr:fmr-product
Let $T$ act on $(X, \mu)$ and $S$ on $(Z, \nu)$. By part 4 of @thm:wmx-forms, for $S$, the product with the ergodic map $T$ is ergodic.

*The joining.* By Fubini's theorem $\mathbb{E}[f \mid \mathcal{Y}](x, z) = \int f(x, w) \, d\nu(w)$ for bounded $f$ on $X \times Z$. So by @eq:edc-relative-integral
$$ \int f(x, z) \, g(x', z') \, d\lambda = \int_X \int_Z \int_Z f(x, z) \, g(x, z') \, d\nu(z) \, d\nu(z') \, d\mu(x) . $$
The measure $\lambda$ is the only one with this property. So $\lambda$ is the image of $\mu \times \nu \times \nu$ under the map $\big( x, z, z' \big) \mapsto \big( (x, z), (x, z') \big)$. This map is one-to-one, and it turns the map $T \times (S \times S)$ into $(T \times S) \times (T \times S)$.

*Ergodic.* By part 3 of @thm:wmx-forms $S \times S$ is weakly mixing. By part 4 the product of it with the ergodic map $T$ is ergodic. So $(T \times S) \times (T \times S)$ is ergodic for $\lambda$.
:::

::: solution exr:fmr-many
We may suppose $\delta \le 1$. By @cor:fmr-finite there is an $m \ge 3$ with $r_3(m) < \frac{\delta m}{4}$. Let $N \ge m$, let $A \subseteq \{1, \dots, N\}$ have at least $\delta N$ elements, and let $D = \lfloor \frac Nm \rfloor \ge \frac{N}{2m}$.

*Long progressions.* Let $1 \le d \le D$, and let $P_{a,d} = \{a, a + d, \dots, a + (m-1)d\}$ for $a \in \mathbb{Z}$. Each element of $A$ is in $P_{a,d}$ for exactly $m$ values of $a$. So $\sum_a \lvert A \cap P_{a,d} \rvert = m \lvert A \rvert \ge \delta m N$. Only the $a$ with $1 - (m-1)d \le a \le N$ matter, and these are at most $N + md \le 2N$ numbers. Let $G_d$ be the number of the $a$ with $\lvert A \cap P_{a,d} \rvert \ge \frac{\delta m}{4}$. Then
$$ \delta m N \le G_d \, m + 2N \cdot \frac{\delta m}{4} , \qquad \text{so} \qquad G_d \ge \frac{\delta N}{2} . $$

*Short progressions.* If $\lvert A \cap P_{a,d} \rvert \ge \frac{\delta m}{4} > r_3(m)$, then $A \cap P_{a,d}$ contains a progression of three terms, since $P_{a,d}$ is an image of $\{1, \dots, m\}$. This happens for at least $D \cdot \frac{\delta N}{2} \ge \frac{\delta N^2}{4m}$ pairs $(a, d)$.

*How often do we count one?* Let $x, x + e, x + 2e$ be terms of $P_{a,d}$. Then $e = id$ with $1 \le i < m$, and $x = a + jd$ with $0 \le j < m$. The numbers $i$ and $j$ determine $d$ and $a$. So each progression is counted at most $m^2$ times, and $A$ contains at least
$$ \frac{\delta}{4 m^3} \, N^2 $$
progressions of three terms. So $c = \frac{\delta}{4m^3}$ and $N_0 = m$ work.
:::

::: solution exr:fmr-commuting
*1.* The maps $T_j = T^{j - 1}$ with $j = 1, \dots, k$ commute, and $T_1$ is the identity.

*2.* Let $X = \{0, 1\}^{\mathbb{Z}^d}$, a compact metric space, and for $v \in \mathbb{Z}^d$ let $(T_v x)_u = x_{u + v}$. These homeomorphisms commute. Let $A = \{ x : x_0 = 1 \}$, and let $\omega \in X$ be the indicator function of $E$. There are cubes $Q_i$ with side lengths $N_i \to \infty$ such that the share of $E$ in $Q_i$ tends to $d^*(E)$. Let $\mu_i$ be the mean of the point masses at $T_u \omega$ for $u \in Q_i$. As in the proof of @thm:fmr-correspondence a subsequence converges to a probability measure $\mu$ at each continuous function. The cubes $Q_i$ and $Q_i + v$ differ in at most $C_v N_i^{d-1}$ points. So the integrals of $f \circ T_v$ and of $f$ for $\mu_i$ differ by at most $\max \lvert f \rvert \, C_v / N_i$, and each $T_v$ keeps $\mu$. We have $\mu(A) = d^*(E) > 0$.

Let $V = \{ v_1, \dots, v_k \}$. The theorem for the maps $T_{v_1}, \dots, T_{v_k}$ gives an $n \ge 1$ such that $W = \bigcap_j T_{v_j}^{-n}A$ has $\mu(W) > 0$. The set $W$ is open and closed, so $\mu(W)$ is the limit of $\mu_i(W)$. This is the share of the $u \in Q_i$ with $u + n v_j \in E$ for all $j$. So there is such a $u$, and we take $a = u$.

*3.* The set $V = \{ (0, 0), (1, 0), (0, 1) \}$ gives the corner. Now let $E \subseteq \mathbb{Z}$ with $\delta = d^*(E) > 0$, and $E' = \{ (a, b) \in \mathbb{Z}^2 : a + 2b \in E \}$. For each $N$ there is an interval $[M, M + N)$ with at least $\delta N$ elements of $E$. For each such element $e$ and each $b$ with $0 \le b < N$ the point $(e - 2b, b)$ is in $E'$ and in the square $[M - 2N, M + N) \times [0, 3N)$. So the share of $E'$ in this square is at least $\frac{\delta N^2}{9N^2} = \frac\delta9$, and $d^*(E') \ge \frac\delta9$. Hence $E'$ contains a corner $(a, b), (a + n, b), (a, b + n)$. The three numbers $a + 2b$, $a + 2b + n$ and $a + 2b + 2n$ are in $E$.
:::

::: solution exr:fmr-compute
The program for @alg:fmr-r3 finds these values and sets. The table shows the $N$ with $r_3(N) > r_3(N - 1)$. For all other $N \le 40$ the value and the set are those of the last $N$ in the table.

| $N$ | $r_3(N)$ | a largest set |
| --- | --- | --------------- |
| $1$ | $1$ | $1$ |
| $2$ | $2$ | $1, 2$ |
| $4$ | $3$ | $1, 3, 4$ |
| $5$ | $4$ | $1, 2, 4, 5$ |
| $9$ | $5$ | $1, 2, 6, 8, 9$ |
| $11$ | $6$ | $1, 2, 7, 8, 10, 11$ |
| $13$ | $7$ | $1, 3, 4, 9, 10, 12, 13$ |
| $14$ | $8$ | $1, 2, 4, 5, 10, 11, 13, 14$ |
| $20$ | $9$ | $1, 3, 6, 7, 12, 14, 15, 19, 20$ |
| $24$ | $10$ | $1, 2, 6, 7, 9, 14, 18, 20, 23, 24$ |
| $26$ | $11$ | $1, 3, 4, 8, 9, 11, 16, 20, 22, 25, 26$ |
| $30$ | $12$ | $1, 3, 4, 8, 9, 11, 20, 22, 23, 27, 28, 30$ |
| $32$ | $13$ | $1, 2, 5, 7, 10, 11, 14, 22, 24, 25, 29, 31, 32$ |
| $36$ | $14$ | $1, 2, 5, 7, 10, 11, 14, 16, 24, 28, 29, 33, 35, 36$ |
| $40$ | $15$ | $1, 3, 4, 9, 10, 12, 13, 27, 28, 30, 31, 36, 37, 39, 40$ |

The set for $N = 40$ consists of the positive elements of $S$ up to $40$, where $S$ is the set of the numbers with the digits $0$ and $1$ in base $3$. So $S$ gives a largest set there. The sets for $N = 13$ and $N = 4$ are of this kind too. The set for $N = 14$ consists of the elements of $1 + S$.
:::

::: solution exr:fmr-lean
Mathlib counts in $\{0, \dots, 8\}$. A translation by $1$ gives $\{1, \dots, 9\}$ and changes no progression.

```lean
import Mathlib.Combinatorics.Additive.AP.Three.Defs

/-- The set `{1, 2, 4, 8, 9}`, moved down by 1. -/
theorem five_free :
    ThreeAPFree (({0, 1, 3, 7, 8} : Finset ℕ) : Set ℕ) := by
  decide

theorem r3_nine : rothNumberNat 9 = 5 := by
  decide +kernel
```

The first theorem says that the set of @exr:fmr-five has no progression of three terms. The second one also says that no set with six elements will do. The number `rothNumberNat 9` is defined by a search through finitely many sets, so the kernel of Lean can compute it. The code was checked with Lean 4.36.0 and Mathlib.
:::
