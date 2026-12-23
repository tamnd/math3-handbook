---
title: Noise and general sets
---

Exact recovery needs a cone with a small width. Now we know only that $x$ lies in a bounded set $T$, and the measurements can have errors. We first ask how large the sections of $T$ by a random subspace are.

For an $m \times n$ matrix $A$ two points of $T$ have the same measurements if they lie in one translate of $\ker A$. The number
$$ \Delta_A(T) = \max \{ \lvert p - q \rvert : p, q \in T, \ A(p - q) = 0 \} $$ {#eq:aps-section-diameter}
is the largest diameter of a section $T \cap (y + \ker A)$ over all $y$.

::: theorem thm:aps-section (Diameter of a random section) {lean="none: rests on thm:gcp-escape"}
Let $T \subset \mathbb{R}^n$ be compact and nonempty, and let $A$ be an $m \times n$ matrix with independent $N(0, 1)$ entries, $m \ge 1$. Then
$$ \mathbb{E} \Delta_A(T) \le \frac{C w(T)}{\sqrt m} , $$ {#eq:aps-section}
and $C = 9$ is enough.
:::

::: proof
*The maximum is a random variable.* Let $A_k \to A$ and let $p_k, q_k \in T$ have $A_k(p_k - q_k) = 0$ and $\lvert p_k - q_k \rvert \ge \rho$. A subsequence converges to points $p, q \in T$ with $A(p - q) = 0$ and $\lvert p - q \rvert \ge \rho$. So the maximum exists, and the set of the matrices with $\Delta_A(T) \ge \rho$ is closed for each $\rho > 0$.

*Directions of long differences.* Let $w = w(T)$. If $w = 0$, then $T$ is one point by part 4 of @prop:gcp-width, and both sides are $0$. Let $w > 0$, $\rho = 4w/a_m$, and
$$ V = \Big\{ \frac{h}{\lvert h \rvert} : h \in T - T, \ \lvert h \rvert \ge \rho \Big\} . $$ {#eq:aps-long-directions}
This is a closed subset of the unit sphere. If $h$ is as in $V$, then $h/\lvert h \rvert$ is $\frac{\rho}{\lvert h \rvert} \cdot \frac h\rho$ with a factor in $(0, 1]$. Since $0 \in T - T$, this is a point of the convex hull of $\frac1\rho (T - T)$. So by @prop:gcp-width, if $V$ is not empty,
$$ w(V) \le \frac{w(T - T)}\rho = \frac{2w}\rho = \frac{a_m}2 . $$

*Escape.* By @thm:gcp-escape $\ker A \cap V = \emptyset$ with a probability of at least $1 - e^{-a_m^2/8}$. Then no $h \in T - T$ with $\lvert h \rvert \ge \rho$ has $Ah = 0$, so $\Delta_A(T) \le \rho$. Otherwise we use the diameter $\Delta(T)$ of $T$. By part 4 of @prop:gcp-width $\Delta_A(T) \le \Delta(T) \le \sqrt{2\pi} \, w$. So
$$ \mathbb{E} \Delta_A(T) \le \frac{4w}{a_m} + \sqrt{2\pi} \, w \, e^{-a_m^2/8} \le \frac{7.05 \, w}{a_m} , $$
because $e^{-u} \le (2eu)^{-1/2}$ for $u > 0$. Finally $a_m \ge \sqrt{2m/\pi}$, since $\lvert g \rvert \ge \frac1{\sqrt m} \sum_{i \le m} \lvert g_i \rvert$.
:::

For $m \le n$ the kernel is almost surely a random subspace of the dimension $n - m$, and all its directions are equally likely. The set $T$ need not be convex or symmetric. The bound is about the mean. A single subspace can meet $T$ in a longest segment, as in @fig:aps-section, but this is rare when $w(T)$ is much smaller than $\Delta(T) \sqrt m$.

::: figure fig:aps-section {fig=p8-aps-section width=0.85 panels=2}
(a) A thin convex set and its longest chords in two directions. (b) The length of the longest chord in the direction $(\cos\theta, \sin\theta)$ against $\theta$, for $\theta$ from $0$ to $\pi$. The dashed line is the mean for a uniform direction, $1.47$, and the maximum is the diameter $3.35$.
:::

::: example ex:aps-l1-ball (Sections of the $\ell^1$ ball)
The ball $\lVert x \rVert_1 \le 1$ has the diameter $2$ and by @prop:gcp-width-table a width of at most $\sqrt{2 \log(2n)}$. So the largest section by a random subspace of codimension $m$ has a mean diameter of at most $9 \sqrt{2 \log(2n)/m}$. With $m = n/2$ this is of the order $\sqrt{\log(n)/n}$. The ball contains a Euclidean ball of radius $1/\sqrt n$, so half of the dimensions already remove all long directions up to a logarithm.
:::

So a point $x \in T$ is known from $b = Ax$ up to an error with a mean of at most $C w(T)/\sqrt m$. Any point $z \in T$ with $Az = b$ is an estimate. An error in $b$ adds one term.

::: corollary cor:aps-noise (Recovery with noise) {lean="none: rests on thm:gcp-escape"}
Let $T$ and $A$ be as in @thm:aps-section and $\eta \ge 0$. With a probability of at least $1 - e^{-m/13}$ the matrix $A$ has this property: for all $x, z \in T$ and $b \in \mathbb{R}^m$ with $\lvert Ax - b \rvert \le \eta \sqrt m$ and $\lvert Az - b \rvert \le \eta \sqrt m$
$$ \lvert x - z \rvert \le C \Big( \frac{w(T)}{\sqrt m} + \eta \Big) , $$ {#eq:aps-noise}
and $C = 6$ is enough.
:::

The proof is @exr:aps-noise. Here $x$ is the true vector and $b - Ax$ is the noise, of which we know only the size $\eta$ per measurement. The noise can depend on $A$. The estimate $z$ is any point of $T$ that agrees with the data up to the noise, for example a solution of a convex program if $T$ is convex.

::: example ex:aps-nearly-sparse (Nearly sparse vectors)
Let $T$ be the set of the $x$ with $\lvert x \rvert \le 1$ and $\lVert x \rVert_1 \le \sqrt s$. It contains the $s$-sparse vectors of length at most $1$ and also vectors with no zero coordinate. Its width is at most $\sqrt{2 s \log(2n)}$. So $m$ of the order $s \log(2n)/\eta^2$ measurements with the noise level $\eta$ give an error of the order $\eta$. We can take for $z$ the point of the least $\lVert z \rVert_1$ with $\lvert z \rvert \le 1$ and $\lvert Az - b \rvert \le \eta\sqrt m$. Since $x$ satisfies the conditions too, $\lVert z \rVert_1 \le \lVert x \rVert_1$, and $z \in T$. This program does not contain $s$.
:::

::: check chk:aps-noise
1. What does @thm:aps-section say for $m > n$, and what is true?
2. Let $T$ be the unit ball of $\mathbb{R}^n$. Compare @eq:aps-section with the truth for $m \le n/2$.
3. Why does @cor:aps-noise not give exact recovery for $\eta = 0$?
:::
