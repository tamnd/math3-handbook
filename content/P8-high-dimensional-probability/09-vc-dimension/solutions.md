---
title: Solutions
---

## Check yourself

::: answer chk:vcu-opening
1. The bound is $2M e^{-2Nt^2}$. For $N = 1{,}000$ and $t = 0.05$ it is $2M e^{-5} = 0.01348 M$, which is below $1$ for $M \le 74$.
2. For each $A$ there is an event of probability $1$ on which $P_N(A) \to P(A)$. For uncountably many $A$ the common part of these events can be empty. Also for countably many sets the convergence can be slower and slower, so that the supremum does not tend to $0$.
3. The errors are $0$ for $\emptyset$ and $S$, and $\lvert \frac kN - \frac12 \rvert$ for $\{0\}$ and $\{1\}$. So the supremum is $\lvert \frac kN - \frac12 \rvert$.
:::

::: answer chk:vcu-symmetrization
1. The supremum is $\frac12 \lvert \varepsilon_1 + \varepsilon_2 \rvert$. It is $1$ or $0$, each with the probability $\frac12$, so $R_2(\mathcal{F}) = \frac12$.
2. The supremum over $\mathcal{F} \cup \{0\}$ is the larger one of $0$ and $\sup_f \frac1N \sum_i \varepsilon_i f(X_i)$, and both are at most $\sup_f \lvert \frac1N \sum_i \varepsilon_i f(X_i) \rvert$.
3. With probability $1$ the points are different. The best set holds exactly the points with $\varepsilon_i = 1$, and the supremum is the share of these. Its mean is $\frac12$.
:::

::: answer chk:vcu-dimension
1. For half-lines $\Pi(N) = N + 1$. For intervals a nonempty subset is given by its first and its last point, so $\Pi(N) = \frac{N(N+1)}{2} + 1$. Repeated points give no more.
2. A set that $\mathcal{A}$ shatters is also shattered by $\mathcal{B}$. So the dimension of $\mathcal{A}$ is at most that of $\mathcal{B}$.
3. $\lvert x - c \rvert^2 < r^2$ means $-\lvert x \rvert^2 + 2 \langle c, x \rangle + r^2 - \lvert c \rvert^2 > 0$. These functions are in the span of $1$, $x_1$, $x_2$ and $\lvert x \rvert^2$, so the dimension is at most $4$. The true value is $3$ (@exr:vcu-discs).
:::

::: answer chk:vcu-sauer
1. For $d = 3$ the bound is $176 < 200$, and for $d = 4$ it is $386$. So $d \ge 4$.
2. They are $\emptyset$ and $\{1\}, \ldots, \{7\}$. The class shatters $\emptyset$ and each set with one point, but no pair. These are $8$ sets, so @lem:vcu-pajor holds with equality.
3. $\Pi(6) = 63$ is possible, since $\sum_{k \le 5} \binom 6k = 63$, and the class of all sets with at most $5$ points has this value. For $N = 7$ the bound is $128 - 7 - 1 = 120$, so $127$ is not possible.
:::

::: answer chk:vcu-uniform
1. It is used where the supremum over $\mathcal{A}$ becomes a maximum over a finite set $T$ of vectors. The class itself can be infinite, and then a count of its members says nothing.
2. $\log 2 + 10 \log(e \cdot 10^5) = 125.8$, so the bound is $2 \sqrt{2 \cdot 125.8/10^6} = 0.032$.
3. Neither. The dimension is infinite, so there is no rate for all laws. But the theorem says nothing about one law.
:::

::: answer chk:vcu-covering
1. The values of the distribution function have to differ by at least $\frac14$, so they can be $0, \frac14, \ldots, 1$. The number is $5$.
2. Two different sets have a distance of at least $1/\sqrt n$, so the number is $2^n$. The bound is at least $(2 \sqrt n)^{7n}$, which is much larger.
3. In the union bound over the pairs. If the packing number were infinite, we would take a packing with $k$ sets for a $k$ above the bound, and get a contradiction.
:::

::: answer chk:vcu-functions
1. The left side is $\mathbb{E} \sup_t \varepsilon_1 \lvert t \rvert = \mathbb{E} \, \varepsilon_1 = 0$. The right side is $\mathbb{E} \sup_t \varepsilon_1 t = 1$.
2. The supremum is a sum: $R_N(\mathcal{F}) \le \frac{BR}{\sqrt N} + b_0 \, \mathbb{E} \big\lvert \frac1N \sum_i \varepsilon_i \big\rvert \le \frac{BR + b_0}{\sqrt N}$, if $\lvert X_1 \rvert \le R$ almost surely.
3. The number of points with $Y_i \langle w, X_i \rangle < \gamma$ can only become smaller, but the right side tends to $\infty$. The bound says nothing for $\gamma \le 2/\sqrt N$.
:::

::: answer chk:vcu-learning
1. The set of the vectors of values has at most $M$ members, with a length of at most $\sqrt N$. As in @eq:vcu-one-sided $R_N(\mathcal{F}) \le \sqrt{2 \log M/N}$, so the bound is $2 \sqrt{2 \log M / N}$.
2. The set $\{X_1, \ldots, X_N\}$ makes no error on the sample. For a new point it says $0$ with probability $1$, so its probability of error is $1$.
3. Take the points $\varepsilon, 2\varepsilon, \ldots, \lfloor 1/\varepsilon \rfloor \varepsilon$. An interval $[a, b]$ with $b - a \ge \varepsilon$ holds the least multiple $j \varepsilon \ge a$ with $j \ge 1$. For $a > 0$ it is less than $a + \varepsilon \le b$, and for $a = 0$ it is $\varepsilon \le b$.
:::

::: answer chk:vcu-computing
1. $\Pi(k) = 2^k$ for $k = 0, 1, 2, 3$, $d = 3$ and $s = 8$.
2. The numbers $\frac{i+1}{3} - x$ are $0.133$, $0.167$ and $0.1$, and $x - \frac i3$ are $0.2$, $0.167$ and $0.233$. The result is $0.233$.
3. $3 \sqrt{2 \log 40/10{,}000} = 0.081$.
:::

## Exercises

::: solution exr:vcu-unit-intervals
The dimension is $2$. For $\{0, \frac12\}$ the numbers $a = 5, -1, \frac14, 0$ cut out $\emptyset$, $\{0\}$, $\{\frac12\}$ and both points. For $x < y < z$ an interval that holds $x$ and $z$ holds $y$, so three points are never shattered.
:::

::: solution exr:vcu-seven
A shattered set with $d$ points needs $2^d$ different sets, and $2^3 > 7$. The seven sets $\{1, \ldots, j\}$ for $j = 0, \ldots, 6$ shatter $\{1\}$. They shatter no pair $x < y$, because no member holds $y$ and not $x$. So the dimension is $1$.
:::

::: solution exr:vcu-three-points
All subsets except $\{1, 3\}$, so $7$ subsets. This class shatters $\emptyset$, the three sets with one point and the three pairs, also $\{1, 3\}$: the traces $\emptyset$, $\{1\}$, $\{3\}$ and $\{1, 3\}$ come from $\emptyset$, $\{1\}$, $\{3\}$ and $\{1, 2, 3\}$. It does not shatter $\{1, 2, 3\}$. So it shatters $7$ sets, and the lemma holds with equality.
:::

::: solution exr:vcu-one-function
1. $\mathbb{E} \, \frac1N \sum_i \varepsilon_i f(X_i) = 0$, because the signs are independent of the sample and have the mean $0$.
2. The supremum is the larger one of $0$ and $\frac12(\varepsilon_1 + \varepsilon_2)$. It is $1$ with the probability $\frac14$, and $0$ otherwise. So $R_2 = \frac14$.
:::

::: solution exr:vcu-pajor
For $\mathcal{A} = \emptyset$ there is nothing to prove. If $F = \emptyset$ and $\mathcal{A} = \{\emptyset\}$, then $\mathcal{A}$ shatters one set, $\emptyset$. Now let $F$ have at least one point $x$, and let the lemma hold for $F' = F \setminus \{x\}$. Put
$$ \mathcal{A}_0 = \{A \in \mathcal{A} : x \notin A\} , \qquad \mathcal{A}_1 = \{A \setminus \{x\} : A \in \mathcal{A}, \; x \in A\} . $$
Both are classes of subsets of $F'$, and $\lvert \mathcal{A} \rvert = \lvert \mathcal{A}_0 \rvert + \lvert \mathcal{A}_1 \rvert$. Let $\mathcal{S}_0$ and $\mathcal{S}_1$ be the classes of the subsets of $F'$ that they shatter. By the hypothesis $\lvert \mathcal{A} \rvert \le \lvert \mathcal{S}_0 \rvert + \lvert \mathcal{S}_1 \rvert = \lvert \mathcal{S}_0 \cup \mathcal{S}_1 \rvert + \lvert \mathcal{S}_0 \cap \mathcal{S}_1 \rvert$.

Each $B \in \mathcal{S}_0 \cup \mathcal{S}_1$ is shattered by $\mathcal{A}$, because $x \notin B$. For $B \in \mathcal{S}_0 \cap \mathcal{S}_1$ the set $B \cup \{x\}$ is shattered too: a subset without $x$ comes from $\mathcal{A}_0$, and one with $x$ from $\mathcal{A}_1$. The sets of the first kind do not contain $x$ and those of the second kind do. So $\mathcal{A}$ shatters at least $\lvert \mathcal{A} \rvert$ sets.
:::

::: solution exr:vcu-powers
1. $\binom Nd = \prod_{j=0}^{d-1} \frac{N - j}{d - j}$, and $\frac{N-j}{d-j} \ge \frac Nd$ for $0 \le j < d$, because $d(N - j) - N(d - j) = j(N - d) \ge 0$. The upper bound is @eq:vcu-binomial.
2. To a list $(a_1, \ldots, a_d)$ with entries in $\{0, 1, \ldots, N\}$ assign the set of its entries without $0$. Each subset of $\{1, \ldots, N\}$ with at most $d$ points is the set of some list. There are $(N + 1)^d$ lists. For $d = 0$ both sides are $1$.
:::

::: solution exr:vcu-discs
*Lower bound.* Take the corners of a triangle with three sides of length $1$. A small disc around a corner holds only this corner, a small disc far away none, and a large disc all. The disc with the radius $0.6$ around the middle of a side holds both ends of the side. The third corner has the distance $\frac{\sqrt3}{2} > 0.6$ from there.

*Upper bound.* Let $x_1, \ldots, x_4$ be four different points. The conditions $\sum_i v_i = 0$ and $\sum_i v_i x_i = 0$ are three linear equations for $v \in \mathbb{R}^4$, so there is a solution $v \ne 0$. After a change of the sign $\sum_i v_i \lvert x_i \rvert^2 \ge 0$. Suppose that a disc cuts out the points with $v_i > 0$, and put $f(x) = r^2 - \lvert x - c \rvert^2$. Then $f(x_i) > 0$ if and only if $v_i > 0$. So all terms of $\sum_i v_i f(x_i)$ are at least $0$, and one is positive, since $\sum_i v_i = 0$ and $v \ne 0$. But $\sum_i v_i f(x_i) = -\sum_i v_i \lvert x_i \rvert^2 \le 0$. So no four points are shattered.
:::

::: solution exr:vcu-complement
1. If $B = A \cap F$, then $F \setminus B = A^c \cap F$. When $B$ goes through all subsets of $F$, so does $F \setminus B$. For the growth function: $\mathbf{1}_{A^c}(x_i) = 1 - \mathbf{1}_A(x_i)$, so the two numbers of vectors are equal for each choice of points.
2. It is $2$. For $x < y$ the half-lines cut out $\emptyset$, $\{x\}$ and $\{x, y\}$, and $(x, \infty)$ cuts out $\{y\}$. For three points $x < y < z$ no member cuts out $\{x, z\}$.
:::

::: solution exr:vcu-tail
Write $Z$ as a function $h$ of the points $x_1, \ldots, x_N$. By the rule for suprema $h$ is the supremum over a countable class, so it is measurable. If only $x_k$ changes, then $P_N f$ changes by $\frac1N \lvert f(x_k) - f(x_k') \rvert \le \frac1N$ for each $f \in \mathcal{F}$, and $Pf$ does not change. So $P_N f - Pf$ and its absolute value change by at most $\frac1N$, and the supremum too. Part 2 of @prop:mart-azuma with $c_k = \frac1N$ has $\sum_k c_k^2 = \frac1N$ and gives both bounds with $e^{-Nt^2/2}$.
:::

::: solution exr:vcu-k-intervals
It is $2k$. Take $2k$ points in increasing order and a subset $B$. Between two blocks of neighbours in $B$ there is a point that is not in $B$. So $m$ blocks need at least $2m - 1$ points, and $m \le k$. One interval for each block cuts out $B$. For $2k + 1$ points $x_1 < \cdots < x_{2k+1}$ take $B = \{x_1, x_3, \ldots, x_{2k+1}\}$. An interval that holds two points of $B$ holds a point that is not in $B$. So $k + 1$ intervals would be necessary.
:::

::: solution exr:vcu-linear
*Upper bound.* Let $x_1, \ldots, x_{k+1}$ be different points of $S$. The map $f \mapsto (f(x_1), \ldots, f(x_{k+1}))$ is linear, so its image has a dimension of at most $k$. There is a vector $v \ne 0$ with $\sum_i v_i f(x_i) = 0$ for all $f \in L$. After a change of the sign some $v_i$ is positive. Suppose that $\{f > 0\}$ cuts out the points with $v_i > 0$. Then $v_i f(x_i) > 0$ for these $i$. For the others $v_i \le 0$ and $f(x_i) \le 0$, so $v_i f(x_i) \ge 0$. The sum would be positive. So no $k + 1$ points are shattered.

*Lower bound.* For $k = 0$ the class has the one member $\emptyset$ and the dimension $0$. Let $k \ge 1$. In the dual space $L^*$ look at the evaluations $\delta_x(f) = f(x)$ for $x \in S$. If $\delta_x(f) = 0$ for all $x$, then $f = 0$. So the $\delta_x$ span $L^*$, and there are points $x_1, \ldots, x_k$ whose evaluations are a basis of $L^*$. Then $f \mapsto (f(x_1), \ldots, f(x_k))$ is a bijection from $L$ to $\mathbb{R}^k$. For a subset $B$ choose $f$ with the value $1$ at the points of $B$ and $-1$ at the others.
:::

::: solution exr:vcu-radon
1. The conditions $\sum_i v_i = 0$ and $\sum_i v_i x_i = 0$ are $n + 1$ linear equations for $v \in \mathbb{R}^{n+2}$. Take a solution $v \ne 0$, and let $I = \{i : v_i > 0\}$ and $J = \{i : v_i \le 0\}$. Both are nonempty, and $\sigma = \sum_{i \in I} v_i = \sum_{i \in J} (-v_i) > 0$. The point
$$ y = \sum_{i \in I} \frac{v_i}{\sigma} \, x_i = \sum_{i \in J} \frac{-v_i}{\sigma} \, x_i $$
is in both convex hulls.
2. Let a half-space $H$ cut out the points $x_i$ with $i \in I$. Then $H$ is convex and contains $y$. The complement of $H$ is also convex, and it contains the $x_i$ with $i \in J$. So it contains $y$, a contradiction.
3. For a subset $B$ let $a_i = -1$ if $e_i \in B$ and $a_i = 1$ otherwise. Let $b = 0$ if $0 \in B$, and $b = -\frac12$ otherwise. Then $\langle a, 0 \rangle = 0 \le b$ if and only if $0 \in B$, and $\langle a, e_i \rangle = a_i \le b$ if and only if $e_i \in B$.
:::

::: solution exr:vcu-sine
1. For a fixed $j$
$$ m x_j = 2^{-j} + \sum_{i<j} (1 - y_i) 2^{i-j} + (1 - y_j) + \sum_{i>j} (1 - y_i) 2^{i-j} . $$
The last sum is an even integer, so it does not change $\sin(\pi m x_j)$. Let $\theta$ be the sum of the first two terms. It is at least $2^{-j}$, and at most $2^{-j} + \sum_{i<j} 2^{i-j} = 2^{-j} + 1 - 2^{1-j} = 1 - 2^{-j}$. So $0 < \theta < 1$ and $\sin(\pi\theta) > 0$. For $y_j = 1$ the sine is $\sin(\pi\theta) > 0$. For $y_j = 0$ it is $\sin(\pi\theta + \pi) < 0$.
2. $m = 1 + 2 + 4 + 8 = 15$. The numbers $m x_j$ are $7.5$, $3.75$ and $1.875$. Each is less than an even integer by less than $1$, so the three sines are negative.
:::

::: solution exr:vcu-lower
1. The class cuts out the set of the points with $\frac{N_j}{N} > \frac1d$. For such an $A$ the number $P_N(A) - P(A)$ is the sum of the positive terms $\frac{N_j}{N} - \frac1d$. All terms have the sum $0$, so the positive ones have half of the sum of the absolute values.
2. Hölder's inequality (@thm:lsp-holder) with the exponents $\frac32$ and $3$ for $\lvert Y \rvert^{2/3} \cdot \lvert Y \rvert^{4/3}$ gives $\mathbb{E} Y^2 \le (\mathbb{E} \lvert Y \rvert)^{2/3} (\mathbb{E} Y^4)^{1/3}$. Take the power $\frac32$. Here $\mathbb{E} Y^2 > 0$. For the fourth moment put $p = \frac1d$, so $Y$ is a sum of $N$ independent centred variables $\xi_i$ with the values $1 - p$ and $-p$. Let $\sigma^2 = \mathbb{E} Y^2 = Np(1 - p)$. In $\mathbb{E}(\sum_i \xi_i)^4$ only the terms with pairs stay, so $\mathbb{E} Y^4 \le N \, \mathbb{E} \xi_1^4 + 3 (N \, \mathbb{E} \xi_1^2)^2 \le \sigma^2 + 3 \sigma^4$, because $\lvert \xi_i \rvert \le 1$. Since $p \le \frac12$ and $Np \ge 1$, $\sigma^2 \ge \frac12$. So $\sigma^2 \le 2 \sigma^4$ and $\mathbb{E} Y^4 \le 5 \sigma^4$.
3. By part 2 $\mathbb{E} \lvert Y \rvert \ge \sigma^3/(\sqrt5 \, \sigma^2) = \sigma/\sqrt5 \ge \sqrt{N/(10d)}$, since $\sigma^2 \ge \frac{N}{2d}$. All $N_j$ have the same law. So the mean in part 1 is at least $\frac12 \cdot d \cdot \frac1N \sqrt{\frac{N}{10d}} = \frac{1}{2\sqrt{10}} \sqrt{\frac dN}$.
4. The class $\{\emptyset, S\}$ shatters each set with one point, so its dimension is $1$. The errors for $\emptyset$ and $S$ are $0$. So the lower bound is false for $d = 1$.
:::

::: solution exr:vcu-net
1. Let the sample miss a set $A \in \mathcal{A}$ with $P(A) \ge \varepsilon$. By the rule there are $C_k \in \mathcal{C}$ with $\mathbf{1}_{C_k} \to \mathbf{1}_A$ at each point. Then $P(C_k) \to P(A) > \frac\varepsilon2$, and for large $k$ the set $C_k$ agrees with $A$ at the $N$ sample points. So $E_1$ occurs. It is an event because $\mathcal{C}$ is countable.
2. Let the first sample be fixed and in $E_1$. Let $C$ be the first set in a list of $\mathcal{C}$ that the sample misses and that has $q = P(C) > \frac\varepsilon2$. The number of points of $X'$ in $C$ has the mean $Nq$ and a variance of at most $Nq$. By Chebyshev's inequality (@thm:chebyshev-inequality) it is below $\frac12 Nq$ with a probability of at most $\frac{4}{Nq} \le \frac{8}{N\varepsilon} \le \frac12$, because $N\varepsilon \ge 80 \log 2 > 16$. Otherwise it is at least $\frac12 Nq \ge \frac14 \varepsilon N$, and $E_2$ occurs. So $\mathbb{P}(E_2) \ge \frac12 \mathbb{P}(E_1)$.
3. The exchange does not change the law of the $2N$ points. Fix these points and look at the random exchanges only. The event for a set $C$ depends only on the pattern of $C$ on the $2N$ points, and there are at most $\Pi(2N)$ patterns. Fix one of them. If both points of some pair are in $C$, then $X$ never misses $C$. If not, let $h$ be the number of the pairs with one point in $C$. The event needs $h \ge \varepsilon N/4$, and all these $h$ points in the second sample. This has the probability $2^{-h} \le 2^{-\varepsilon N/4}$. The union bound over the patterns gives the claim.
4. By parts 2 and 3 and @eq:vcu-sauer $\mathbb{P}(E_1) \le 2 \, (2eN/d)^d \, 2^{-\varepsilon N/4}$. This is at most $\frac12$ if $4 \, (2eN/d)^d \le 2^{\varepsilon N/4}$. Since $4^{1/d} \le 4$, it is enough that
$$ \log \frac{8eN}{d} \le \frac{\log 2}{4} \cdot \frac{\varepsilon N}{d} . $$
Put $u = \varepsilon N/d$ and $\ell = \log \frac2\varepsilon \ge \log 2$, so that $u \ge 80 \ell$ and $\log \frac{8eN}{d} = \log(4e) + \log u + \ell$. The difference $\frac{\log 2}{4} u - \log u$ increases for $u \ge 6$. So we need only the case $u = 80 \ell$, that is, $\log(4e) + \log 80 + \log \ell + \ell \le 20 \ell \log 2$. For $\ell = \log 2$ the left side is $7.09$ and the right side is $9.61$. For larger $\ell$ the left side has a derivative of at most $1 + \frac{1}{\log 2} < 2.5$, and the right side has the derivative $20 \log 2 > 13$.
:::

::: solution exr:vcu-haussler
1. Induction on $m$. For $m = 0$ there is one vector and no edge. Let $m \ge 1$. Let $V_0$ and $V_1$ be the sets of the $u \in \{0, 1\}^{m-1}$ with $(u, 0) \in V$ and $(u, 1) \in V$. Then $\lvert V \rvert = \lvert V_0 \cup V_1 \rvert + \lvert V_0 \cap V_1 \rvert$. The edges at the last place are the $u \in V_0 \cap V_1$. The other edges are edges of $V_0$ or of $V_1$. Each of them is an edge of $V_0 \cup V_1$, and one that occurs in both is an edge of $V_0 \cap V_1$. The class $V_0 \cup V_1$ has a dimension of at most $d$. If $V_0 \cap V_1$ is not empty and shatters $B$, then $V$ shatters $B \cup \{m\}$, so its dimension is at most $d - 1$. By the hypothesis $V$ has at most
$$ d \, \lvert V_0 \cup V_1 \rvert + (d - 1) \lvert V_0 \cap V_1 \rvert + \lvert V_0 \cap V_1 \rvert = d \, \lvert V \rvert $$
edges.
2. For $z > 0$ let $V_z = \{v : w(v) \ge z\}$. An edge with the ends $v, v'$ has the weight $\min(w(v), w(v')) = \int_0^\infty \mathbf{1}_{v, v' \in V_z} \, dz$. By part 1 for the sets $V_z$ the sum over all edges is at most $\int_0^\infty d \, \lvert V_z \rvert \, dz = d \sum_v w(v)$.
3. The first $s - 1$ points divide the indices $1, \ldots, k$ into groups with the same vector, at most $\Pi(s - 1)$ of them. The last point divides a group with $b$ members into $b_1$ indices with $Y_s \in A_i$ and $b_2$ others. The edge at the last place, if it is there, has the weight $\min(b_1, b_2) \ge b_1 b_2/b$. If it is not there, this number is $0$. The product $b_1 b_2$ is the number of the pairs $i < j$ of the group with $Y_s \in A_i \mathbin{\triangle} A_j$. Each pair has a probability of at least $\varepsilon^2$. So the mean weight for this group is at least $\frac1b \cdot \frac{b(b-1)}{2} \varepsilon^2 = \frac{\varepsilon^2}{2} (b - 1)$. The sum over the groups is at least $\frac{\varepsilon^2}{2} (k - \Pi(s - 1))$.
4. The points $Y_1, \ldots, Y_s$ have the same role, so the mean weight of the edges is the same at each place. By part 2 the total weight is at most $dk$. So
$$ dk \ge s \cdot \frac{\varepsilon^2}{2} \big( k - \Pi(s - 1) \big) \ge 2d \, \big( k - \Pi(s - 1) \big) , $$
and $k \le 2 \Pi(s - 1)$. Since $d \le 4d - 1 \le s - 1 < 4d/\varepsilon^2$, @eq:vcu-sauer gives $k \le 2 (4e/\varepsilon^2)^d$. In @thm:vcu-covering the sample had to separate all $k^2/2$ pairs at once, and the union bound cost the factor $\log k$. Here it is enough that a new point divides many groups in the mean. Haussler's own proof has the same edges and gives @eq:vcu-haussler.
:::

::: solution exr:vcu-table
1. The test `TestHalfPlaneTable` gives the following means. The bound is $2 \sqrt{2 \log(2c(N))/N}$.

| $N$ | samples | mean | bound | mean times $\sqrt N$ |
| --- | --- | --- | --- | --- |
| $10$ | $1{,}000$ | $0.3734$ | $2.043$ | $1.18$ |
| $30$ | $500$ | $0.2251$ | $1.411$ | $1.23$ |
| $100$ | $200$ | $0.1231$ | $0.890$ | $1.23$ |
| $300$ | $50$ | $0.0716$ | $0.568$ | $1.24$ |
| $1{,}000$ | $20$ | $0.0425$ | $0.341$ | $1.34$ |

2. No. The last column stays between $1.18$ and $1.34$, and the last mean has a standard error of $0.002$. The bound times $\sqrt N$ grows from the first row to the last by the factor $1.67$. So the bound is five times too large for $N = 10$ and eight times for $N = 1{,}000$. Chapter 10 proves that the mean is at most a constant times $1/\sqrt N$.
:::

::: solution exr:vcu-lean-line
For the pair choose $a = \pm 1$ by the point $1$, and $b$ by the point $0$. For three points let $B$ hold the smallest and the largest one. If $am \le b$ and $aM \le b$ and $m < y < M$, then $ay \le b$.

```lean
example :
    (∀ B ⊆ ({0, 1} : Finset ℝ), ∃ a b : ℝ, ∀ x ∈ ({0, 1} : Finset ℝ), x ∈ B ↔ a * x ≤ b) ∧
    ∀ F : Finset ℝ, F.card = 3 → ∃ B ⊆ F, ¬ ∃ a b : ℝ, ∀ x ∈ F, x ∈ B ↔ a * x ≤ b := by
  constructor
  · intro B _
    refine ⟨if (1 : ℝ) ∈ B then -1 else 1, if (0 : ℝ) ∈ B then 0 else -1 / 2, ?_⟩
    intro x hx
    simp only [Finset.mem_insert, Finset.mem_singleton] at hx
    rcases hx with rfl | rfl <;> split_ifs <;> simp [*] <;> norm_num
  · intro F hF
    have hne : F.Nonempty := Finset.card_pos.mp (by omega)
    have two : ({F.min' hne, F.max' hne} : Finset ℝ).card < F.card :=
      Finset.card_le_two.trans_lt (by omega)
    obtain ⟨y, hyF, hy⟩ := Finset.exists_mem_notMem_of_card_lt_card two
    simp only [Finset.mem_insert, Finset.mem_singleton, not_or] at hy
    have low : F.min' hne < y := lt_of_le_of_ne (F.min'_le y hyF) (Ne.symm hy.1)
    have high : y < F.max' hne := lt_of_le_of_ne (F.le_max' y hyF) hy.2
    refine ⟨{F.min' hne, F.max' hne}, ?_, ?_⟩
    · intro x hx
      simp only [Finset.mem_insert, Finset.mem_singleton] at hx
      rcases hx with rfl | rfl
      · exact F.min'_mem hne
      · exact F.max'_mem hne
    · rintro ⟨a, b, h⟩
      have hmin := (h _ (F.min'_mem hne)).1 (by simp)
      have hmax := (h _ (F.max'_mem hne)).1 (by simp)
      have out : ¬ a * y ≤ b := fun hle => by
        have := (h y hyF).2 hle
        simp [hy.1, hy.2] at this
      rcases le_total 0 a with ha | ha <;> nlinarith
```
:::
